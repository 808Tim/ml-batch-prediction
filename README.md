# Batch Prediction Pipeline

Practical Task 7. A batch prediction pipeline that reads Iris flower features from a SQLite database, runs a trained Logistic Regression model (from Practical Task 6) on them, and writes the predictions back to the database every 5 minutes.

## Project structure

| File | Purpose |
|---|---|
| `init_db.py` | Creates `predictions.db` with the `input_data` and `predictions` tables and fills `input_data` with the 150 Iris samples |
| `batch_predict.py` | Connects to the database, reads input data, loads the model, generates predictions and writes them to `predictions` |
| `scheduler.py` | Runs `batch_predict.py` once at start, then every 5 minutes (Python `schedule` library) |
| `model.joblib` | Trained model from Practical Task 6 |
| `requirements.txt` | Python dependencies |

## Database schema

- `input_data`: `id`, `sepal_length`, `sepal_width`, `petal_length`, `petal_width`
- `predictions`: `id` (references `input_data.id`), `prediction` (0 = setosa, 1 = versicolor, 2 = virginica), `prediction_timestamp`

## How to run

```bash
python -m venv venv
venv\Scripts\activate # Windows (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt

python init_db.py # create and fill the database
python scheduler.py # start the scheduled batch predictions (Ctrl+C to stop)
```

To run a single batch manually, without the scheduler:

```bash
python batch_predict.py
```
