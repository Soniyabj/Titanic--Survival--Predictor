import streamlit as st
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Table
import io




# Page config
st.set_page_config(
    page_title="Titanic ML Dashboard",
    page_icon="🚢",
    layout="centered"
)

# Custom styling (SECOND — place here)
st.markdown("""
    <style>
    .main {
        background-color: #0E1117;
    }
    h1, h2, h3 {
        color: #FFFFFF;
        text-align: center;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        height: 3em;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)


# Load models
logistic_model = joblib.load("model/logistic_model.pkl")
rf_model = joblib.load("model/rf_model.pkl")

def generate_pdf_report(details, probability, prediction, model_name):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer)

    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("<b>Titanic Survival Prediction Report</b>", styles["Title"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph(f"<b>Model Used:</b> {model_name}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Survival Probability:</b> {probability:.2f}%", styles["Normal"]))
    elements.append(Paragraph(f"<b>Prediction:</b> {'Likely to Survive' if prediction==1 else 'Less Likely to Survive'}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    data = [[key, str(value)] for key, value in details.items()]
    table = Table(data)
    elements.append(table)

    doc.build(elements)
    buffer.seek(0)

    return buffer


# Load dataset for analytics
df = pd.read_csv("data/train.csv")

# Title
st.title("🚢 Titanic Survival Prediction Dashboard")
st.markdown("Professional ML Project | Logistic Regression vs Random Forest")


# Tabs
# tab1, tab2, tab3 = st.tabs(["🧠 Prediction", "📊 Analytics", "🤖 Model Comparison"])

# =========================
# TAB 1 — Prediction
# =========================
# with tab1:

#     st.subheader("Enter Passenger Details")

#     col1, col2 = st.columns(2)

#     with col1:
#         pclass = st.selectbox("Passenger Class", [1, 2, 3])
#         sex = st.selectbox("Gender", ["Male", "Female"])
#         age = st.slider("Age", 0, 80, 25)
#         fare = st.number_input("Fare", 0.0, 600.0, 32.0)

#     with col2:
#         sibsp = st.number_input("Siblings / Spouse", 0, 8, 0)
#         parch = st.number_input("Parents / Children", 0, 6, 0)
#         embarked = st.selectbox("Embarked", ["S", "C", "Q"])
#         model_choice = st.selectbox("Select Model", ["Logistic Regression", "Random Forest"])

#     # Manual feature engineering for prediction
#     sex_val = 1 if sex == "Female" else 0
#     family_size = sibsp + parch + 1
#     is_alone = 1 if family_size == 1 else 0
#     age_group = 0 if age <= 12 else 1 if age <= 18 else 2 if age <= 40 else 3 if age <= 60 else 4
#     embarked_val = {"S": 0, "C": 1, "Q": 2}[embarked]

#     # Dummy title (simplified for prediction)
#     title_val = 0 if sex == "Male" else 1

#     input_data = np.array([[
#         pclass,
#         sex_val,
#         age,
#         fare,
#         title_val,
#         family_size,
#         is_alone,
#         age_group,
#         embarked_val
#     ]])

#     if st.button("Predict Survival"):

#         if model_choice == "Logistic Regression":
#             model = logistic_model
#         else:
#             model = rf_model

#         prediction = model.predict(input_data)[0]
#         probability = model.predict_proba(input_data)[0][1]

#         st.markdown("### Prediction Result")

#         if prediction == 1:
#             st.success(f"🟢 Likely to Survive (Probability: {probability:.2f})")
#         else:
#             st.error(f"🔴 Less Likely to Survive (Probability: {probability:.2f})")

#         st.progress(int(probability * 100))


# # =========================
# # TAB 2 — Analytics
# # =========================
# with tab2:

#     st.subheader("Exploratory Data Analysis")

#     fig1, ax1 = plt.subplots(figsize=(6,4))
#     df.groupby("Sex")["Survived"].mean().plot(kind="bar", ax=ax1)
#     ax1.set_title("Survival Rate by Gender")
#     st.pyplot(fig1)

#     fig2, ax2 = plt.subplots(figsize=(6,4))
#     df.groupby("Pclass")["Survived"].mean().plot(kind="bar", ax=ax2)
#     ax2.set_title("Survival Rate by Passenger Class")
#     st.pyplot(fig2)


# # =========================
# # TAB 3 — Model Comparison
# # =========================
# with tab3:

#     st.subheader("Model Performance Overview")

#     st.markdown("""
#     - Logistic Regression: Interpretable linear model
#     - Random Forest: Ensemble-based, handles non-linearity
#     """)

#     st.info("Random Forest typically performs slightly better on this dataset.")


# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🧠 Prediction", "📊 Analytics", "🤖 Model Comparison"]
)

