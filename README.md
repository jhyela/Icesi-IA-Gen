# Taller Práctico #1

<u><i>Caso de Estudio: Optimización de la Atención al Cliente en una Empresa de E-commerce</i></u>

El caso de estudio que abordaremos se centra en :
 <d><p>"Acelerar y mejorar la calidad de las respuestas en el servicio de atención al cliente" de una empresa de comercio electrónico.
    La empresa, llamada 'EcoMarket, vende productos sostenibles y está experimentando un rápido crecimiento. 
    Han notado un cuello de botella en su departamento de soporte, que recibe miles de consultas diarias a través de chat, correo electrónico y redes sociales.
    El 80% de estas consultas son repetitivas (estado del pedido, devoluciones, características del producto) y el 20% restante son más complejas, requiriendo un toque humano y empatía (quejas, problemas técnicos, sugerencias). Actualmente, el tiempo de respuesta promedio es de 24 horas, lo que está afectando la satisfacción del cliente.
   </p>
 </d>

# Fase 1: Selección y Justificación del Modelo de IA

Para resolver la problematica del departamento de soporte de la empresa 'EcoMarket' referente a los cuellos de botella generados por consultas repetitivasse propone la siguiente solución :

## Tipo de modelo

Se propone una solución híbrida debido a que :

• El modelo pequeño afinado maneja eficientemente el 80% de consultas repetitivas (estado de pedido, devoluciones, características) con gran precisión y rapidez.

• El LLM (GPT-4) atiende el 20% de consultas complejas que requieren un toque humano, empatía y mayor fluidez en la conversación.

## Arquitectura Propuesta

• Se propone una arquitectura híbrida donde un sistema orquesta la clasificación inicial de la consulta. 
Las preguntas repetitivas se envían al modelo pequeño afinado conectado directamente a la base de datos interna de EcoMarket (catálogo, estado de envíos, historial de pedidos).

• Las consultas que requieren análisis avanzado y empatía son derivadas al modelo GPT-4, que puede recibir información contextual para respuestas personalizadas.

• El modelo pequeño es finamente ajustado con datos específicos de EcoMarket para asegurar precisión, mientras que GPT-4 se usa como un modelo general con ajustes para mantener el tono y estilo de la marca.

• La integración con bases de datos garantiza respuestas precisas y actualizadas sin depender solo de respuestas generativas.

## Justificación

Los modelos de lenguaje pequeños afinados se especializan en alta precisión para consultas estructuradas y frecuentes, minimizando errores en temas críticos como pedidos o devoluciones.

• GPT-4 ofrece una experiencia conversacional natural y cercana, adecuada para quejas, problemas técnicos y sugerencias, donde la interacción humana es clave.

• La combinación permite balancear costo, eficiencia y calidad: el modelo pequeño reduce carga y costos computacionales, mientras que GPT-4 se emplea solo cuando realmente aporta valor.

## Justificación basada en criterios

• Costo: Usar solo LLM grandes para todo el volumen es muy costoso. La combinación reduce costos al emplear modelos más económicos para consultas repetitivas.

• Escalabilidad: La solución híbrida permite manejar miles de solicitudes diarias con tiempos de respuesta mucho menores que el promedio actual (24 horas).

• Facilidad de integración: Modelos pequeños afinados pueden conectarse de forma directa a bases de datos y sistemas existentes. LLMs como GPT-4 se integran vía API, y la orquestación inteligente mejora la gestión multicanal.

• Calidad de respuesta: Se garantiza alta precisión para consultas estructuradas y alta fluidez y empatía para casos complejos, mejorando la satisfacción del cliente.

# Fase 2: Evaluación de Fortalezas, Limitaciones y Riesgos Éticos

Para la solución híbrida propuesta para EcoMarket con IA generativa en soporte al cliente, se detallan las implicaciones en Fortalezas, Limitaciones y Riesgos Éticos:

## Fortalezas :

• Reducción significativa del tiempo de respuesta, gracias a la automatización del 80% de consultas repetitivas, acelerando la atención y mejorando la satisfacción.

• Disponibilidad 24/7, permitiendo atención continua en chat, correo y redes sociales sin interrupciones.

• Alta precisión y rapidez en respuestas estructuradas al estar el modelo pequeño afinado con datos específicos de EcoMarket, garantizando exactitud en consultas sobre pedidos, devoluciones y catálogo.

• Uso del LLM (GPT-4) para manejar de forma fluida y empática el 20% restante de casos más complejos, mejorando la experiencia en temas que requieren sensibilidad y toque humano.

• Escalabilidad para atender grandes volúmenes de solicitudes sin incremento proporcional de tiempos o costos.

## Limitaciones :

• No puede manejar completamente el 20% de casos complejos que requieren juicio humano, empatía profunda o resolución educativa y negociadora.

