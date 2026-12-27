---
name: verify-and-stop
description: "Prove existing work meets acceptance conditions without expanding scope. Use for validation-only tasks, completion checks, focused gate runs, and last-mile proof."
disable-model-invocation: true
---

> Adaptación de video-skills. Aplica solo el modo o la tarea solicitados. Los hooks y el servicio Caveman son externos. Respeta los límites de sesión y de acceso a datos.

# Verify and stop

Translate acceptance conditions into smallest sufficient proof set.

- Reuse still-current results with matching repository state.
- Run focused checks before wider gates.
- Distinguish pass, fail, unavailable, and blocked exactly.
- Do not edit product code unless verification request includes fixes.
- Do not add polish, cleanup, or unrelated tests after criteria pass.

Stop immediately when acceptance proof is complete. Report commands, results, and unresolved risk only.

[Fuente y recursos de JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/verify-and-stop)
