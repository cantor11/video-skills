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

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-markup --install
python scripts/setup.py originals --skill remotion-markup --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-markup). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
