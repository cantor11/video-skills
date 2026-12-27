---
name: "2026"
description: "Preparar el resumen anual personal de Claude-Mem con agregados de 2026."
disable-model-invocation: true
---

# Resumen anual de actividad

Usa una exportación agregada autorizada del titular o la función local de resumen de su instalación de Claude-Mem. Delimita desde el inicio de 2026 hasta el inicio de 2027 en su zona horaria y señala si la cobertura es parcial. Cuenta sesiones únicas y días con actividad. Agrupa por mes y distingue un mes sin registros de uno sin cobertura.

Compón una tarjeta de totales, una gráfica mensual y un hito opcional aprobado. Para un empate en el mes más activo muestra todos los máximos. Verifica que el total anual concuerda con los meses asignando cada sesión al día inicial. Omite títulos, mensajes y nombres de cuenta.

Guarda la vista en una carpeta privada y prueba que funciona desconectada. El resumen enriquecido del complemento original requiere su instalación local. La publicación y la conexión a servicios externos quedan fuera del resumen.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill 2026 --install
python scripts/setup.py originals --skill 2026 --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/2026). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
