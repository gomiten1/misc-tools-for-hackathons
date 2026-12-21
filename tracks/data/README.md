# Datos / ML

Fecha de la investigación: 2026-12-20. Los límites gratis cambian: confirma en la página oficial antes de depender de ellos. Servicios del resto del repo: [freeTiers](../../core/freeTiers.md).

## Flujo (en orden)

1. **Datos primero (primeros 10%).** Elige el dataset antes que el modelo; si no hay datos reales utilizables, cambia de idea ya.
2. **Baseline en el primer 20% del tiempo.** `python code/trainQuick.py datos.csv objetivo` da un modelo y una métrica en minutos. Todo lo demás se compara contra esto.
3. **Una métrica honesta.** Una sola, en datos que el modelo no vio, junto al baseline tonto (clase mayoritaria / media). El script imprime ambos.
4. **Explica.** Variables más importantes (el script imprime el top 5) y 2-3 ejemplos concretos de aciertos y fallos.
5. **Dashboard.** `streamlit run code/streamlitApp.py`: sube el CSV, filtra, gráfica. Despliega con Streamlit Community Cloud.
6. **Congela.** Últimas 2 h: no cambies el modelo, ensaya el demo y deja un respaldo (capturas/video).

## Stack (todo gratis)

| Necesito | Opción | Límite / nota (2026-12-20) |
|---|---|---|
| Notebook + GPU | [Google Colab](https://colab.research.google.com) | Sesión máx. ~12 h; GPU no garantizada y cuota semanal no publicada (fuentes secundarias, verificar) |
| Notebook + GPU + datasets | [Kaggle Notebooks](https://www.kaggle.com/code) | ~30 h/semana de GPU según fuentes secundarias, sesión 12 h; verificar en kaggle.com/docs |
| Datos tabulares / ML clásico | pandas + scikit-learn | Gratis, local; basta para casi todo hackathon |
| Dashboard | Streamlit, deploy en [Community Cloud](https://streamlit.io/cloud) | Docs oficiales: apps duermen tras 12 h sin tráfico; límites "pueden cambiar sin aviso"; ~1 GB RAM según fuentes secundarias (verificar) |
| Demo de modelo | [Hugging Face Spaces](https://huggingface.co/spaces) (Gradio/Streamlit) | Docs: CPU Basic 2 vCPU / 16 GB gratis, duerme a las 48 h; **foros reportan cuota 0 en cuentas nuevas y petición de PRO: verificar antes de confiar** |
| Modelos / datasets | [Hugging Face Hub](https://huggingface.co/models) | Descarga gratis |
| Versionar modelo pequeño | joblib + el repo | Archivos grandes: no al repo, usa Hub |

Plan B si Spaces/Streamlit Cloud fallan: correr el dashboard en tu laptop y mostrarlo en pantalla (ver [quickDeploy](../../core/deploy/quickDeploy.md)).

## Dónde conseguir datasets

| Fuente | Enlace | Para qué | Estado |
|---|---|---|---|
| Kaggle Datasets | https://www.kaggle.com/datasets | Tabulares limpios, con licencia y notebooks de ejemplo; requiere cuenta gratis | sin verificar en esta pasada |
| Hugging Face Datasets | https://huggingface.co/datasets | Texto, imagen, audio; `datasets.load_dataset("nombre")` con streaming | verificado (búsqueda) |
| Google Dataset Search | https://datasetsearch.research.google.com | Buscador que apunta al repositorio origen; ~25 M de datasets indexados | verificado (búsqueda) |
| Our World in Data | https://ourworldindata.org | Series de tiempo globales (salud, clima, energía), botón Download en cada gráfico | sin verificar descarga, verificar |
| Data.gov (EE. UU.) | https://data.gov | Datos gubernamentales | sin verificar, verificar |
| Datos abiertos de tu país/ciudad | busca "datos abiertos + tu país" | Más originales ante los jueces | -- |
| scikit-learn bundled | `sklearn.datasets` | Juguetes para probar el pipeline (iris, diabetes) | probado |

Revisa siempre la licencia y si hay datos personales.

## Trampas

- **Fuga (leakage):** una columna que ya "contiene" la respuesta (ID, fecha de resultado, variable derivada del objetivo). Si la métrica es demasiado buena, sospecha. Mira el top de variables.
- **Validación diminuta:** con <100 filas de test una métrica no es estable; di el tamaño del test o usa validación cruzada.
- **Split mal hecho:** filas duplicadas o datos temporales mezclados al azar inflan el resultado; en series de tiempo parte por fecha.
- **Sobreajuste al demo:** no afines hasta que el ejemplo del pitch salga perfecto; usa ejemplos que no elegiste mirando el resultado.
- **Desbalance:** accuracy 95% con 95% de clase mayoritaria no es nada; compara con el baseline y mira f1.
- **Notebook no reproducible:** celdas ejecutadas fuera de orden. Antes de entregar: Restart & Run All, fija `random_state`, guarda `requirements.txt`.
- **Se te cae el demo:** modelo guardado en disco (`model.joblib`) y capturas de respaldo.

## Presentar a jueces no técnicos

- Abre con el problema y la decisión que mejora el modelo, no con el algoritmo.
- Una cifra: "acierta 93% de 30 casos que no vio; adivinar daría 33%".
- Un ejemplo real en vivo en el dashboard (sube un CSV, filtra, muestra el gráfico).
- Di lo que NO hace: limitaciones, sesgos, tamaño de los datos. Eso da credibilidad.
- Una diapositiva de "cómo lo usarían" y una de "qué haríamos con más tiempo".

## Usar como librería

Copia `trainQuick.py` y/o `streamlitApp.py` a tu proyecto.

```python
from trainQuick import train
res = train(df, "columnaObjetivo", out="model.joblib")   # out opcional
res["task"], res["metrics"], res["importances"], res["model"]   # model.predict(dfNuevo)

# en tu propia app de Streamlit:
from streamlitApp import sampleData, filterSidebar, showChart
```

## Uso rápido (CLI)

```bash
cd code
uv venv && source .venv/bin/activate   # o python -m venv .venv
uv pip install -r requirements.txt   # o pip install
python trainQuick.py datos.csv columnaObjetivo [salida.joblib]   # imprime métrica vs baseline, top variables, guarda modelo
streamlit run streamlitApp.py                                     # sin archivo usa datos de ejemplo
```

`trainQuick.py`: clasificación si el objetivo es texto/bool o entero con ≤20 valores; si no, regresión. Imputa faltantes, codifica categóricas, split 80/20 (estratificado si se puede). Para predecir con el modelo guardado: `joblib.load("model.joblib").predict(dfConLasMismasColumnas)`.

## Qué está probado

Probado el 2026-12-20 en un venv limpio (Python 3.12, streamlit 1.68, pandas 3.1, scikit-learn 1.10).

| Archivo | Estado |
|---|---|
| `code/trainQuick.py` | **Probado** (como función `train()` y como CLI): clasificación (iris con un NaN: accuracy 0.933 vs baseline 0.333; modelo recargado y predice) y regresión (diabetes: R2 0.269, MAE 47.8 vs baseline 59.2) |
| `code/streamlitApp.py` | **Probado tras el refactor** (2026-12-20): arranca headless (`/_stcore/health` responde `ok`) y `AppTest` sin excepciones con datos de ejemplo. **Sin probar**: subir un CSV propio desde el navegador y el deploy en Community Cloud |
| `code/requirements.txt` | Instalado en el venv de prueba sin versiones fijadas; si falla por versión, fija las de arriba |

Sin probar: todo lo de la tabla "Dónde conseguir datasets" marcado así, y los límites de planes (son datos de búsqueda, no de la cuenta del equipo).