• Riesgo de respuestas incorrectas si la base de datos interna tiene errores, desactualizaciones o problemas de acceso.

• Dificultad con preguntas ambiguas o que superen el contexto y fines para los que se entrenó y afinó el modelo.

• No sustituye la necesidad de agentes humanos para casos críticos o conflictos que requieren intervención directa.

## Riesgos Éticos :

• Alucinaciones: El modelo generativo podría inventar o suponer información errónea sobre pedidos, envíos o características de productos, lo que puede dañar la confianza del cliente y la imagen de la empresa.

• Sesgo: La IA puede reproducir sesgos presentes en los datos con que fue entrenada o afinada, generando respuestas preferenciales o discriminatorias hacia ciertos grupos o clientes, lo que requiere monitoreo y auditoría constante.

• Privacidad de datos: El manejo de información sensible (direcciones, historial de compras) debe cumplir estrictamente con regulaciones de protección de datos, usando encriptación, anonimización y limitando el uso para solo el contexto inmediato de la consulta, evitando su almacenamiento indebido o uso para entrenamiento sin consentimiento explícito.

• Impacto laboral: El objetivo es empoderar a los agentes humanos, liberándolos de tareas repetitivas para que puedan enfocarse en casos complejos y de mayor valor humano, no reemplazarlos. Esto mejora la eficiencia y satisfacción laboral, pero requiere manejo cuidadoso del cambio para evitar rechazo o impactos negativos en el equipo.


# Fase 3: Aplicación de la Ingeniería de Prompts

 ## Estructura del repositorio
 Este repositotio https://github.com/jhyela/Icesi-IA-Gen tiene la siguiente estructura de archivos y directorios: 

 - README.md: información sobre el taller # 1 de la materia Inteligencia Artificial Generativa.
 - app.py: Código Python de la aplicación del taller.
 - settings.toml: Estructura para la configuración del modelo utilizado para el ejercicio, los datos de prueba y la configuración de los prompts.
 - consulta_pedido.txt: Prompt de ejemplo para la consulta de 1 solo pedido.
 - varios_pedidos.txt: Prompt de ejemplo para la consulta de varios pedidos.
 - devolucion_pedido.txt: Prompt de ejemplo para el proceso de devolcución de un pedido.

 ### Modelo utilizado
 - Para el desarrollo de este taller se utilizó un API Key de Deepseek


## Solicitud de un pedido

- Configuración del prompt para la consulta de un pedido

```Toml
instruction_prompt = """
Su base de datos es {datos_productos}.
Si el cliente pregunta por un {id_pedido} o por un {tracking_number}, 
informa el {id_pedido} indicando su estado {estado} ,la fecha estimada de entrega {fecha_entrega_est} y el id del tracking {tracking_number},
Si el {estado} del pedido es diferente de 'retrasado' indica el id del tracking {tracking_number} y menciona
la forma de hacer seguimiento al pedido mediante la URL : 'www.ecomarket/tracking/ECM-{tracking_number}'.

Si y solo si el {estado} del pedido es 'retrasado' ofrece una disculpa, menciona el motivo del retraso {notas} 
y la forma de hacer seguimiento al pedido mediante la URL : 'www.ecomarket/tracking/ECM-{tracking_number}'.

Sino encuentras el pedido {id_pedido} o del {tracking_number}, di que no lo encuentras y finaliza la interacción.

Finaliza agradeciendo de comprar con la compañia Eco Market.
"""
```
- Ejecución de los ejemplos

```Toml
python app.py consulta_pedido.txt
```
![Consulta pedido](images/consulta_pedido.png)

```Toml
python app.py varios_pedidos.txt
```

![Consulta varios pedidos](images/varios_pedidos.png)

## Devolución de un pedido
  
  - Configuración del prompt para las devoluciones:

```Toml
    instruction_devo = """
    Su base de datos es {datos_productos}.
    Si el cliente desea realizar una devolución de un {id_pedido}, se debe revisar las politicas de devolución {politica_devo}.
    El pedido {id_pedido} podra ser devuelto si y solo si el estado {estado} del pedido es diferente 'entregado'.
    """
```

- Configuración de la política de devolución:

```Toml
politica_devo = """
Según sea el {tipo_producto}, la politica de devolución es la siguiente: 

1. Cocina → El producto debe estar sin usar en el empaque original.
2. Hogar → Devolución permitida dentro de los 15 días posteriores a la compra. El producto debe estar sin uso y con etiquetas.
3. Accesorios → El producto tiene devolución dentro de los 30 días de la compra y que el producto este sin usar.
4. Perecedero → En ningún caso el producto tiene devolución."""
```

- Ejecución de los ejemplos

```Toml
python app.py devolucion_pedido.txt
```
![Devolución de pedidos](images/devo_pedido.PNG)