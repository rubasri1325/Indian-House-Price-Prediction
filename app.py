
import streamlit as st
import joblib
import pandas as pd

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Indian House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# --------------------------------
# 2. Load Trained Models
# --------------------------------

try:
    bundle = joblib.load("dashboard_bundle.pkl")

    rf_model = bundle["random_forest"]
    lr_model = bundle["linear_regression"]
    preprocessor = bundle["preprocessor"]

    feature_columns = bundle["feature_columns"]
    numerical_features = bundle["numerical_features"]
    categorical_features = bundle["categorical_features"]

    numeric_defaults = bundle["numeric_defaults"]
    categorical_defaults = bundle["categorical_defaults"]

except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# --------------------------------
# 3. Dashboard Heading
# --------------------------------

st.title("🏠 Indian House Price Prediction")

st.write(
    "Predict house prices in India using Machine Learning."
)

st.success("Models loaded successfully!")

st.divider()

# --------------------------------
# 4. Dataset Information
# --------------------------------

st.header("📊 Dataset Information")

with st.expander("View Dataset Features"):
    st.write("Numerical Features:", numerical_features)
    st.write("Categorical Features:", categorical_features)
    st.write("All Features:", feature_columns)

st.divider()

# --------------------------------
# 5. House Details Input
# --------------------------------

st.header("🏡 Enter House Details")

input_data = {}

col1, col2 = st.columns(2)

# Numerical Features
with col1:

    st.subheader("Numerical Features")

    for feature in numerical_features:

        default_value = float(numeric_defaults[feature])

        input_data[feature] = st.number_input(
            feature.replace("_", " ").title(),
            min_value=0.0,
            value=max(0.0, default_value),
            step=1.0
        )

# Categorical Features
with col2:

    st.subheader("Categorical Features")

    for feature in categorical_features:

        default_value = str(categorical_defaults[feature])

        input_data[feature] = st.text_input(
            feature.replace("_", " ").title(),
            value=default_value
        )

st.divider()

# --------------------------------
# 6. Select Machine Learning Model
# --------------------------------

st.header("🤖 Select Machine Learning Model")

selected_model = st.selectbox(
    "Choose Prediction Model",
    ["Random Forest", "Linear Regression"]
)

# --------------------------------
# 7. Predict House Price
# --------------------------------

if st.button("🔍 Predict House Price", type="primary"):

    try:

        # Convert input into DataFrame
        input_df = pd.DataFrame([input_data])

        # Arrange features in training order
        input_df = input_df[feature_columns]

        # Preprocess input data
        transformed_data = preprocessor.transform(input_df)

        # Select model
        if selected_model == "Random Forest":

            prediction = rf_model.predict(
                transformed_data
            )[0]

        else:

            prediction = lr_model.predict(
                transformed_data
            )[0]

        # Display result
        st.divider()

        st.header("💰 Prediction Result")

        st.success(
            f"Estimated House Price: ₹ {prediction:,.2f}"
        )

        st.info(
            f"Selected Model: {selected_model}"
        )

    except Exception as e:

        st.error(f"Prediction Error: {e}")

# --------------------------------
# 8. Footer
# --------------------------------

st.divider()

st.caption(
    "Indian House Price Prediction | Machine Learning Project"
)
