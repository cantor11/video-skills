---
name: caveman-compress
description: "Comprimir un archivo de instrucciones o tareas en una copia revisable, conservando sus restricciones."
disable-model-invocation: true
---

# Compresión de instrucciones

Trabaja solo con el archivo de texto indicado por el usuario. Descarta archivos con datos personales, credenciales o contenido que no deba entrar al contexto. Conserva un original fuera de las rutas de carga del agente. No envíes el archivo a otro proveedor.

Separa objetivos, prohibiciones, condiciones, pasos y pruebas. Sustituye explicaciones repetidas por una regla operativa. Ejemplo, «Cuando cambies los subtítulos recuerda que siempre hay que revisar el último cuadro» se reduce a «Al cambiar subtítulos, verifica el último cuadro». Conserva números, negaciones, comandos literales, excepciones, código y enlaces.

Escribe el resultado en una copia nueva. Compara sección por sección y aplica ambas versiones a un ejemplo normal y un contraejemplo. Informa de tamaños en bytes, reglas conservadas y dudas. Sustituye el archivo activo solo si se solicitó y existe una copia recuperable.

[Fuente y recursos de JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/caveman-compress)
