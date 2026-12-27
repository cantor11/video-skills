---
name: onetake
description: "Planificar un recorrido continuo de cámara que conecte hitos narrativos sin cortes."
---

# OneTake

Construye un mapa espacial único. Asigna a cada frase un objeto, un punto de interés y una distancia de lectura. Marca los instantes de llegada antes de diseñar el trayecto.

Para cada enlace dibuja la posición inicial y final, el eje de mirada y dos puntos de control. Iguala la tangente de salida con la entrada siguiente. Mide la longitud de la curva y remuestrea por distancia si la cámara acelera en las curvas. Deja quietos los rótulos mientras se leen y evita atravesar geometría.

Renderiza a baja resolución la trayectoria completa. Revisa el horizonte, la continuidad de velocidad, las oclusiones y el tiempo de lectura. Entrega una tabla de tiempos, posición, objetivo y escala. Consulta los términos de uso no comercial antes de reutilizar materiales externos.

[Proyecto de referencia y herramientas opcionales](https://github.com/feitangyuan/onetake/tree/10ca725efa17697e31fd48394df0921b18509d97). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
