import sqlite3
from datetime import datetime

import joblib
import pandas as pd

DB_PATH = "predictions.db"
MODEL_PATH = "model.joblib"
FEATURES = ["sepal_length", "sepal_width", "petal_length", "petal_width"]


def run():
    # 1. Connect to the database
    conn = sqlite3.connect(DB_PATH)

    # read input data
    
    df = pd.read_sql("SELECT * FROM input_data", conn)

    # load the trained model
    
    model = joblib.load(MODEL_PATH)

    # generate predictions
    
    preds = model.predict(df[FEATURES].values)

    # write results into the predictions table
    
    timestamp = datetime.now().isoformat(timespec="seconds")
    rows = [(int(i), int(p), timestamp) for i, p in zip(df["id"], preds)]
    conn.executemany(
        "INSERT OR REPLACE INTO predictions (id, prediction, prediction_timestamp) "
        "VALUES (?, ?, ?)",
        rows,
    )
    conn.commit()
    conn.close()

    print(f"[{timestamp}] Batch prediction done: {len(rows)} rows written.")


if __name__ == "__main__":
    run()
