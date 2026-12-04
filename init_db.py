import sqlite3

from sklearn.datasets import load_iris

DB_PATH = "predictions.db"
FEATURES = ["sepal_length", "sepal_width", "petal_length", "petal_width"]


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS predictions")
    cur.execute("DROP TABLE IF EXISTS input_data")

    cur.execute("""
        CREATE TABLE input_data (
            id           INTEGER PRIMARY KEY,
            sepal_length REAL NOT NULL,
            sepal_width  REAL NOT NULL,
            petal_length REAL NOT NULL,
            petal_width  REAL NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE predictions (
            id                   INTEGER PRIMARY KEY,
            prediction           INTEGER NOT NULL,
            prediction_timestamp TEXT    NOT NULL,
            FOREIGN KEY (id) REFERENCES input_data (id)
        )
    """)

    X, _ = load_iris(return_X_y=True)
    cur.executemany(
        f"INSERT INTO input_data ({', '.join(FEATURES)}) VALUES (?, ?, ?, ?)",
        X.tolist(),
    )

    conn.commit()
    conn.close()
    print(f"Database '{DB_PATH}' initialized: {len(X)} rows in input_data.")


if __name__ == "__main__":
    init_db()
