#!/usr/bin/env python3
"""Restore pinned upstream resources outside the catalog, without activating skills."""
import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
from catalog import skill_name

ROOT = Path(__file__).resolve().parents[1]


def default_root():
    cache = os.getenv("LOCALAPPDATA" if os.name == "nt" else "XDG_CACHE_HOME")
    return Path(cache or Path.home() / ".cache") / "video-skills" / "runtime"


def safe_path(path):
    if not re.fullmatch(r"[\w./-]+", path) or any(
        part in ("", ".", "..", ".git") for part in path.lower().split("/")
    ):
        raise ValueError(f"Invalid source path: {path}")
    return path


def load_spec(manifest, library=ROOT / "skills"):
    spec = manifest["runtime"]
    if not spec["sources"]:
        raise ValueError("No original sources declared")
    entries = {e["id"]: e for e in manifest["entries"]}
    names = set()
    for profile in spec["profiles"].values():
        tool_config(profile)
    for package, source in spec["sources"].items():
        if not source["modules"]:
            raise ValueError(f"Missing adapted modules: {package}")
        entry = entries[package]
        source["repo"] = entry["sources"][0]["repo"]
        if not re.fullmatch(r"[0-9a-f]{40}", source["revision"]):
            raise ValueError(f"Invalid revision: {package}")
        safe_path(source["base"])
        for path, sha in source["support"].items():
            safe_path(path)
            if not re.fullmatch("[0-9a-f]{64}", sha):
                raise ValueError(f"Invalid digest: {path}")
        for name, module in source["modules"].items():
            if not re.fullmatch("[a-z0-9-]+", name) or name in names:
                raise ValueError(f"Invalid or duplicate adaptation: {name}")
            names.add(name)
            if module["tools"] and module["tools"] not in spec["profiles"]:
                raise ValueError(f"Unknown tools: {name}")
            if module["files"] < 1 or not re.fullmatch("[0-9a-f]{64}", module["sha256"]):
                raise ValueError(f"Invalid module fingerprint: {name}")
            if library is not None:
                path = library / entry["target"] / name / "SKILL.md"
                text = path.read_text(encoding="utf-8")
                url = f"https://github.com/{source['repo']}/tree/{source['revision']}/{source['base']}/{name}"
                if (skill_name(path) != name or url not in text or any(
                        f"scripts/setup.py originals --skill {name} --{flag}" not in text
                        for flag in ("install", "path"))):
                    raise ValueError(f"Missing restoration instructions: {path}")
    return spec


def digest(folder):
    """Hash both relative paths and raw bytes. Ignore only generated Python bytecode."""
    h = hashlib.sha256()
    paths = []
    for f in folder.rglob("*"):
        if f.is_symlink():
            raise ValueError(f"Unexpected link: {f}")
        if f.is_file() and not (f.suffix == ".pyc" and "__pycache__" in f.parts):
            paths.append(f.relative_to(folder).as_posix())
    for path in sorted(paths):
        h.update(path.encode() + b"\0" + hashlib.sha256((folder / path).read_bytes()).digest())
    return len(paths), h.hexdigest()


def verify(folder, source):
    for name, mod in source["modules"].items():
        path = folder / source["base"] / name
        if (path.is_symlink() or not path.resolve().is_relative_to(folder.resolve())
                or digest(path) != (mod["files"], mod["sha256"])
                or skill_name(path / "SKILL.md") != name):
            raise ValueError(f"Missing or modified original: {path}")
    for rel, sha in source["support"].items():
        path = folder / rel
        if (path.is_symlink() or not path.resolve().is_relative_to(folder.resolve())
                or hashlib.sha256(path.read_bytes()).hexdigest() != sha):
            raise ValueError(f"Modified resource: {path}")


