---
name: remotion-create
description: "Crear un proyecto o registrar otra composición Remotion en una aplicación existente."
---

# Primera composición verificable

Inspecciona el gestor de paquetes, la entrada que llama a `registerRoot` y el destino de la entrega. Si se pidió crear desde cero, en una carpeta nueva usa `npx create-video@latest` tras comprobar el paquete y el destino. El asistente instala dependencias y puede iniciar Git. En un proyecto existente añade la composición al árbol ya registrado.

```tsx
import {AbsoluteFill, Composition} from 'remotion';

const Portada = () => <AbsoluteFill style={{backgroundColor: '#131932', color: 'white', fontSize: 88, justifyContent: 'center', alignItems: 'center'}}>Prueba</AbsoluteFill>;
export const Root = () => (
  <Composition id="Portada" component={Portada}
    width={1080} height={1920} fps={30} durationInFrames={90} />
);
```

Si es una entrada nueva registra Root una sola vez. Comprueba con `npx --no-install remotion compositions` que Portada dura tres segundos. Abre [Studio](../remotion-studio/SKILL.md) y revisa los cuadros 0 y 89 antes de cargar recursos.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-create --install
python scripts/setup.py originals --skill remotion-create --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-create). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