if page == "🧠 Prediction":

    st.header("Enter Passenger Details")

    col1, col2 = st.columns(2)

    with col1:
        pclass = st.selectbox("Passenger Class", [1, 2, 3])
        sex = st.selectbox("Gender", ["Male", "Female"])
        age = st.slider("Age", 0, 80, 25)
        fare = st.number_input("Fare", 0.0, 600.0, 32.0)

    with col2:
        sibsp = st.number_input("Siblings / Spouse", 0, 8, 0)
        parch = st.number_input("Parents / Children", 0, 6, 0)
        embarked = st.selectbox("Embarked", ["S", "C", "Q"])
        model_choice = st.selectbox("Select Model", ["Logistic Regression", "Random Forest"])

    sex_val = 1 if sex == "Female" else 0
    family_size = sibsp + parch + 1
    is_alone = 1 if family_size == 1 else 0
    age_group = 0 if age <= 12 else 1 if age <= 18 else 2 if age <= 40 else 3 if age <= 60 else 4
    embarked_val = {"S": 0, "C": 1, "Q": 2}[embarked]
    title_val = 0 if sex == "Male" else 1

    input_data = np.array([[
        pclass,
        sex_val,
        age,
        fare,
        title_val,
        family_size,
        is_alone,
        age_group,
        embarked_val
    ]])

    if st.button("Predict Survival"):

        model = logistic_model if model_choice == "Logistic Regression" else rf_model
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]

        if prediction == 1:
            st.success(f"🟢 Likely to Survive (Probability: {probability:.2f})")
        else:
            st.error(f"🔴 Less Likely to Survive (Probability: {probability:.2f})")

        # Animated Gauge
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=probability * 100,
            title={'text': "Survival Probability (%)"},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "#00CC96"},
                'steps': [
                    {'range': [0, 40], 'color': "#FF4B4B"},
                    {'range': [40, 70], 'color': "#FFA500"},
                    {'range': [70, 100], 'color': "#00CC96"}
                ],
            }
        ))

        st.plotly_chart(fig, use_container_width=True)

        # Prepare details for report
        details = {
            "Passenger Class": pclass,
            "Gender": sex,
            "Age": age,
            "Fare": fare,
            "Siblings/Spouse": sibsp,
            "Parents/Children": parch,
            "Embarked": embarked
        }

        pdf_file = generate_pdf_report(
            details,
            probability * 100,
            prediction,
            model_choice
        )

        st.download_button(
            label="📄 Download Prediction Report",
            data=pdf_file,
            file_name="titanic_prediction_report.pdf",
            mime="application/pdf"
        )


elif page == "📊 Analytics":

        st.header("Exploratory Data Analysis")

        fig1, ax1 = plt.subplots(figsize=(6,4))
        df.groupby("Sex")["Survived"].mean().plot(kind="bar", ax=ax1)
        ax1.set_title("Survival Rate by Gender")
        st.pyplot(fig1)

        fig2, ax2 = plt.subplots(figsize=(6,4))
        df.groupby("Pclass")["Survived"].mean().plot(kind="bar", ax=ax2)
        ax2.set_title("Survival Rate by Passenger Class")
        st.pyplot(fig2)


elif page == "🤖 Model Comparison":

    st.header("Model Performance & Feature Importance")

    st.subheader("Model Summary")

    st.markdown("""
    **Logistic Regression**
    - Linear & interpretable model
    - Good baseline performance

    **Random Forest**
    - Ensemble model
    - Captures non-linear patterns
    - Typically performs better on structured datasets
    """)

    st.markdown("---")

    st.subheader("Random Forest Feature Importance")

    feature_names = [
        "Pclass",
        "Sex",
        "Age",
        "Fare",
        "Title",
        "FamilySize",
        "IsAlone",
        "AgeGroup",
        "Embarked"
    ]

    importances = rf_model.feature_importances_

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importances
    }).sort_values(by="Importance", ascending=False)

    fig, ax = plt.subplots(figsize=(6,4))
    sns.barplot(
        x="Importance",
        y="Feature",
        data=importance_df,
        ax=ax
    )

    ax.set_title("Feature Importance (Random Forest)")
    st.pyplot(fig)
    

