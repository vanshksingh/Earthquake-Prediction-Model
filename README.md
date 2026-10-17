# Earthquake Prediction Model

Random Forest regression model and Streamlit web app for predicting earthquake magnitude from geographic coordinates (`Latitude`, `Longitude`).

## Project Structure

- `Model/ml.py`: Trains `RandomForestRegressor` on `Model/database.csv`, saves `earthquake_model.pkl`, and exposes `pred(latitude, longitude)`.
- `Model/earthquake.py`: Streamlit UI for interactive coordinate-based predictions.
- `Model/database.csv`: Historical earthquake dataset (`Latitude`, `Longitude`, `Magnitude`).
- `tests/`: Smoke and syntax tests.

## Quick Start

```bash
pip install -r Model/requirements.txt
streamlit run Model/earthquake.py
```

## Running Tests

```bash
python -m unittest discover -s tests
```
