# Una red clandestina y una red institucional: qué revela la topología de dos redes humanas

¿Se parece la red de contactos de una célula terrorista a la red de correos de una institución europea? Este repositorio compara dos redes humanas con lógicas opuestas: los contactos entre los involucrados en los atentados de Madrid de 2004 (64 personas) y los correos entre empleados de una institución de investigación europea (986 personas, con su departamento). Analiza su estructura, sus nodos centrales, su resistencia ante fallos y ataques, y sus comunidades, y las contrasta con cuatro modelos clásicos de redes.

**Autores:** Jessica Aquino, Pedro Cataño, Silvana Contreras y Christian Lombardo

**Informe:** [PDF](informe/analisis_redes_humanas.pdf)

## Hallazgos principales

- Las dos son redes de mundo pequeño: alto clustering (0,62 y 0,41) y distancias medias cortas (2,7 y 2,6). Ningún modelo clásico (Erdős-Rényi, Watts-Strogatz, Barabási-Albert, Holme-Kim) reproduce las dos propiedades a la vez.
- La red clandestina es más frágil ante ataques dirigidos: si se eliminan los enlaces del 25% de sus nodos más centrales, la componente gigante queda por debajo del 40% de la red. En la red de correos eso recién ocurre al atacar cerca del 40% de los nodos.
- Ambas tienen comunidades bien definidas (modularidad de Louvain de 0,45 y 0,41). En la red de correos, las comunidades reúnen en su mayoría departamentos completos: 33 de los 42 departamentos tienen al menos el 80% de sus miembros en una misma comunidad.
- El algoritmo importa: Girvan-Newman, que corta enlaces de alta intermediación en lugar de optimizar la modularidad, no encuentra estructura en la red de correos (modularidad 0,09; 707 de sus 712 comunidades tienen uno o dos nodos).

## Método

- Binarización de la red de contactos justificada por umbral de densidad, y comparación de centralidades con y sin pesos.
- Comparación con prototipos por distribución de grado, clustering medio y distancia mínima media (20 instancias por modelo).
- Centralidad de grado e intermediación.
- Robustez: eliminación de los enlaces de un nodo a la vez, al azar o por centralidad, midiendo la componente gigante y la eficiencia global.
- Comunidades con Girvan-Newman (dendrograma completo) y Louvain (20 semillas, con y sin pesos), comparadas con los departamentos reales mediante NMI y ARI.

## Estructura

| Archivo | Contenido |
|---|---|
| `a_descripcion_y_prototipos.ipynb` | Descripción de las redes, binarización y comparación con prototipos |
| `c_analisis_centralidad.ipynb` | Centralidades de grado e intermediación |
| `d_analisis_robustez.ipynb` | Robustez ante fallos aleatorios y ataques dirigidos |
| `e_analisis_comunidades.ipynb` | Comunidades con Girvan-Newman y Louvain, comparación con departamentos |
| `gn_email_completo.py` | Girvan-Newman completo sobre la red de correos con igraph (unos 25 minutos) |
| `utiles.py` | Funciones de lectura y graficado |
| `datasets/` | Redes, etiquetas de departamento y resultados intermedios de centralidad y robustez |
| `resultados/` | Resultado de Girvan-Newman completo |
| `figuras/` | Figuras generadas por los notebooks |
| `informe/` | Informe en LaTeX (formato NeurIPS) |

Para reproducir: `pip install -r requirements.txt` y correr los notebooks en orden.

Versión original del trabajo en grupo: [Grupo-12-DMCyT/Comparative-Analysis-in-Two-Human-Networks](https://github.com/Grupo-12-DMCyT/Comparative-Analysis-in-Two-Human-Networks). Esta versión incorpora las correcciones de la evaluación.

## Datos

- Email-EU-core: [Stanford Large Network Dataset Collection (SNAP)](https://snap.stanford.edu/data/email-Eu-core.html).
- Red de contactos de los atentados del 11 de marzo de 2004 en Madrid, provista como material de la materia.

## Contexto

Desarrollado en el marco de Data Mining en Ciencia y Tecnología, a cargo de Sebastián Romano, Maestría en Ciencia de Datos e IA, Facultad de Ciencias Exactas y Naturales, Universidad de Buenos Aires (2025).
