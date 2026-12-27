---
name: real-sfx
description: "Sincronizar efectos grabados con acciones en pantalla y atenuarlos bajo la voz."
---

# Real SFX (Frame-Synced Ducking)

Crea una hoja con cuadro de impacto, archivo, permiso de uso, desfase interno del transitorio, ganancia y salida. Para un evento en el cuadro f, el inicio del clip en milisegundos es `round(1000 * f / fps) - desfase`. Recorta el inicio del efecto si el resultado es negativo.

Ejemplo con un efecto estéreo que debe empezar en 1250 ms y voz en la primera pista. Conserva los originales. Ajusta el umbral al nivel real del diálogo.

```sh
ffmpeg -i voz.wav -i clic.wav -filter_complex "[0:a]asplit=2[voz][guia];[1:a]adelay=1250:all=1,apad[fx];[fx][guia]sidechaincompress=threshold=0.06:ratio=3:attack=8:release=180[duck];[voz][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[out]" -map "[out]" mezcla.wav
```

Verifica el golpe a velocidad normal y a media velocidad. Entrega mezcla, pista de efectos aislada y créditos. Usa grabaciones propias o con licencia comprobada.

[Proyecto de referencia y herramientas opcionales](https://github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
