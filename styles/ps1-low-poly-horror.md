# Estilo: PS1 / PS2 Low-Poly Horror

Lineamientos visuales, técnicos, narrativos y de dirección para producir videos cortos de terror con estética retro PS1/PS2.

## 1. Estética y referencia visual
- Estilo low-poly inspirado en videojuegos de PS1 / PS2.
- Apariencia cruda y atmosférica propia de hardware retro, sin pulido moderno ni acabado plástico/IA.

## 2. Geometría y shading
- Presupuesto objetivo de geometría: alrededor de `300` triángulos para el personaje o sujeto principal.
- Shading: `flat shading` estricto (sin suavizado de normales entre caras).
- Siluetas simples, angulares y legibles incluso en baja resolución.

## 3. Texturizado
- Resolución uniforme: `64x64` píxeles para todas las texturas (personaje, vestimenta, utilería y escenario).
- Generación: texturas pintadas/generadas proceduralmente en código (sin assets externos ni fotorrealismo).
- Filtrado: sin suavizado (`nearest-neighbor` / `no smoothing`).

## 4. Renderizado y efectos retro
- Resolución interna de render baja, tipo `480` (por ejemplo `270x480` en vertical `9:16` o equivalente de altura `480`).
- Escalado final sin suavizado (`no smoothing`) para preservar los píxeles nítidos.
- `vertex snapping`: ajustar vértices a una rejilla (`snap vertices to a grid`) para reproducir el temblor característico de PS1.
- `color dithering`: aplicar tramado de color (`dither the colors`) para bandas y cuantización retro.

## 5. Dirección, cámara e iluminación
- Usar ángulos variados y cambios de toma deliberados (evitar plano único estático).
- Iluminación cinematográfica con alto contraste (sombras marcadas, foco dramático, ambiente claustrofóbico).
- Mantener legibilidad del sujeto y de su expresión/pose en cada corte.

## 6. Animación
- Cambio de pose discreto: **una pose nueva por cada sentencia/oración** de la narración.
- Las poses deben reforzar la intención emocional o el giro de cada frase.

## 7. Narrativa y tono
- Formato: explicación de un suceso de terror corto.
- Punto de vista: narración en primera persona; el propio sujeto relata el suceso por el que terminó encerrado en ese lugar.
- Escenario base: celda o ambiente cerrado.
- Tono inquietante, directo y atmosférico.

## 8. Audio y voz
- Voz en primera persona dinámica, expresiva y natural (evitar entonación plana o robótica).
- Diseño sonoro con efectos de sonido (SFX) acordes al entorno cerrado, la tensión y los cambios de toma/pose.

## 9. Referencia de ejemplo original
- Sujeto original: mapache creepy con vestimentas oscuras.
- Entorno original: celda o ambiente cerrado.
- En este estilo, personaje y locación se pueden sustituir en futuros proyectos manteniendo intactos los apartados 1 a 8.

## 10. Flujo técnico y checklist
- Convertir la idea en un prompt técnico de dirección antes de producir (extraer conceptos exactos, tomas, iluminación y poses).
- Mantener runtimes, modelos y dependencias locales dentro de la carpeta del proyecto cuando sea posible.
- Verificar antes de cerrar el render:
  - [ ] Malla del sujeto en el rango de ~`300` triángulos con `flat shading`.
  - [ ] Todas las texturas en `64x64` px pintadas en código.
  - [ ] Render base tipo `480` sin suavizado (`no smoothing`).
  - [ ] `snap vertices to a grid` activo.
  - [ ] `dither the colors` activo.
  - [ ] Cambios de ángulo/toma e iluminación cinematográfica presentes.
  - [ ] Una pose distinta por cada sentencia narrada.
  - [ ] Voz dinámica (no robótica) + SFX integrados.