def restore(folder, source, install):
    if folder.is_symlink() or folder.resolve() != folder:
        raise ValueError(f"Linked destination: {folder}")
    if folder.exists() or not install:
        verify(folder, source)
        return False
    folder.parent.mkdir(parents=True, exist_ok=True)
    # Limit Git to the reviewed subtrees. The published directory never contains .git.
    with tempfile.TemporaryDirectory(dir=folder.parent) as temp:
        checkout = Path(temp) / "git"
        checkout.mkdir()
        stage = Path(temp) / "stage"

        def git(*args, data=None):
            return subprocess.check_output(
                ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
                 "-c", "core.symlinks=false", "-c", "credential.interactive=false", *args],
                input=data, cwd=checkout, timeout=300,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}
            )

        rev = source["revision"]
        git("init", "--quiet", "--template=")
        git("remote", "add", "origin", f"https://github.com/{source['repo']}.git")
        git("fetch", "--quiet", "--no-tags", "--depth=1", "--filter=blob:none", "origin", rev)
        paths = [f"{source['base']}/{n}/" for n in source["modules"]] + list(source["support"])
        patterns = "".join(f"/{p}\n" for p in paths) + "!**/tests/\n"
        git("sparse-checkout", "set", "--no-cone", "--stdin", data=patterns.encode())
        git("checkout", "--quiet", "--detach", rev)
        if git("rev-parse", "HEAD").decode().strip() != rev:
            raise ValueError("Unexpected Git revision")
        for rel in paths:
            src = checkout / rel
            dst = stage / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                shutil.copytree(src, dst)
            else:
                shutil.copyfile(src, dst)
        verify(stage, source)
        stage.rename(folder)
    return True


def tool_config(profile):
    system = {"win32": "windows", "darwin": "darwin", "linux": "linux"}.get(sys.platform)
    cpu = platform.machine().lower()
    cpu = {"amd64": "x64", "x86_64": "x64", "aarch64": "arm64"}.get(cpu, cpu)
    config = {"python": sys.version.split()[0], "target": f"{system}-{cpu}"}
    for manager, packages in profile.items():
        config[manager] = {}
        for key, version in packages.items():
            name = key.format(os=system, cpu=cpu)
            if (not re.fullmatch(r"(?:@[\w-]+/)?[a-z0-9][a-z0-9.-]*", name)
                    or not re.fullmatch(r"\d+(?:\.\d+)+", version)):
                raise ValueError(f"Invalid dependency: {name} {version}")
            config[manager][name] = version
    return config


def bins(folder):
    return folder / "venv" / ("Scripts" if os.name == "nt" else "bin")


def python_exe(folder):
    return bins(folder) / ("python.exe" if os.name == "nt" else "python")


def ffmpeg_dir(folder):
    name = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    probe = "ffprobe.exe" if os.name == "nt" else "ffprobe"
    return next((p.parent for p in (folder / "venv").rglob(name)
                 if p.is_file() and (p.parent / probe).is_file()), None)


def environment(folder, config):
    paths = []
    env = {"PYTHONDONTWRITEBYTECODE": "1"}
    if "pip" in config:
        paths.append(bins(folder))
        env["VIRTUAL_ENV"] = str(folder / "venv")
    if "npm" in config:
        modules = folder / "node_modules"
        paths.append(modules / ".bin")
        for name in config["npm"]:
            if name.startswith("@oven/bun-"):
                paths.append(modules / name / "bin")
                env["BUN"] = str(paths[-1] / ("bun.exe" if os.name == "nt" else "bun"))
        if "hyperframes" in config["npm"]:
            env["HYPERFRAMES_STANDALONE_CLI_VERSION"] = config["npm"]["hyperframes"]
            env["npm_config_cache"] = str(folder.parent.parent)
            paths.insert(0, ffmpeg_dir(folder))
    env["PATH"] = os.pathsep.join([*(str(p) for p in paths if p), os.environ.get("PATH", "")])
    return env


