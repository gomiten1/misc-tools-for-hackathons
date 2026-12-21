"""Baseline rápido con scikit-learn.

    from trainQuick import train, isClassification
    result = train(df, "columnaObjetivo", out="model.joblib")   # out opcional
    result["task"]      # "clasificación" | "regresión"
    result["metrics"]   # dict con métricas y baseline
    result["importances"]  # Series con las features más importantes
    result["model"]     # pipeline entrenado (model.predict(df_nuevo))

CLI: python trainQuick.py datos.csv columnaObjetivo [modelo.joblib]
Clasificación si el objetivo es texto/bool o tiene pocos valores enteros (<=20); si no, regresión.
"""
import sys

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OrdinalEncoder


def isClassification(y: pd.Series) -> bool:
    if y.dtype == bool or not pd.api.types.is_numeric_dtype(y):  # texto, bool, category
        return True
    return pd.api.types.is_integer_dtype(y) and y.nunique() <= 20


def train(df: pd.DataFrame, target: str, out: str | None = None, testSize: float = 0.2) -> dict:
    df = df.dropna(subset=[target])
    X, y = df.drop(columns=[target]), df[target]
    clf = isClassification(y)

    catCols = X.select_dtypes(exclude="number").columns.tolist()
    numCols = X.select_dtypes("number").columns.tolist()
    prep = ColumnTransformer([
        ("num", SimpleImputer(strategy="median"), numCols),
        ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                              OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)), catCols),
    ])
    rf = (RandomForestClassifier(n_estimators=200, random_state=0, n_jobs=-1) if clf
          else RandomForestRegressor(n_estimators=200, random_state=0, n_jobs=-1))
    model = make_pipeline(prep, rf)

    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=testSize, random_state=0, stratify=y if clf and y.value_counts().min() >= 2 else None)
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)

    if clf:
        metrics = {"accuracy": accuracy_score(yte, pred), "f1Macro": f1_score(yte, pred, average="macro"),
                   "baseline": float(yte.value_counts(normalize=True).max())}
    else:
        metrics = {"r2": r2_score(yte, pred), "mae": mean_absolute_error(yte, pred),
                   "baselineMae": mean_absolute_error(yte, [ytr.mean()] * len(yte))}
    importances = pd.Series(rf.feature_importances_, index=numCols + catCols).sort_values(ascending=False)
    if out:
        joblib.dump(model, out)
    return {"model": model, "task": "clasificación" if clf else "regresión", "metrics": metrics,
            "importances": importances, "nTrain": len(Xtr), "nTest": len(Xte)}


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("uso: python trainQuick.py datos.csv columnaObjetivo [salida.joblib]")
    outPath = sys.argv[3] if len(sys.argv) > 3 else "model.joblib"
    res = train(pd.read_csv(sys.argv[1]), sys.argv[2], out=outPath)
    print(f"tipo: {res['task']} | train={res['nTrain']} test={res['nTest']}")
    print("  ".join(f"{k}={v:.3f}" for k, v in res["metrics"].items()))
    print("top features:\n" + res["importances"].head(5).round(3).to_string())
    print(f"modelo guardado en {outPath}")
