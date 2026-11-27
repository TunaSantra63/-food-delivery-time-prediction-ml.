'''import streamlit as st
import pandas as pd
import pickle

# STEP 1: Configure the web application
st.set_page_config(
    page_title="Food Delivery Time Predictor", page_icon="🍔", layout="centered"
)


# STEP 2: Load the trained model
@st.cache_resource
def load_model():
    with open("delivery_model.pkl", "rb") as file:
        package = pickle.load(file)
    return package["model"], package["features"]


model, features = load_model()

# STEP 3: Display the application heading
st.title("🍔 Food Delivery Time Predictor")

st.write("Estimate food delivery time using a trained " "Linear Regression model.")

st.info("Enter the details of a new order to estimate " "its delivery duration.")

# STEP 4: Collect delivery information
st.subheader("Enter Delivery Details")

distance_km = st.number_input(
    "Delivery distance (km)", min_value=0.1, max_value=50.0, value=5.0, step=0.5
)

preparation_time_min = st.number_input(
    "Food preparation time (minutes)", min_value=1, max_value=120, value=15
)

traffic_level = st.selectbox(
    "Traffic level",
    options=[1, 2, 3, 4],
    format_func=lambda x: {
        1: "1 - Low",
        2: "2 - Moderate",
        3: "3 - High",
        4: "4 - Severe",
    }[x],
)

weather_severity = st.selectbox(
    "Weather severity",
    options=[0, 1, 2, 3],
    format_func=lambda x: {
        0: "0 - Clear",
        1: "1 - Light adverse weather",
        2: "2 - Bad weather",
        3: "3 - Severe weather",
    }[x],
)

rider_experience_years = st.number_input(
    "Rider experience (years)", min_value=0, max_value=50, value=3
)

# STEP 5: Predict when the user clicks the button
if st.button("Predict Delivery Time", type="primary"):

    # Prepare the new input
    new_delivery = pd.DataFrame(
        [
            [
                distance_km,
                preparation_time_min,
                traffic_level,
                weather_severity,
                rider_experience_years,
            ]
        ],
        columns=features,
    )

    # Make the prediction
    prediction = model.predict(new_delivery)[0]

    # Prevent a negative displayed duration
    prediction = max(0, prediction)

    # Display the result
    st.success(f"Estimated delivery time: {prediction:.1f} minutes")

    st.caption("This is a model estimate, not a guaranteed arrival time.")

st.divider()

st.caption(
    "Educational project | Python | Pandas | " "Scikit-learn | Pickle | Streamlit"
)'''







import streamlit as st
import pandas as pd
import pickle

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Food Delivery AI",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* Main background */
.stApp {
    background: linear-gradient(135deg, #0b1220, #111c30);
    color: #f8fafc;
}

/* Main content width */
.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Header */
.hero {
    background: linear-gradient(120deg, #192b46, #263c5c);
    padding: 35px;
    border-radius: 22px;
    border: 1px solid #344b68;
    margin-bottom: 25px;
    text-align: center;
}

.hero h1 {
    color: #ffffff;
    font-size: 38px;
    margin-bottom: 10px;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
}

/* Section cards */
.panel {
    background: #172337;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #2d405a;
    margin-bottom: 20px;
}

/* Input labels */
.stNumberInput label,
.stSelectbox label {
    color: #e2e8f0 !important;
    font-weight: 600 !important;
}

/* Input backgrounds */
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #202f45 !important;
    color: #ffffff !important;
    border-radius: 10px;
}

/* Primary button */
.stButton > button {
    width: 100%;
    min-height: 52px;
    background: linear-gradient(90deg, #f97316, #ea580c);
    color: white;
    font-weight: 700;
    font-size: 17px;
    border: none;
    border-radius: 12px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #fb923c, #f97316);
    color: white;
    border: none;
}

/* Result card */
.result-card {
    background: linear-gradient(120deg, #153c35, #174b40);
    border: 1px solid #27856c;
    padding: 28px;
    border-radius: 18px;
    text-align: center;
    margin-top: 20px;
}

.result-label {
    color: #a7f3d0;
    font-size: 16px;
}

.result-value {
    color: #ffffff;
    font-size: 43px;
    font-weight: 800;
    margin: 8px 0;
}

.result-note {
    color: #d1fae5;
    font-size: 13px;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    padding: 20px 0;
}

/* Subheadings */
h2, h3 {
    color: #f8fafc !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD TRAINED MODEL ----------------
@st.cache_resource
def load_model():
    with open("delivery_model.pkl", "rb") as file:
        package = pickle.load(file)

    return package["model"], package["features"]


model, features = load_model()


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>🍔 Food Delivery AI</h1>
    <p>Smart delivery time estimation powered by Machine Learning</p>
    <p>Enter your order details and get an estimated delivery time.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT FORM ----------------
left_space, main_content, right_space = st.columns([0.5, 5, 0.5])

with main_content:
    st.markdown("## 📦 Delivery Details")
    st.caption("Provide the information below to estimate your delivery duration.")

    with st.container(border=True):
        col1, col2 = st.columns(2)

        with col1:
            distance_km = st.number_input(
                "📍 Delivery distance (km)",
                min_value=0.1,
                max_value=50.0,
                value=5.0,
                step=0.5
            )

            preparation_time_min = st.number_input(
                "🍳 Food preparation time (minutes)",
                min_value=1,
                max_value=120,
                value=15
            )

            rider_experience_years = st.number_input(
                "🛵 Rider experience (years)",
                min_value=0,
                max_value=50,
                value=3
            )

        with col2:
            traffic_level = st.selectbox(
                "🚦 Traffic level",
                options=[1, 2, 3, 4],
                format_func=lambda x: {
                    1: "1 - Low",
                    2: "2 - Moderate",
                    3: "3 - High",
                    4: "4 - Severe"
                }[x]
            )

            weather_severity = st.selectbox(
                "🌦️ Weather severity",
                options=[0, 1, 2, 3],
                format_func=lambda x: {
                    0: "0 - Clear",
                    1: "1 - Light adverse weather",
                    2: "2 - Bad weather",
                    3: "3 - Severe weather"
                }[x]
            )

        st.markdown("---")

        predict_button = st.button(
            "🚀 Predict Delivery Time",
            type="primary",
            use_container_width=True
        )


    # ---------------- PREDICTION ----------------
    if predict_button:
        new_delivery = pd.DataFrame(
            [[
                distance_km,
                preparation_time_min,
                traffic_level,
                weather_severity,
                rider_experience_years
            ]],
            columns=features
        )

        prediction = model.predict(new_delivery)[0]
        prediction = max(0, prediction)

        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">✨ Estimated Delivery Time</div>
            <div class="result-value">{prediction:.1f} minutes</div>
            <div class="result-note">
                Your estimated delivery duration based on the provided details.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.info(
            "💡 This is a machine learning estimate, not a guaranteed arrival time."
        )


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Food Delivery AI | Python · Pandas · Scikit-learn · Streamlit
    <br><br>
    Educational Machine Learning Project
</div>
""", unsafe_allow_html=True)

