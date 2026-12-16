---
name: yt-dlp-hub
description: Unified yt-dlp (yt-dlp/yt-dlp) video/audio/subtitle download skill hub combining core yt-dlp CLI recipes with yt-dlp-skill and yt-dlp-downloader-skill.
---

# yt-dlp Media Acquisition Hub (`yt-dlp/yt-dlp`)

Upstream CLI: `https://github.com/yt-dlp/yt-dlp`
Bundled agent skills in this directory:
- `yt-dlp-skill/SKILL.md` (`lwmxiaobei/yt-dlp-skill`)
- `yt-dlp-downloader-skill/SKILL.md` (`MapleShaw/yt-dlp-downloader-skill`)

## When to Use This Skill
- Downloading reference videos, B-roll sources, audio tracks, metadata JSON, thumbnails, or subtitles/auto-captions from YouTube and 1,000+ supported sites for analysis (`claude-video-watch`), clipping (`claude-shorts`), or transcription (`openai-whisper` / `faster-whisper`).

## Essential Production Commands
```bash
# Best MP4 video + M4A audio merged
yt-dlp -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba" --merge-output-format mp4 -o "%(title)s.%(ext)s" "<URL>"

# Extract high-quality WAV audio for Whisper transcription (16kHz mono optional via ffmpeg)
yt-dlp -x --audio-format wav -o "audio.%(ext)s" "<URL>"

# Download subtitles only (manual + auto-generated, SRT)
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*,es.*" --convert-subs srt "<URL>"

# Download specific time range only (fast, saves bandwidth)
yt-dlp --download-sections "*00:01:10-00:02:05" --force-keyframes-at-cuts "<URL>"
```
