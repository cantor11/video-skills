---
name: remotion-markup
description: "Escribir JSX con tiempos locales y movimiento reproducible cuadro a cuadro."
---

# Tiempo y capas

Reserva el componente raíz para el orden de planos. Usa `AbsoluteFill` para superponer fondos y rótulos. Dimensiona la escena con `useVideoConfig()` y suscribe al cuadro solo el componente animado.

```tsx
const Firma = () => {
  const f = useCurrentFrame();
  const progress = interpolate(f, [0, 12], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  return <div style={{opacity: progress, transform: `translateY(${24 * (1-progress)}px)`}}>Dirección</div>;
};
```

Con `<Sequence from={45} durationInFrames={60}><Firma /></Sequence>` el primer cuadro de Firma es el 0 local y el 45 global. La entrada acaba en 57. Revisa 44, 45, 57, 104 y 105. Si el primer cuadro cambia al buscarlo de nuevo, elimina temporizadores, valores aleatorios sin semilla y dependencias del orden de reproducción.

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-markup)
