# Evaluación mediante simulación de un muestreo biométrico adaptativo de dos etapas en trucha arcoíris

**BORRADOR PARA REVISIÓN · No publicado · SRG v0.1**

Ricardo Rubio Albacete · DATUM LAB · ORCID: 0009-0000-2425-584X (facilitado por el autor / author-provided).

Versión / Version 0.1 · 2026-12-13.

## Resumen

El número de peces necesario para estimar el peso medio depende de la dispersión y del diseño de captura. Se evaluó un procedimiento adaptativo de dos etapas frente a muestras fijas de 100 y 200 peces. Se simularon distribuciones lognormal y gamma, seis coeficientes de variación (CV 10–40 %) y cuatro sesgos multiplicativos (−3, 0, +3 y +7 %), con 10.000 réplicas por escenario. La regla utiliza 50 observaciones iniciales y una muestra final independiente de 50–350, con objetivo de error absoluto relativo ≤3 %. Se fijaron antes de ejecutar dos criterios por escenario sin sesgo: límites inferiores Wilson del 95 % ≥0,94 para la probabilidad de alcanzar el objetivo y para la cobertura del intervalo de confianza nominal del 95 %. Ocho de doce escenarios adaptativos cumplieron ambos; los cuatro fallos correspondieron a CV 30 y 40 %. Los cuatro escenarios con CV 10 y 15 % cumplieron además el criterio de esfuerzo medio inferior a 200. No obstante, la comparación descriptiva muestra que 100 fijos son suficientes en los CV bajos estudiados. El método no corrige el sesgo multiplicativo impuesto. La evidencia es computacional, no una validación de biometrías reales.

## Introducción

Estimar el peso medio es una etapa de la estimación de biomasa: si el censo N fuese exacto, el error relativo de N por el peso medio sería igual al error relativo del peso medio. Con censo incierto, ambos errores contribuyen. El problema de representatividad se ha estudiado en trucha mediante redes de mano [1] y en salmón mediante comparaciones con grupos completamente medidos [2]. El cálculo de tamaño a partir de un piloto tampoco es nuevo [3]. La aportación delimitada aquí es evaluar una regla concreta, acotada y reproducible para un problema acuícola; no se afirma novedad del principio estadístico ni superioridad universal.

El piloto exploratorio L01-E01–E04 precedió al protocolo C01. En Vandeputte [6], 600 pesos publicados a 250 días (360 control, 240 seleccionados) se usaron como referencias finitas observadas, no censos de estanque. En Bolzonella [7], 147.226 y 9.469 lecturas de sensor permitieron caracterizar dispersión: CV diario mediano de 28,08 % y 23,52 %, respectivamente, en días con ≥200 lecturas. El sensor puede registrar un mismo pez repetidamente. La publicación [7] no constituye validación independiente de C01. Royer [8] aporta series ambientales, no una verdad de peso admisible; no se utilizó en C01. Estas fuentes contextualizan los CV, pero los datos de C01 son enteramente simulados y no se ajustaron a ellas.

## Métodos — estructura ADEMP [4]

**Objetivo y estimando.** Estimar la media poblacional verdadera μ=1 en escala relativa, para contrastar precisión, cobertura y esfuerzo. H1: la regla puede cumplir la precisión con esfuerzo medio inferior a 200 a CV bajos. H2: aumentar n no corrige por sí mismo el sesgo de captura; el escenario multiplicativo constituye una comprobación de sensibilidad, no una prueba empírica del mecanismo.

**Generación.** Observaciones positivas independientes e idénticamente distribuidas (iid), aproximación a población grande. Para CV c en fracción, lognormal con σ²=ln(1+c²), media logarítmica −σ²/2; gamma con forma 1/c² y escala c². Ambas tienen media 1 y desviación típica c. Se multiplica la distribución capturada por 1+b, con b ∈ {−0,03; 0; 0,03; 0,07}. Esto conserva el CV y desplaza la media observada; no modela agrupación espacial, selección compleja ni recaptura. Se cruzan dos distribuciones, seis CV (10, 15, 20, 25, 30, 40 %) y cuatro sesgos: 48 escenarios, 10.000 réplicas cada uno.