def verify_tools(folder, config):
    modules = folder / "node_modules"
    for name, version in config.get("npm", {}).items():
        package = modules / name
        data = json.loads((package / "package.json").read_text(encoding="utf-8"))
        if data["version"] != version:
            raise ValueError(f"Different npm version: {name}")
        executables = data.get("bin", {})
        for rel in [executables] if isinstance(executables, str) else executables.values():
            if not (package / rel).is_file():
                raise ValueError(f"Missing executable: {name}/{rel}")
    if "pip" in config:
        if not python_exe(folder).is_file():
            raise ValueError(f"Missing virtual environment: {folder}")
        import importlib.metadata as metadata
        paths = [str(p) for p in (folder / "venv").glob("lib/**/site-packages")]
        installed = {d.name.lower().replace("_", "-"): d.version for d in metadata.distributions(path=paths)}
        for name, version in config["pip"].items():
            if installed.get(name) != version:
                raise ValueError(f"Missing or different Python package: {name}=={version}")
    env = environment(folder, config)
    if "BUN" in env and not Path(env["BUN"]).is_file():
        raise ValueError("Missing Bun executable")
    if "hyperframes" in config.get("npm", {}):
        ffmpeg = ffmpeg_dir(folder)
        if not ffmpeg or not (ffmpeg / ("ffprobe.exe" if os.name == "nt" else "ffprobe")).is_file():
            raise ValueError("No FFmpeg binary for this platform. Use a supported distribution.")
        if not (modules / "hyperframes/dist/hyperframe.runtime.iife.js").is_file():
            raise ValueError("Missing HyperFrames runtime")
    return env


