---
name: remotion-video-toolkit
description: "Diseñar empalmes y efectos de composición entre escenas de Remotion."
---

# Remotion Video Toolkit

Anota los intervalos de A y B en cuadros. Para un solape de N entre dos escenas de longitudes A y B, inicia la segunda en A − N y entrega A + B − N cuadros. Comprueba que ambas admiten el solape y que N es al menos 2.

```tsx
const t = interpolate(frame, [start, start + n - 1], [0, 1], {
  extrapolateLeft: "clamp", extrapolateRight: "clamp",
});
return <AbsoluteFill>
  <AbsoluteFill><PlanoA /></AbsoluteFill>
  <AbsoluteFill style={{opacity: t, transform: `translateX(${(1-t)*8}%)`}}>
    <PlanoB />
  </AbsoluteFill>
</AbsoluteFill>;
```

Usa un fondo opaco para B o una máscara si tiene transparencia. Mantén la voz en una pista continua. Comprueba el primer cuadro, el central y el último del solape sobre fondo claro y oscuro. Entrega los límites y una muestra con audio antes del render largo.

[Proyecto de referencia y herramientas opcionales](https://github.com/shreefentsar/remotion-video-toolkit/tree/81a412e7872f21f4989e4c07f48cc5b494c294a9). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