**Métodos.** Muestra piloto independiente de 50; CV estimado ĉ=s/μ̂. Tamaño final n=clip(ceil((1,96×1,15×ĉ/0,03)²),50,350). El factor 1,15 es heurístico y fue fijado antes de C01; no es una constante validada. Se estima la media exclusivamente con la muestra final y se construye un intervalo bilateral de Student: media ± t(0,975; n−1)×s/√n. El coste total es 50+n. Los comparadores fijos usan los primeros 100 o 200 valores de la misma secuencia final; no pagan piloto. Así se obtienen comparaciones pareadas, no tres conjuntos de réplicas independientes.

**Medidas y reglas previas.** Error e=100×(media estimada−1), MAE, RMSE, P95 de |e|, proporción |e|≤3, cobertura del intervalo de Student, esfuerzo y proporción de veces que el tamaño sin truncar supera 350. Intervalos Wilson del 95 % [5] para las dos proporciones. C01a exige simultáneamente ambos límites inferiores ≥0,94, por cada escenario adaptativo sin sesgo. C01b exige además esfuerzo medio <200 a CV 10 y 15 %. No se fijó un umbral de éxito para escenarios sesgados; C01c es descriptivo. C01d exige una referencia de campo independiente no disponible. Las comparaciones de los fijos aplicando los dos umbrales son interpretaciones descriptivas posteriores, no criterios confirmatorios adicionales. No se combinan escenarios para ocultar fallos.

**Gobernanza y cálculo.** Diseño y criterios fijados después del piloto exploratorio pero antes de los resultados C01; autorización humana registrada antes de ejecutar. Semilla 20261214; PCG64, 48 subflujos por orden de distribución, CV y sesgo, cada uno dividido en piloto y muestra final. Se comprobaron momentos de los 3,5 millones de valores finales por escenario, resultados deterministas, rangos, completitud y equivalencia Arrow/DuckDB. Las dos versiones de idioma comparten los resultados numéricos. La estimación de incertidumbre Monte Carlo suplementaria se calculó posteriormente a partir de las salidas existentes, sin nuevas simulaciones.

## Resultados

La tabla 1 presenta todos los escenarios adaptativos sin sesgo. La cobertura cumplió su umbral en los doce, mientras que la probabilidad de alcanzar el error del 3 % incumplió el criterio en los cuatro casos con CV 30 y 40 %. En CV 25 %, aproximadamente 47 % de las réplicas alcanzaron el límite superior de tamaño por truncamiento (solicitaron más de 350 observaciones finales). En CV 30 %, esta proporción fue 93–95 %, y en CV 40 %, prácticamente 100 %. C01a: 8/12; C01b: 4/4.

Los comparadores se muestran en la figura 1 y en el CSV completo. A CV 10 % y 15 %, los 100 fijos satisfacen descriptivamente ambos umbrales con menor esfuerzo medio que el adaptativo. A CV 20 %, lo hacen los 200 fijos con menor esfuerzo. A CV 25 %, los 200 fijos no alcanzan el criterio de precisión, mientras que el adaptativo sí. En CV 15 %, el P95 del esfuerzo adaptativo es 224–225, aunque su media sea inferior a 200. Por tanto, reducir esfuerzo medio no equivale a respetar un máximo de 200 en cada muestreo.

Con sesgo +7 %, el error medio adaptativo permanece entre 6,974 y 7,017 %. Es el comportamiento esperado al desplazar la media de la distribución; no cuantifica un sesgo de captura real. Se conservan las 144 filas método-escenario y 96 comparaciones pareadas, incluidas todas las desfavorables.

**Tabla 1.** Escenarios adaptativos sin sesgo; LI: límite inferior, trunc.: tamaño sin truncar >350.

