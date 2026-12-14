# Titanic Survival Prediction App

An educational Streamlit application using a trained Decision Tree model to estimate Titanic passenger survival probability.

## Windows quick start

1. Install Python 3.10 or newer. During installation, enable **Add Python to PATH**.
2. Extract this project folder from the ZIP.
3. Double-click **START_APP.bat**.
4. On the first run, it creates a local `.venv` environment and installs the packages. This can take a few minutes and requires an internet connection.
5. Your browser opens the Streamlit app. Keep the black terminal window open while using it.
6. Close the terminal window or press `Ctrl+C` to stop the app.

You do not need to open VS Code or edit `app.py` to run the application.

## Project files

- `app.py` — Streamlit user interface and prediction logic
- `model.joblib` — trained Decision Tree model
- `requirements.txt` — Python dependencies
- `START_APP.bat` — Windows double-click launcher

## Important

The app is an educational demonstration using historical Titanic data, not a reliable prediction for real-world situations. The model expects the features in this exact order: `pclass`, `sex`, `age`, `fare`. Sex is encoded as female = 1 and male = 0.
