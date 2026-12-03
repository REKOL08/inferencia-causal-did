# Inferencia causal · Diferencias en diferencias

**¿Cuántas visitas adicionales genera ampliar el horario de una biblioteca?**

[![Abrir en Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/REKOL08/inferencia-causal-did/blob/main/cuaderno.ipynb)

## Método y supuestos

Cinco sedes amplían su horario al comenzar el período 0 y cinco conservan su horario. El objetivo es el efecto medio en las sedes que sí lo ampliaron (ATT). Para cada período restamos el cambio del grupo comparador al cambio del grupo tratado, usando el período −1 como referencia. El ATT de la simulación se resume como el promedio simple de los tres períodos posteriores.

La interpretación causal requiere tendencias paralelas en ausencia de la ampliación, ausencia de anticipación y ausencia de efectos sobre el grupo comparador. Un choque que afecte solo a las sedes tratadas cuando se amplía el horario puede sesgar el cálculo aunque los contrastes previos sean cero. El diseño usa un único momento de adopción.

## Resultados reproducibles

[Salida de la ejecución en Colab](resultados/colab.txt) · [Gráfica original en PNG](resultados/grafica.png)

![Contrastes por período para tendencias paralelas, tendencia distinta y choque posterior](resultados/grafica.png)

| Escenario | Contrastes previos (−3, −2) | Promedio posterior |
| --- | --- | ---: |
| Tendencias paralelas | 0, 0 | +5 visitas |
| Tendencia previa distinta | −4, −2 | +9 visitas |
| Choque posterior en las sedes tratadas | 0, 0 | +9 visitas |

El efecto introducido sigue siendo +5 visitas en promedio. La última fila muestra por qué un diagnóstico con períodos previos no prueba el supuesto causal.

## Ejecutar

En Colab elige **CPU** y pulsa **Ejecutar todas**. El cuaderno genera los datos, calcula las estimaciones, comprueba los escenarios y presenta el gráfico. Usa datos sintéticos y no requiere claves ni GPU. [Colab gratuito y sus límites](https://research.google.com/colaboratory/faq.html)

Para verificar localmente con Python 3, ejecuta `python verificar.py`. La verificación comprueba las celdas numéricas y que el cuaderno use el mismo código que `causal.py`.

## Autor y continuidad

**Alejandro Labrada Jiménez** · [GitHub · REKOL08](https://github.com/REKOL08) · [LinkedIn](https://www.linkedin.com/in/alejandro-labrada-jimenez-a79768253) · [Discord](https://discord.com/users/1490127726953107649) · [Google Colab](https://colab.research.google.com/github/REKOL08/inferencia-causal-did/blob/main/cuaderno.ipynb)

[Proyecto complementario](https://github.com/REKOL08/inferencia-causal-ajuste) · [Callaway y Sant’Anna, Difference-in-Differences with Multiple Time Periods](https://arxiv.org/abs/1803.09015)
