import streamlit as st
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib import colors
import io

# Page config
st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        background-attachment: fixed;
    }
    
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 20% 50%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(74, 144, 226, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 40% 20%, rgba(49, 205, 207, 0.2) 0%, transparent 50%);
        pointer-events: none;
        z-index: 0;
    }
    
    .main {
        background: transparent;
    }
    
    h1 {
        color: #ffffff;
        text-align: center;
        font-size: 3.5rem;
        font-weight: 700;
        text-shadow: 0 0 20px rgba(74, 144, 226, 0.5),
                     0 0 40px rgba(49, 205, 207, 0.3);
        letter-spacing: 2px;
        margin-bottom: 10px;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from {
            text-shadow: 0 0 20px rgba(74, 144, 226, 0.5),
                         0 0 40px rgba(49, 205, 207, 0.3);
        }
        to {
            text-shadow: 0 0 30px rgba(74, 144, 226, 0.8),
                         0 0 60px rgba(49, 205, 207, 0.5);
        }
    }
    
    h2 {
        color: #4a90e2;
        font-weight: 600;
        text-shadow: 0 2px 10px rgba(74, 144, 226, 0.3);
        border-left: 4px solid #31cdcf;
        padding-left: 15px;
        margin-top: 20px;
    }
    
    h3 {
        color: #31cdcf;
        font-weight: 500;
        text-shadow: 0 2px 8px rgba(49, 205, 207, 0.3);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        height: 3.5em;
        width: 100%;
        font-weight: 600;
        font-size: 1.1rem;
        border: none;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.6);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    .metric-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        padding: 25px;
        border-radius: 20px;
        backdrop-filter: blur(20px);
        border: 2px solid rgba(255,255,255,0.1);
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(74, 144, 226, 0.4);
        border: 2px solid rgba(74, 144, 226, 0.5);
    }
    
    .stSelectbox, .stNumberInput, .stSlider {
        background: rgba(255,255,255,0.05);
        border-radius: 10px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(255,255,255,0.05);
        border-radius: 15px;
        padding: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        color: #ffffff;
        font-weight: 600;
        padding: 10px 20px;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, rgba(15, 32, 39, 0.95) 0%, rgba(44, 83, 100, 0.95) 100%);
        backdrop-filter: blur(10px);
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(15, 32, 39, 0.95) 0%, rgba(44, 83, 100, 0.95) 100%);
    }
    
    .stRadio > label {
        color: #ffffff;
        font-weight: 500;
        font-size: 1.1rem;
    }
    
    .stMarkdown {
        color: #e0e0e0;
    }
    
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .uploadedFile {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        border: 2px dashed rgba(74, 144, 226, 0.5);
    }
    
    .stAlert {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        border-left: 4px solid #31cdcf;
    }
    
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #4a90e2, transparent);
        margin: 30px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Load models
@st.cache_resource
def load_models():
    logistic = joblib.load("model/logistic_model.pkl")
    rf = joblib.load("model/rf_model.pkl")
    return logistic, rf

logistic_model, rf_model = load_models()

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("data/train.csv")

df = load_data()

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
    
    data = [["Parameter", "Value"]] + [[key, str(value)] for key, value in details.items()]
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(table)
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def prepare_input(pclass, sex, age, fare, sibsp, parch, embarked):
    sex_val = 1 if sex == "Female" else 0
    family_size = sibsp + parch + 1
    is_alone = 1 if family_size == 1 else 0
    age_group = 0 if age <= 12 else 1 if age <= 18 else 2 if age <= 40 else 3 if age <= 60 else 4
    embarked_val = {"S": 0, "C": 1, "Q": 2}[embarked]
    title_val = 0 if sex == "Male" else 1
    
    return np.array([[pclass, sex_val, age, fare, title_val, family_size, is_alone, age_group, embarked_val]])