def prepare_tools(root, name, config, install):
    key = json.dumps(config, sort_keys=True)
    folder = root / "tools" / (name + "-" + hashlib.sha256(key.encode()).hexdigest()[:12])
    # Clipwing searches npm's _npx cache for the HyperFrames runtime and fontkit.
    if name == "hyperframes":
        folder = root / "tools" / "npm-cache" / "_npx" / folder.name
    if folder.is_symlink() or folder.resolve() != folder:
        raise ValueError(f"Linked destination: {folder}")
    ready = folder / "ready.json"
    if ready.exists():
        if ready.read_text(encoding="utf-8") != key:
            raise ValueError(f"Unexpected configuration: {folder}")
        return folder, verify_tools(folder, config), False
    if not install:
        raise ValueError(f"Missing tools: {folder}")
    # Virtual environment entry points contain absolute paths, so build in place.
    pending = folder / "installing.json"
    if not folder.exists():
        folder.mkdir(parents=True)
        pending.write_text(key, encoding="utf-8")
    elif not pending.is_file() or pending.read_text(encoding="utf-8") != key:
        raise ValueError(f"Unmanaged directory: {folder}")
    if "npm" in config:
        npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
        if not npm:
            raise ValueError("Install Node.js with npm first")
        data = {"private": True, "dependencies": config["npm"]}
        (folder / "package.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
        subprocess.run([npm, "install", "--ignore-scripts", "--no-fund", "--no-audit"],
                       cwd=folder, check=True, timeout=900)
    if "pip" in config:
        if not (bins(folder) / ("pip.exe" if os.name == "nt" else "pip")).exists():
            subprocess.run([sys.executable, "-I", "-m", "venv", str(folder / "venv")], check=True)
        deps = [f"{p}=={v}" for p, v in config["pip"].items()]
        subprocess.run([str(python_exe(folder)), "-I", "-m", "pip", "--isolated",
                        "--disable-pip-version-check", "install", "--only-binary=:all:", *deps],
                       cwd=folder, check=True, timeout=900)
    env = verify_tools(folder, config)
    pending.rename(ready)
    return folder, env, True


def browser(root, folder, install):
    cache = root / "browsers"
    spec = next((folder / "venv").glob("lib/**/site-packages/playwright/driver/package/browsers.json"))
    builds = json.loads(spec.read_text(encoding="utf-8"))["browsers"]
    revision = next(b["revision"] for b in builds if b["name"] == "chromium")
    binary = cache / f"chromium-{revision}"
    ready = binary / "INSTALLATION_COMPLETE"
    created = False
    if install and not ready.exists():
        subprocess.run([str(python_exe(folder)), "-I", "-m", "playwright", "install", "chromium"],
                       env={**os.environ, "PLAYWRIGHT_BROWSERS_PATH": str(cache),
                            "PLAYWRIGHT_SKIP_BROWSER_GC": "1"}, timeout=900, check=True)
        created = True
    executable = next((f for f in binary.rglob("*")
                       if f.is_file() and f.name in {"chrome", "chrome.exe", "Chromium",
                                                     "Google Chrome for Testing"}), None)
    if not executable or not ready.exists():
        raise ValueError(f"Missing Chromium: {binary}")
    return {"PLAYWRIGHT_BROWSERS_PATH": str(cache), "HYPERFRAMES_BROWSER_PATH": str(executable),
            "PUPPETEER_EXECUTABLE_PATH": str(executable)}, created


def run(argv):
    from audit import load_manifest
    parser = argparse.ArgumentParser(prog="setup.py originals", description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--install", action="store_true", help="Download verified sources and dependencies")
    action.add_argument("--check", action="store_true", help="Verify locally without writing or downloading")
    action.add_argument("--path", action="store_true", help="Print the verified module directory")
    action.add_argument("--env", action="store_true", help="Print profile environment as JSON")
    parser.add_argument("--root", type=Path, default=default_root())
    parser.add_argument("--skill", help="Select one guide and its source package")
    parser.add_argument("--sources-only", action="store_true", help="Skip tool installation and checks")
    parser.add_argument("--no-browser", action="store_true", help="Skip the optional Chromium runtime")
    args = parser.parse_args(argv)
    if (args.path or args.env) and not args.skill:
        parser.error("--path and --env require --skill")
    if args.env and args.sources_only:
        parser.error("--env requires tools")
    root = args.root.expanduser().resolve()
    if root.is_relative_to(ROOT) or ROOT.is_relative_to(root):
        parser.error("Choose a dedicated runtime folder outside the repository")
    spec = load_spec(load_manifest())
    profiles = set()
    total = changed = 0
    for package, source in spec["sources"].items():
        if args.skill and args.skill not in source["modules"]:
            continue
        folder = root / "sources" / package / source["revision"]
        changed += restore(folder, source, args.install)
        if args.skill:
            module = folder / source["base"] / args.skill
        if args.path:
            print(module)
            return
        for name, mod in source["modules"].items():
            if (not args.skill or name == args.skill) and mod["tools"]:
                profiles.add(mod["tools"])
        total += len(source["modules"])
        if not args.env:
            print(f"OK {package} ({len(source['modules'])}) {folder}")
    if not total:
        parser.error(f"Unknown adapted guide: {args.skill}")
    env = {}
    if not args.sources_only:
        chrome = not args.no_browser and bool(profiles & {"remotion", "hyperframes", "notebook"})
        if chrome and profiles & {"remotion", "hyperframes"}:
            version = spec["profiles"]["notebook"]["pip"]["playwright"]
            spec["profiles"]["browser"] = {"pip": {"playwright": version}}
            profiles.add("browser")
        if any("npm" in spec["profiles"][p] for p in profiles):
            version = subprocess.check_output(["node", "--version"], text=True).strip().lstrip("v")
            if tuple(map(int, version.split(".")[:3])) < (22, 19, 0) or not shutil.which("npm"):
                raise ValueError("Use Node.js 22.19+ with npm")
        for name in sorted(profiles):
            config = tool_config(spec["profiles"][name])
            folder, variables, created = prepare_tools(root, name, config, args.install)
            changed += created
            if name != "browser":
                env.update(variables)
                env["VIDEO_SKILLS_TOOLS"] = str(folder)
            if chrome and name == ("browser" if "browser" in profiles else "notebook"):
                variables, created = browser(root, folder, args.install)
                changed += created
                env.update(variables)
            if not args.env:
                print(f"OK tools {name} {folder}")
    if args.env:
        env["VIDEO_SKILLS_MODULE"] = env["CLAUDE_SKILL_DIR"] = str(module)
        print(json.dumps(env))
    else:
        print(f"Originals: {total} | Updated: {changed}")


def main(argv):
    try:
        run(argv)
    except (OSError, ValueError, KeyError, StopIteration, subprocess.SubprocessError) as exc:
        sys.exit(f"[FAIL] {exc}")