| Distribución | CV (%) | Esfuerzo medio | P95 error (%) | Cumpl. (%) | LI Wilson (%) | Cobertura (%) | LI Wilson (%) | Trunc. (%) | C01a | C01b |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| lognormal | 10 | 108.65 | 2.593 | 97.60 | 97.28 | 94.89 | 94.44 | 0.00 | PASS | PASS |
| lognormal | 15 | 177.75 | 2.673 | 97.14 | 96.79 | 95.03 | 94.59 | 0.00 | PASS | PASS |
| lognormal | 20 | 275.10 | 2.707 | 96.61 | 96.24 | 94.67 | 94.21 | 1.31 | PASS | NA |
| lognormal | 25 | 370.56 | 2.764 | 96.83 | 96.47 | 94.98 | 94.53 | 47.25 | PASS | NA |
| lognormal | 30 | 397.65 | 3.216 | 93.37 | 92.87 | 94.62 | 94.16 | 93.06 | FAIL | NA |
| lognormal | 40 | 399.99 | 4.160 | 84.25 | 83.52 | 95.09 | 94.65 | 99.99 | FAIL | NA |
| gamma | 10 | 108.74 | 2.584 | 97.64 | 97.32 | 94.80 | 94.35 | 0.00 | PASS | PASS |
| gamma | 15 | 177.73 | 2.666 | 97.47 | 97.14 | 95.20 | 94.76 | 0.00 | PASS | PASS |
| gamma | 20 | 275.60 | 2.714 | 97.01 | 96.66 | 94.75 | 94.30 | 0.87 | PASS | NA |
| gamma | 25 | 372.22 | 2.784 | 96.61 | 96.24 | 94.86 | 94.41 | 47.63 | PASS | NA |
| gamma | 30 | 398.45 | 3.146 | 93.69 | 93.20 | 94.94 | 94.49 | 94.95 | FAIL | NA |
| gamma | 40 | 400.00 | 4.146 | 83.88 | 83.15 | 95.25 | 94.82 | 100.00 | FAIL | NA |

**Figura 1.** P95 del error absoluto; líneas: máximo entre distribuciones, bandas: mínimo–máximo.

![Precision](../figures/precision_es.png)

**Figura 2.** Esfuerzo medio, mismas bandas descriptivas.

![Effort](../figures/effort_es.png)

**Figura 3.** Error medio con signo según sesgo impuesto.

![Bias](../figures/bias_es.png)

## Discusión

La regla se muestra útil únicamente en condiciones concretas. Su coste a CV bajos queda penalizado porque 50 peces iniciales informan el tamaño pero no la estimación final. Mantener independientes las etapas evita reutilizar observaciones que determinaron n; no garantiza exactitud del intervalo Student ante cualquier distribución. El factor 1,15 y el máximo de 400 son decisiones de diseño, no parámetros productivos. La aproximación normal con CV conocido da n≈(1,96c/0,03)²: a CV 30 % son 385 observaciones finales y a CV 40 % son 683, lo que explica de manera aproximada los fallos bajo el máximo de 350 finales. Esta explicación es posterior a los resultados, no otro experimento.

Los límites Wilson miden incertidumbre Monte Carlo en las proporciones. No equivalen a incertidumbre biológica ni a una garantía simultánea del 95 % para todos los escenarios. Un intervalo del 95 % bien calibrado puede ser demasiado ancho para el objetivo de ±3 %. En 10.000 réplicas, una proporción de 0,95 tiene error estándar Monte Carlo de aproximadamente 0,218 puntos porcentuales. La tabla suplementaria ofrece errores estándar para cobertura, cumplimiento, error medio y MAE; no se han cuantificado intervalos de incertidumbre del P95 ni de diferencias pareadas. Una nueva semilla sería una prueba adicional de estabilidad, distinta de reproducir la semilla ya fijada.

Limitaciones: no se modeló dependencia entre peces, heterogeneidad de estanques, tamaños finitos, bienestar o tiempo operativo, error del censo, error instrumental ni dinámica longitudinal. Las dos distribuciones son idealizaciones. El sesgo de captura se introdujo como desplazamiento uniforme y no cambia la dispersión relativa; mecanismos de selección real pueden cambiar ambos. Los datos publicados previos no constituyen una validación externa. No se afirma que el diseño sea óptimo. Una futura variante podría aprovechar un CV histórico fiable, comparar a igual presupuesto o evaluar un diseño que combine el piloto y la muestra final con inferencia adecuada; requeriría nuevo protocolo prospectivo, no ajuste retrospectivo de C01.

