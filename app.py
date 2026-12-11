import joblib
import streamlit as st

st.title("Rozpoznawanie irysów")

with st.form("iris_form"):
    sepal_length = st.number_input(
        "Długość działki kielicha (cm)",
        min_value=0.1,
        value=5.1,
        step=0.1,
    )
    sepal_width = st.number_input(
        "Szerokość działki kielicha (cm)",
        min_value=0.1,
        value=5.1,
        step=0.1,
    )
    petal_length = st.number_input(
        "Długość płatka (cm)",
        min_value=0.1,
        value=5.1,
        step=0.1,
    )
    petal_width = st.number_input(
        "Szerokość płatka (cm)",
        min_value=0.1,
        value=5.1,
        step=0.1,
    )


    submitted = st.form_submit_button("Rozpoznaj")


loaded_pipeline = joblib.load("iris_model.joblib")

import pandas as pd

if submitted:
    new_data = pd.DataFrame(
        [[sepal_length, sepal_width, petal_length, petal_width]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)",
        ],
    )


prediction = loaded_pipeline.predict(new_data)[0]

species = ["setosa", "versicolor", "virginica"]
st.success(f"Rozpoznany gatunek: Iris {species[int(prediction)]}")