# Title
st.markdown("""
    <div style='text-align: center; padding: 20px 0;'>
        <h1 style='margin: 0;'>🚢 Titanic Survival Predictor</h1>
        <p style='color: #31cdcf; font-size: 1.3rem; font-weight: 300; margin-top: 10px; letter-spacing: 3px;'>
            ✨ ADVANCED ML DASHBOARD WITH INTERACTIVE ANALYTICS ✨
        </p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/f/fd/RMS_Titanic_3.jpg/300px-RMS_Titanic_3.jpg", use_container_width=True)
st.sidebar.title("🎯 Navigation")
page = st.sidebar.radio("", ["🏠 Home", "🧠 Prediction", "📊 Analytics", "🤖 Model Insights", "📁 Batch Prediction"])

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%);
            padding: 15px; border-radius: 10px; border: 1px solid rgba(102, 126, 234, 0.3);'>
    <p style='color: #31cdcf; font-weight: 600; margin: 0;'>💡 Tip</p>
    <p style='color: #e0e0e0; font-size: 0.9rem; margin: 5px 0 0 0;'>Use interactive charts to explore data patterns!</p>
</div>
""", unsafe_allow_html=True)

# HOME PAGE
if page == "🏠 Home":
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='metric-card'>
        <h3 style='text-align:center; margin-bottom: 15px;'>📊 Dataset</h3>
        <p style='text-align:center; font-size:3rem; font-weight:700; margin: 20px 0;
                  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                  -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>{}</p>
        <p style='text-align:center; color: #b0b0b0; font-size: 1.1rem;'>Total Passengers</p>
        </div>
        """.format(len(df)), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='metric-card'>
        <h3 style='text-align:center; margin-bottom: 15px;'>✅ Survived</h3>
        <p style='text-align:center; font-size:3rem; font-weight:700; margin: 20px 0;
                  background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
                  -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>{:.1f}%</p>
        <p style='text-align:center; color: #b0b0b0; font-size: 1.1rem;'>Survival Rate</p>
        </div>
        """.format(df['Survived'].mean() * 100), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='metric-card'>
        <h3 style='text-align:center; margin-bottom: 15px;'>🤖 Models</h3>
        <p style='text-align:center; font-size:3rem; font-weight:700; margin: 20px 0;
                  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                  -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>2</p>
        <p style='text-align:center; color: #b0b0b0; font-size: 1.1rem;'>ML Algorithms</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style='background: rgba(255,255,255,0.05); padding: 25px; border-radius: 15px; 
                    border-left: 4px solid #667eea;'>
            <h2 style='border: none; padding: 0; margin-bottom: 15px;'>📖 About This Project</h2>
            <p style='color: #e0e0e0; line-height: 1.8; font-size: 1.05rem;'>
                This professional ML dashboard predicts Titanic passenger survival using:<br><br>
                <span style='color: #4a90e2;'>• <b>Logistic Regression</b></span>: Linear interpretable model<br>
                <span style='color: #31cdcf;'>• <b>Random Forest</b></span>: Ensemble learning for complex patterns<br><br>
                <b style='color: #667eea;'>Features:</b><br>
                ✓ Real-time predictions with probability scores<br>
                ✓ Interactive data visualizations<br>
                ✓ Batch prediction support<br>
                ✓ PDF report generation
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: rgba(255,255,255,0.05); padding: 25px; border-radius: 15px; 
                    border-left: 4px solid #31cdcf;'>
            <h2 style='border: none; padding: 0; margin-bottom: 15px;'>🎯 Quick Stats</h2>
        </div>
        """, unsafe_allow_html=True)
        survival_by_class = df.groupby('Pclass')['Survived'].mean() * 100
        
        fig = go.Figure(data=[
            go.Bar(x=['1st Class', '2nd Class', '3rd Class'], 
                   y=survival_by_class.values,
                   marker_color=['#00d2ff', '#3a7bd5', '#667eea'],
                   text=[f'{v:.1f}%' for v in survival_by_class.values],
                   textposition='auto')
        ])
        fig.update_layout(
            title="Survival Rate by Class",
            yaxis_title="Survival Rate (%)",
            template="plotly_dark",
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#ffffff')
        )
        st.plotly_chart(fig, use_container_width=True)

# PREDICTION PAGE
elif page == "🧠 Prediction":
    st.markdown("""
    <div style='text-align: center; margin-bottom: 30px;'>
        <h1 style='font-size: 2.5rem;'>🎯 Make a Prediction</h1>
        <p style='color: #31cdcf; font-size: 1.1rem;'>Enter passenger details to predict survival probability</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pclass = st.selectbox("🎫 Passenger Class", [1, 2, 3], help="1=First, 2=Second, 3=Third")
        sex = st.selectbox("👤 Gender", ["Male", "Female"])
        age = st.slider("🎂 Age", 0, 80, 25)
    
    with col2:
        fare = st.number_input("💰 Fare ($)", 0.0, 600.0, 32.0)
        sibsp = st.number_input("👨‍👩‍👧 Siblings/Spouse", 0, 8, 0)
        parch = st.number_input("👶 Parents/Children", 0, 6, 0)
    
    with col3:
        embarked = st.selectbox("🚢 Port of Embarkation", ["S", "C", "Q"], 
                                help="S=Southampton, C=Cherbourg, Q=Queenstown")
        model_choice = st.selectbox("🤖 Select Model", ["Random Forest", "Logistic Regression"])
        st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🔮 Predict Survival", use_container_width=True):
        input_data = prepare_input(pclass, sex, age, fare, sibsp, parch, embarked)
        model = rf_model if model_choice == "Random Forest" else logistic_model
        
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if prediction == 1:
                st.success(f"### ✅ Likely to Survive")
                st.markdown(f"**Confidence:** {probability*100:.1f}%")
            else:
                st.error(f"### ❌ Less Likely to Survive")
                st.markdown(f"**Confidence:** {(1-probability)*100:.1f}%")
            
            # Feature summary
            st.markdown("**Input Summary:**")
            st.write(f"- Class: {pclass} | Gender: {sex} | Age: {age}")
            st.write(f"- Fare: ${fare:.2f} | Family: {sibsp+parch}")
        
        with col2:
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=probability * 100,
                title={'text': "Survival Probability", 'font': {'size': 24, 'color': 'white'}},
                delta={'reference': 50, 'increasing': {'color': "green"}},
                gauge={
                    'axis': {'range': [0, 100], 'tickcolor': "white"},
                    'bar': {'color': "#00d2ff"},
                    'bgcolor': "rgba(255,255,255,0.1)",
                    'steps': [
                        {'range': [0, 40], 'color': "#ff4444"},
                        {'range': [40, 70], 'color': "#ffaa00"},
                        {'range': [70, 100], 'color': "#00ff88"}
                    ],
                    'threshold': {
                        'line': {'color': "white", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font={'color': "white"},
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Model comparison
        st.markdown("---")
        st.subheader("🔄 Compare Both Models")
        
        lr_pred = logistic_model.predict_proba(input_data)[0][1]
        rf_pred = rf_model.predict_proba(input_data)[0][1]
        
        comparison_df = pd.DataFrame({
            'Model': ['Logistic Regression', 'Random Forest'],
            'Survival Probability': [lr_pred * 100, rf_pred * 100]
        })
        
        fig = px.bar(comparison_df, x='Model', y='Survival Probability',
                     color='Survival Probability',
                     color_continuous_scale='Blues',
                     text='Survival Probability')
        fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig.update_layout(template="plotly_dark", height=300, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
        # PDF Report
        details = {
            "Passenger Class": pclass,
            "Gender": sex,
            "Age": age,
            "Fare": f"${fare:.2f}",
            "Siblings/Spouse": sibsp,
            "Parents/Children": parch,
            "Embarked": embarked
        }
        
        pdf_file = generate_pdf_report(details, probability * 100, prediction, model_choice)
        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_file,
            file_name="titanic_prediction.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# ANALYTICS PAGE
elif page == "📊 Analytics":
    st.markdown("""
    <div style='text-align: center; margin-bottom: 30px;'>
        <h1 style='font-size: 2.5rem;'>📊 Interactive Data Analytics</h1>
        <p style='color: #31cdcf; font-size: 1.1rem;'>Explore patterns and insights in the Titanic dataset</p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["👥 Demographics", "💰 Economics", "🔍 Correlations"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Gender survival
            gender_survival = df.groupby('Sex')['Survived'].agg(['sum', 'count'])
            gender_survival['rate'] = (gender_survival['sum'] / gender_survival['count']) * 100
            
            fig = go.Figure(data=[
                go.Bar(name='Survived', x=gender_survival.index, y=gender_survival['sum'], marker_color='#00ff88'),
                go.Bar(name='Died', x=gender_survival.index, y=gender_survival['count']-gender_survival['sum'], marker_color='#ff4444')
            ])
            fig.update_layout(
                title="Survival by Gender",
                barmode='stack',
                template="plotly_dark",
                height=350
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Age distribution
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=df[df['Survived']==1]['Age'].dropna(), 
                                       name='Survived', marker_color='#00ff88', opacity=0.7))
            fig.add_trace(go.Histogram(x=df[df['Survived']==0]['Age'].dropna(), 
                                       name='Died', marker_color='#ff4444', opacity=0.7))
            fig.update_layout(
                title="Age Distribution by Survival",
                barmode='overlay',
                template="plotly_dark",
                height=350
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Class survival
        class_survival = df.groupby('Pclass')['Survived'].mean() * 100
        fig = px.pie(values=class_survival.values, 
                     names=['1st Class', '2nd Class', '3rd Class'],
                     title="Survival Rate Distribution by Class",
                     color_discrete_sequence=['#00d2ff', '#3a7bd5', '#667eea'])
        fig.update_layout(template="plotly_dark", height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            # Fare vs Survival
            fig = px.box(df, x='Survived', y='Fare', color='Survived',
                         labels={'Survived': 'Survival Status', 'Fare': 'Fare ($)'},
                         title="Fare Distribution by Survival",
                         color_discrete_map={0: '#ff4444', 1: '#00ff88'})
            fig.update_layout(template="plotly_dark", height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Class vs Fare
            fig = px.violin(df, x='Pclass', y='Fare', color='Pclass',
                            title="Fare Distribution by Class",
                            color_discrete_sequence=['#00d2ff', '#3a7bd5', '#667eea'])
            fig.update_layout(template="plotly_dark", height=350, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        # Correlation heatmap
        numeric_cols = ['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare']
        corr_matrix = df[numeric_cols].corr()
        
        fig = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.columns,
            colorscale='RdBu',
            zmid=0,
            text=corr_matrix.values.round(2),
            texttemplate='%{text}',
            textfont={"size": 12}
        ))
        fig.update_layout(
            title="Feature Correlation Matrix",
            template="plotly_dark",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)

# MODEL INSIGHTS PAGE
elif page == "🤖 Model Insights":
    st.markdown("""
    <div style='text-align: center; margin-bottom: 30px;'>
        <h1 style='font-size: 2.5rem;'>🤖 Model Performance & Insights</h1>
        <p style='color: #31cdcf; font-size: 1.1rem;'>Understand how the models make predictions</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Model Comparison")
        st.markdown("""
        **Logistic Regression**
        - ✅ Fast & interpretable
        - ✅ Good for linear relationships
        - ⚠️ Limited with complex patterns
        
        **Random Forest**
        - ✅ Handles non-linearity
        - ✅ Feature importance insights
        - ✅ Better accuracy
        - ⚠️ Less interpretable
        """)
    
    with col2:
        st.subheader("🎯 Feature Importance")
        feature_names = ["Pclass", "Sex", "Age", "Fare", "Title", "FamilySize", "IsAlone", "AgeGroup", "Embarked"]
        importances = rf_model.feature_importances_
        
        importance_df = pd.DataFrame({
            'Feature': feature_names,
            'Importance': importances
        }).sort_values('Importance', ascending=True)
        
        fig = px.bar(importance_df, x='Importance', y='Feature', orientation='h',
                     title="Random Forest Feature Importance",
                     color='Importance',
                     color_continuous_scale='Blues')
        fig.update_layout(template="plotly_dark", height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Interactive feature explorer
    st.subheader("🔍 Interactive Feature Explorer")
    
    col1, col2 = st.columns(2)
    with col1:
        x_feature = st.selectbox("X-axis", ['Age', 'Fare', 'Pclass', 'SibSp', 'Parch'])
    with col2:
        y_feature = st.selectbox("Y-axis", ['Fare', 'Age', 'Pclass', 'SibSp', 'Parch'])
    
    fig = px.scatter(df, x=x_feature, y=y_feature, color='Survived',
                     size='Fare', hover_data=['Sex', 'Pclass'],
                     color_discrete_map={0: '#ff4444', 1: '#00ff88'},
                     title=f"{x_feature} vs {y_feature} (colored by Survival)")
    fig.update_layout(template="plotly_dark", height=500)
    st.plotly_chart(fig, use_container_width=True)

# BATCH PREDICTION PAGE
elif page == "📁 Batch Prediction":
    st.markdown("""
    <div style='text-align: center; margin-bottom: 30px;'>
        <h1 style='font-size: 2.5rem;'>📁 Batch Prediction</h1>
        <p style='color: #31cdcf; font-size: 1.1rem;'>Upload a CSV file with passenger data for bulk predictions</p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        batch_df = pd.read_csv(uploaded_file)
        st.success(f"✅ Loaded {len(batch_df)} records")
        
        st.subheader("Preview Data")
        st.dataframe(batch_df.head(), use_container_width=True)
        
        model_choice = st.selectbox("Select Model", ["Random Forest", "Logistic Regression"])
        
        if st.button("🚀 Run Batch Prediction"):
            model = rf_model if model_choice == "Random Forest" else logistic_model
            
            predictions = []
            probabilities = []
            
            for _, row in batch_df.iterrows():
                input_data = prepare_input(
                    row.get('Pclass', 3),
                    row.get('Sex', 'Male'),
                    row.get('Age', 30),
                    row.get('Fare', 32),
                    row.get('SibSp', 0),
                    row.get('Parch', 0),
                    row.get('Embarked', 'S')
                )
                pred = model.predict(input_data)[0]
                prob = model.predict_proba(input_data)[0][1]
                predictions.append(pred)
                probabilities.append(prob)
            
            batch_df['Prediction'] = predictions
            batch_df['Survival_Probability'] = [f"{p*100:.1f}%" for p in probabilities]
            batch_df['Status'] = batch_df['Prediction'].map({1: '✅ Survived', 0: '❌ Died'})
            
            st.subheader("📊 Results")
            st.dataframe(batch_df, use_container_width=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Predictions", len(batch_df))
            with col2:
                st.metric("Predicted Survivors", sum(predictions))
            with col3:
                st.metric("Survival Rate", f"{(sum(predictions)/len(predictions))*100:.1f}%")
            
            csv = batch_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Results",
                data=csv,
                file_name="batch_predictions.csv",
                mime="text/csv",
                use_container_width=True
            )
    else:
        st.info("👆 Upload a CSV file to get started")
        st.markdown("""
        **Required columns:**
        - Pclass (1, 2, or 3)
        - Sex (Male or Female)
        - Age (0-80)
        - Fare (0-600)
        - SibSp (0-8)
        - Parch (0-6)
        - Embarked (S, C, or Q)
        """)
