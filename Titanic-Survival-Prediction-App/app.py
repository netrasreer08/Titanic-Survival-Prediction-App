from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
MODEL_PATH = APP_DIR / "model.joblib"
FEATURES = ["pclass", "sex", "age", "fare"]

st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="centered",
)


@st.cache_resource
def load_model():
    """Load the trained Decision Tree model once and cache it."""
    return joblib.load(MODEL_PATH)


st.title("🚢 Titanic Survival Prediction")
st.write(
    "Explore how a machine-learning model estimates survival probability "
    "from a passenger's ticket class, sex, age and fare."
)
st.info(
    "This is an educational demonstration using a Decision Tree trained on "
    "the historical Titanic dataset. It is not a historically certain result "
    "or advice about real-world safety."
)

st.subheader("Passenger details")
col1, col2 = st.columns(2)

with col1:
    pclass = st.selectbox("Ticket class", options=[1, 2, 3], index=2)
    sex_label = st.radio("Sex", options=["Female", "Male"], horizontal=True)

with col2:
    age = st.slider("Age", min_value=1, max_value=80, value=30, step=1)
    fare = st.number_input(
        "Fare paid", min_value=0.0, max_value=600.0, value=30.0, step=1.0
    )

sex = 1 if sex_label == "Female" else 0

if st.button("Predict survival probability", type="primary", use_container_width=True):
    if not MODEL_PATH.is_file():
        st.error(
            "The model file 'model.joblib' is missing. Put it in the same folder as app.py."
        )
    else:
        try:
            model = load_model()
            passenger = pd.DataFrame(
                [[pclass, sex, age, fare]],
                columns=FEATURES,
            )

            probabilities = model.predict_proba(passenger)[0]
            class_positions = {int(label): index for index, label in enumerate(model.classes_)}
            survival_probability = float(probabilities[class_positions[1]])
            predicted_class = int(model.predict(passenger)[0])

            st.subheader("Prediction")
            st.metric(
                label="Estimated survival probability",
                value=f"{survival_probability:.1%}",
            )
            st.progress(survival_probability)

            if predicted_class == 1:
                st.success("The model predicts: Survived")
            else:
                st.warning("The model predicts: Did not survive")

            st.caption(
                "The probability is the model's estimate for the supplied inputs; "
                "it should not be interpreted as a guarantee."
            )
        except FileNotFoundError:
            st.error("The model file could not be found. Check that model.joblib is beside app.py.")
        except (ValueError, TypeError) as exc:
            st.error(f"Please check the passenger inputs. Details: {exc}")
        except Exception as exc:
            st.error("The prediction could not be completed. Please check the model and package versions.")
            st.caption(f"Technical detail: {exc}")

st.divider()
st.caption(
    "Model: Decision Tree Classifier | Dataset: Seaborn Titanic dataset | "
    "Input feature order: pclass, sex, age, fare"
)
