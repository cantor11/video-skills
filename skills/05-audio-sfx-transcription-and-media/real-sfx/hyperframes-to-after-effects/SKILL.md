---
name: hyperframes-to-after-effects
description: "Transferir una composición HTML y GSAP de HyperFrames a capas editables de After Effects."
---

# Entrega editable de un proyecto HyperFrames

Fija dimensiones, duración y fps de la composición maestra. Exporta fotogramas de referencia al inicio, mitad y final de cada plano. Prepara un inventario de capas con nombre estable, orden, entrada, salida, fuente, anclaje y padre. En una copia de la composición pausa la línea GSAP y muestrea el tiempo `f / fps`. Espera fuentes e imágenes antes de medir cada cuadro.

| Origen | Reconstrucción en After Effects |
|---|---|
| Texto | Una capa editable por frase, con tipo, tamaño, alineación y saltos comprobados |
| Caja y borde | Capa de forma con su radio, relleno y trazo |
| Vídeo | Material original con recorte, punto de entrada y velocidad |
| Composición hija | Precomposición con transformaciones relativas al padre |
| Canvas o efecto sin equivalente | Secuencia con alfa, indicando qué parte se rasterizó |

Convierte el origen de transformación en punto de anclaje. Traslada la posición a las coordenadas del padre una sola vez. Convierte escala y opacidad a porcentajes. Conserva las claves de extremos y añade muestras donde la interpolación se aparte del original.

Para automatizar con la herramienta externa revisada por el operador, usa Node y una copia separada del proyecto. Sustituye HF2AE por la ruta a `scripts/hf2ae.mjs` de la fuente enlazada. La biblioteca no incluye el ejecutable. Revisa el código de la composición y los permisos de scripting de After Effects antes de abrirla.

```sh
node HF2AE doctor PROYECTO
node HF2AE export PROYECTO --out SALIDA
node HF2AE build --out SALIDA --aep SALIDA/entrega.aep
node HF2AE verify PROYECTO --out SALIDA --frames 8
```

Compara con una capa en modo Diferencia y revisa fuentes, máscaras y sincronía. Abre el AEP en otra carpeta con sus medios reunidos. Entrega una lista de las capas editables, las rasterizadas y los recursos que el receptor debe instalar.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill hyperframes-to-after-effects --install
python scripts/setup.py originals --skill hyperframes-to-after-effects --path
```

[Fuente y recursos de Clipwing/skills](https://github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e/skills/hyperframes-to-after-effects). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
