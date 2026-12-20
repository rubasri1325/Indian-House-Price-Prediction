
import streamlit as st
import joblib
import pandas as pd
import mysql.connector
from mysql.connector import Error

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Indian House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

def get_connection():

    try:
        connection = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            port=st.secrets["mysql"]["port"],
            user=st.secrets["mysql"]["user"],
            password=st.secrets["mysql"]["password"],
            database=st.secrets["mysql"]["database"]
        )

        return connection

    except Exception as e:
        st.error(f"MySQL Connection Error: {e}")
        return None


# ==========================================
# 3. SAVE PREDICTION
# ==========================================

def save_prediction(input_data, selected_model, prediction):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        INSERT INTO prediction_history (
            location, carpet_area, bathroom, balcony,
            floor_number, total_floors, parking_count,
            status, transaction_type, furnishing,
            facing, overlooking, society, ownership,
            super_area, parking_type, selected_model,
            predicted_price
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s, %s
        )
        """

        values = (
            str(input_data["location"]),
            float(input_data["Carpet Area"]),
            int(input_data["Bathroom"]),
            int(input_data["Balcony"]),
            int(input_data["Floor_Number"]),
            int(input_data["Total_Floors"]),
            int(input_data["Parking_Count"]),
            str(input_data["Status"]),
            str(input_data["Transaction"]),
            str(input_data["Furnishing"]),
            str(input_data["facing"]),
            str(input_data["overlooking"]),
            str(input_data["Society"]),
            str(input_data["Ownership"]),
            str(input_data["Super Area"]),
            str(input_data["Parking_Type"]),
            selected_model,
            float(prediction)
        )

        cursor.execute(query, values)
        connection.commit()

        return True

    except Error as e:
        st.error(f"Database Save Error: {e}")
        return False

    finally:

        if cursor:
            cursor.close()

        connection.close()


# ==========================================
# 4. GET PREDICTION HISTORY
# ==========================================

def get_prediction_history():

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM prediction_history
            ORDER BY prediction_date DESC
        """)

        records = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        history_df = pd.DataFrame(
            records,
            columns=columns
        )

        return history_df

    except Error as e:

        st.error(f"History Error: {e}")
        return pd.DataFrame()

    finally:

        if cursor:
            cursor.close()

        connection.close()


# ==========================================
# 5. LOAD MACHINE LEARNING MODELS
# ==========================================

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


# ==========================================
# 6. DASHBOARD HEADING
# ==========================================

st.title("🏠 Indian House Price Prediction")

st.write(
    "Predict Indian house prices using Machine Learning "
    "and analyze prediction records using MySQL."
)

st.success("Machine Learning Models Loaded Successfully!")

st.divider()


# ==========================================
# 7. DATASET INFORMATION
# ==========================================

st.header("📊 Dataset Information")

with st.expander("View Dataset Features"):

    st.write("Numerical Features:", numerical_features)

    st.write("Categorical Features:", categorical_features)

    st.write("All Features:", feature_columns)

st.divider()


# ==========================================
# 8. HOUSE DETAILS INPUT
# ==========================================

st.header("🏡 Enter House Details")

input_data = {}

col1, col2 = st.columns(2)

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

with col2:

    st.subheader("Categorical Features")

    for feature in categorical_features:

        default_value = str(categorical_defaults[feature])

        input_data[feature] = st.text_input(
            feature.replace("_", " ").title(),
            value=default_value
        )

st.divider()


# ==========================================
# 9. SELECT MACHINE LEARNING MODEL
# ==========================================

st.header("🤖 Select Machine Learning Model")

selected_model = st.selectbox(
    "Choose Prediction Model",
    ["Random Forest", "Linear Regression"]
)


# ==========================================
# 10. PREDICT HOUSE PRICE
# ==========================================

if st.button("🔍 Predict House Price", type="primary"):

    try:

        input_df = pd.DataFrame([input_data])

        input_df = input_df[feature_columns]

        transformed_data = preprocessor.transform(input_df)

        if selected_model == "Random Forest":

            prediction = rf_model.predict(
                transformed_data
            )[0]

        else:

            prediction = lr_model.predict(
                transformed_data
            )[0]

        st.divider()

        st.header("💰 Prediction Result")

        st.success(
            f"Estimated House Price: ₹ {prediction:,.2f}"
        )

        st.info(f"Selected Model: {selected_model}")

        saved = save_prediction(
            input_data,
            selected_model,
            prediction
        )

        if saved:

            st.success(
                "✅ Prediction saved successfully in MySQL!"
            )

        else:

            st.warning(
                "Prediction completed, but database saving failed."
            )

    except Exception as e:

        st.error(f"Prediction Error: {e}")


st.divider()


# ==========================================
# 11. ANALYTICS DASHBOARD
# ==========================================

st.header("📈 Prediction Analytics Dashboard")

if st.button("🔄 Refresh Analytics"):

    st.rerun()

history_df = get_prediction_history()

if not history_df.empty:

    history_df["predicted_price"] = pd.to_numeric(
        history_df["predicted_price"],
        errors="coerce"
    )

    history_df = history_df.dropna(
        subset=["predicted_price"]
    )

    if not history_df.empty:

        # ==================================
        # 12. ANALYTICS CARDS
        # ==================================

        total_predictions = len(history_df)

        average_price = history_df["predicted_price"].mean()

        highest_price = history_df["predicted_price"].max()

        lowest_price = history_df["predicted_price"].min()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Predictions",
            total_predictions
        )

        col2.metric(
            "Average Price",
            f"₹ {average_price:,.0f}"
        )

        col3.metric(
            "Highest Price",
            f"₹ {highest_price:,.0f}"
        )

        col4.metric(
            "Lowest Price",
            f"₹ {lowest_price:,.0f}"
        )

        st.divider()

        # ==================================
        # 13. LOCATION ANALYSIS
        # ==================================

        st.subheader("📍 Predictions by Location")

        location_data = (
            history_df.groupby("location")
            .size()
            .sort_values(ascending=False)
        )

        st.bar_chart(location_data)

        st.divider()

        # ==================================
        # 14. MODEL COMPARISON
        # ==================================

        st.subheader("🤖 Model Usage Comparison")

        model_data = history_df[
            "selected_model"
        ].value_counts()

        st.bar_chart(model_data)

        st.divider()

        # ==================================
        # 15. PRICE ANALYSIS
        # ==================================

        st.subheader("💰 House Price Analysis")

        history_df["prediction_date"] = pd.to_datetime(
            history_df["prediction_date"]
        )

        price_data = (
            history_df.sort_values("prediction_date")
            .set_index("prediction_date")["predicted_price"]
        )

        if len(price_data) >= 2:

            st.line_chart(price_data)

        else:

            st.info(
                "At least 2 predictions are required "
                "to display the house price trend."
            )

        st.divider()

        # ==================================
        # 16. COMPLETE PREDICTION HISTORY
        # ==================================

        st.subheader("📜 Complete Prediction History")

        # CSV DOWNLOAD BUTTON

        csv = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download Prediction History (CSV)",
            data=csv,
            file_name="house_price_prediction_history.csv",
            mime="text/csv"
        )

        # DISPLAY HISTORY TABLE

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No valid prediction records available.")

else:

    st.info(
        "No prediction history available. "
        "Make your first house price prediction!"
    )


# ==========================================
# 17. FOOTER
# ==========================================

st.divider()

st.caption(
    "Indian House Price Prediction | "
    "Machine Learning + Streamlit + MySQL + Data Analytics"
)
