---
name: caveman-setup
description: "Planificar y probar una integración voluntaria de la pasarela Caveman para medir consumo."
disable-model-invocation: true
---

# Integración reversible

Enumera las llamadas al proveedor, la fábrica de clientes y qué tipos de datos pasarían por la pasarela. Confirma el entorno, destino, políticas de retención, coste y alcance autorizados. Mantén el flujo original como valor por defecto. Usa la configuración de secretos del entorno y evita registrar encabezados o cuerpos.

En un entorno aislado dirige primero un único cliente de prueba a la URL aprobada. Según la modalidad, comprueba si la pasarela custodia las credenciales o si se espera una clave de proveedor desde el cliente. Si faltan permisos o configuración, documenta el requisito sin pedir claves por chat.

Con autorización para la llamada, usa un mensaje sintético. Verifica código HTTP, modelo, conteo de uso, streaming y tratamiento de errores. Desactiva el cambio y comprueba el recorrido original. Documenta los valores medidos y las llamadas aún sin cubrir antes de extender el alcance.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill caveman-setup --install
python scripts/setup.py originals --skill caveman-setup --path
```

[Fuente y recursos de JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/caveman-setup). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