## Conclusiones

En los escenarios iid simulados, el método adaptativo de dos etapas cumplió los criterios establecidos en los CV 10–25 % y falló en los CV 30–40 % bajo el límite de 400 peces. A CV bajos redujo el esfuerzo medio frente a 200 fijos, pero los comparadores más simples fueron preferibles según los criterios y costes descritos en varios escenarios. El tamaño de muestra no corrige un sesgo sistemático. No se puede derivar un protocolo de producción ni una recomendación de número de peces para una granja real. La transferencia requeriría una referencia independiente y un diseño que trate la representatividad de la captura.

## Disponibilidad, declaraciones y reproducibilidad

No se recogieron datos de animales ni de una empresa para C01. Los datos son sintéticos; se preservan el ejecutor, las tablas, las réplicas derivadas y el manifiesto reconstruido a partir de las dos salidas aportadas por el responsable. Los 48 digests de arrays derivados y ambos SHA-256 de CSV coinciden entre el entorno local y el manifiesto del VPS. No se inspeccionó físicamente el VPS de forma independiente. La primera ejecución local se interrumpió: se conservaron 44 escenarios íntegros, un NPZ truncado en el archivo histórico y se regeneraron los cuatro restantes; la ejecución posterior del VPS terminó con 50 tablas Parquet verificadas. No se incluye el archivo truncado en el candidato a depósito. La autorización previa, el protocolo y la auditoría SRG permanecen versionados en el repositorio privado. Licencias de la obra propia, financiación, conflictos, contribuciones y afiliación deben ser confirmados por el autor antes de publicar. No se redistribuyen datos originales de terceros.

**IA:** ChatGPT ayudó en el diseño, generación del código, recuperación tras la interrupción, análisis, documentación y redacción/traducción; el responsable autorizó el protocolo y ejecutó los scripts en DATUM LAB. Las comprobaciones deterministas y la revisión de evidencias no constituyen revisión científica independiente. El autor humano debe revisar y aprobar el texto y sus declaraciones antes de cualquier difusión.

## Referencias

1. Thorburn MA (1992). The randomness of samples collected by dip-net methods from rainbow trout in tanks. Aquaculture 101:385–390. https://doi.org/10.1016/0044-8486(92)90041-I
2. Nilsson J, Folkedal O (2019). Sampling of Atlantic salmon Salmo salar from tanks and sea cages is size-biased. Aquaculture 502:272–279. https://doi.org/10.1016/j.aquaculture.2018.12.053
3. O’Neill B (2022). Sample size determination with a pilot study. PLOS ONE. https://doi.org/10.1371/journal.pone.0262804
4. Morris TP, White IR, Crowther MJ (2019). Using simulation studies to evaluate statistical methods. Statistics in Medicine 38:2074–2102. https://doi.org/10.1002/sim.8086
5. Wilson EB (1927). Probable inference, the law of succession, and statistical inference. JASA 22:209–212. https://doi.org/10.2307/2276774
6. Vandeputte M et al. (2022). Realised genetic gains on growth, survival, feed conversion ratio and quality traits after ten generations of multi-trait selection in rainbow trout Oncorhynchus mykiss, fed a standard diet or a “future” fish-free and soy-free diet. Aquaculture Reports 27:101363. https://doi.org/10.1016/j.aqrep.2022.101363. Dataset V1: https://doi.org/10.15454/EDIKCU
7. Bolzonella M, Royer E, Lima AC, Pastres R (2022). Predicting farmed rainbow trout weight distribution to improve feeding practice: an individual-based model approach. Open Research Europe 2:63, version 1 (review status in indexed version: one not approved). https://doi.org/10.12688/openreseurope.14740.1. Data and code: https://doi.org/10.5281/zenodo.6538136; https://github.com/matteobolzonella/IBM-PD
8. Royer E (2022). Royer & Pastres, Kalman Filter applied to Oxygen estimation in Land-based Aquaculture (dataset v1). Zenodo. https://doi.org/10.5281/zenodo.7309038
