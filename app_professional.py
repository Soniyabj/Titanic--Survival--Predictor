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
    page_title="Titanic ML Dashboard",
    page_icon="🚢",
    layout="wide"
)

# Professional Black Theme
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background-color: #000000;
    }
    
    .main {
        background-color: #000000;
    }
    
    h1 {
        color: #00FF88;
        text-align: center;
        font-size: 3.5rem;
        font-weight: 700;
        text-shadow: 0 0 30px rgba(0, 255, 136, 0.5);
        letter-spacing: 3px;
        margin-bottom: 10px;
    }
    
    h2 {
        color: #00D9FF;
        font-weight: 600;
        text-shadow: 0 0 20px rgba(0, 217, 255, 0.4);
        border-left: 5px solid #FF00FF;
        padding-left: 15px;
        margin-top: 30px;
    }
    
    h3 {
        color: #FFD700;
        font-weight: 500;
        text-shadow: 0 0 15px rgba(255, 215, 0, 0.3);
    }
    
    p, label, .stMarkdown {
        color: #E0E0E0 !important;
        font-size: 1.05rem;
        line-height: 1.7;
    }
    
    label {
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 0.9rem !important;
        color: #00D9FF !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #0a0a0a;
        padding: 10px;
        border-radius: 15px;
        border: 1px solid #1a1a1a;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #1a1a1a;
        border-radius: 10px;
        color: #808080;
        font-weight: 600;
        font-size: 1.1rem;
        padding: 15px 30px;
        border: 1px solid #2a2a2a;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #2a2a2a;
        color: #00FF88;
        border: 1px solid #00FF88;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00FF88 0%, #00D9FF 100%);
        color: #000000 !important;
        border: none;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.5);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #FF00FF 0%, #00D9FF 100%);
        color: #000000;
        border-radius: 12px;
        height: 3.5em;
        width: 100%;
        font-weight: 700;
        font-size: 1.1rem;
        border: none;
        box-shadow: 0 0 25px rgba(255, 0, 255, 0.5);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 0 40px rgba(255, 0, 255, 0.8);
        background: linear-gradient(135deg, #00D9FF 0%, #FF00FF 100%);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #1a1a1a 0%, #0a0a0a 100%);
        padding: 30px;
        border-radius: 15px;
        border: 2px solid #2a2a2a;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        border: 2px solid #00FF88;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
    }
    
    .stSelectbox > div > div {
        background-color: #1a1a1a;
        border: 1px solid #2a2a2a;
        color: #E0E0E0;
    }
    
    input {
        background-color: #1a1a1a !important;
        color: #E0E0E0 !important;
        border: 1px solid #2a2a2a !important;
    }
    
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, #FF00FF, #00D9FF, #00FF88);
        margin: 40px 0;
    }
    
    .highlight-green {
        color: #00FF88;
        font-weight: 700;
        font-size: 1.15rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .highlight-blue {
        color: #00D9FF;
        font-weight: 700;
        font-size: 1.15rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .highlight-pink {
        color: #FF00FF;
        font-weight: 700;
        font-size: 1.15rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .stylish-text {
        font-size: 1.2rem;
        font-weight: 500;
        line-height: 2;
        letter-spacing: 0.5px;
    }
    
    .big-number {
        font-size: 4rem;
        font-weight: 900;
        letter-spacing: -2px;
        line-height: 1;
    }
    
    .label-text {
        font-size: 0.95rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 2px;
        opacity: 0.7;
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
    <div style='text-align: center; padding: 30px 0;'>
        <h1 style='font-size: 4rem; letter-spacing: 5px;'>🚢 TITANIC SURVIVAL PREDICTOR</h1>
        <p style='color: #00D9FF; font-size: 1.5rem; font-weight: 300; letter-spacing: 6px; margin-top: 15px;'>
            <span style='color: #FF00FF; font-weight: 700;'>PROFESSIONAL</span> 
            <span style='color: #808080;'>ML DASHBOARD</span> | 
            <span style='color: #00FF88; font-weight: 700;'>DUAL MODEL</span> 
            <span style='color: #808080;'>PREDICTION</span>
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")

# Tabs Navigation
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠  H O M E", 
    "🧠  P R E D I C T I O N", 
    "📊  A N A L Y T I C S", 
    "🤖  M O D E L  I N S I G H T S",
    "📁  B A T C H  P R E D I C T I O N"
])

# TAB 1 - HOME
with tab1:
    st.markdown("<h2>📊 DASHBOARD OVERVIEW</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class='metric-card'>
        <h3 style='text-align:center; color: #00FF88; font-size: 1.3rem; letter-spacing: 3px; font-weight: 700;'>📊 DATASET</h3>
        <p class='big-number' style='text-align:center; color: #00FF88; margin: 25px 0;'>{len(df)}</p>
        <p class='label-text' style='text-align:center; color: #808080;'>TOTAL PASSENGERS</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='metric-card'>
        <h3 style='text-align:center; color: #00D9FF; font-size: 1.3rem; letter-spacing: 3px; font-weight: 700;'>✅ SURVIVED</h3>
        <p class='big-number' style='text-align:center; color: #00D9FF; margin: 25px 0;'>{df['Survived'].mean() * 100:.1f}%</p>
        <p class='label-text' style='text-align:center; color: #808080;'>SURVIVAL RATE</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='metric-card'>
        <h3 style='text-align:center; color: #FF00FF; font-size: 1.3rem; letter-spacing: 3px; font-weight: 700;'>🤖 MODELS</h3>
        <p class='big-number' style='text-align:center; color: #FF00FF; margin: 25px 0;'>2</p>
        <p class='label-text' style='text-align:center; color: #808080;'>ML ALGORITHMS</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h2 style='font-size: 2rem; letter-spacing: 3px;'>📖 ABOUT PROJECT</h2>", unsafe_allow_html=True)
        st.markdown("""
        <div style='background: #1a1a1a; padding: 30px; border-radius: 15px; border: 2px solid #2a2a2a;'>
            <p class='stylish-text' style='color: #E0E0E0;'>
                <span style='color: #00FF88; font-weight: 700; font-size: 1.3rem; letter-spacing: 2px;'>⚡ LOGISTIC REGRESSION</span><br>
                <span style='color: #B0B0B0; font-size: 1.05rem;'>Fast & Interpretable Model</span><br><br>
                <span style='color: #00D9FF; font-weight: 700; font-size: 1.3rem; letter-spacing: 2px;'>⚡ RANDOM FOREST</span><br>
                <span style='color: #B0B0B0; font-size: 1.05rem;'>Complex Pattern Detection</span><br><br>
                <span style='color: #FF00FF; font-weight: 700;'>✓</span> <span style='font-weight: 600;'>Real-time Predictions</span><br>
                <span style='color: #FF00FF; font-weight: 700;'>✓</span> <span style='font-weight: 600;'>Interactive Visualizations</span><br>
                <span style='color: #FF00FF; font-weight: 700;'>✓</span> <span style='font-weight: 600;'>Batch Processing</span><br>
                <span style='color: #FF00FF; font-weight: 700;'>✓</span> <span style='font-weight: 600;'>PDF Reports</span>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<h2 style='font-size: 2rem; letter-spacing: 3px;'>🎯 QUICK STATS</h2>", unsafe_allow_html=True)
        survival_by_class = df.groupby('Pclass')['Survived'].mean() * 100
        
        fig = go.Figure(data=[
            go.Bar(x=['1st Class', '2nd Class', '3rd Class'], 
                   y=survival_by_class.values,
                   marker_color=['#00FF88', '#00D9FF', '#FF00FF'],
                   text=[f'{v:.1f}%' for v in survival_by_class.values],
                   textposition='auto')
        ])
        fig.update_layout(
            title="Survival Rate by Class",
            yaxis_title="Survival Rate (%)",
            template="plotly_dark",
            height=300,
            paper_bgcolor='#000000',
            plot_bgcolor='#000000',
            font=dict(color='#E0E0E0')
        )
        st.plotly_chart(fig, use_container_width=True)

# TAB 2 - PREDICTION
with tab2:
    st.markdown("<h2 style='font-size: 2.5rem; letter-spacing: 4px;'>🎯 MAKE PREDICTION</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pclass = st.selectbox("🎫 Passenger Class", [1, 2, 3])
        sex = st.selectbox("👤 Gender", ["Male", "Female"])
        age = st.slider("🎂 Age", 0, 80, 25)
    
    with col2:
        fare = st.number_input("💰 Fare ($)", 0.0, 600.0, 32.0)
        sibsp = st.number_input("👨‍👩‍👧 Siblings/Spouse", 0, 8, 0)
        parch = st.number_input("👶 Parents/Children", 0, 6, 0)
    
    with col3:
        embarked = st.selectbox("🚢 Port", ["S", "C", "Q"])
        model_choice = st.selectbox("🤖 Model", ["Random Forest", "Logistic Regression"])
        st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🔮 PREDICT SURVIVAL"):
        input_data = prepare_input(pclass, sex, age, fare, sibsp, parch, embarked)
        model = rf_model if model_choice == "Random Forest" else logistic_model
        
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if prediction == 1:
                st.markdown(f"""
                <div style='background: #1a1a1a; padding: 35px; border-radius: 15px; border: 3px solid #00FF88;'>
                    <h2 style='color: #00FF88; text-align: center; border: none; padding: 0; font-size: 2rem; letter-spacing: 4px; font-weight: 900;'>✅ LIKELY TO SURVIVE</h2>
                    <p class='big-number' style='text-align: center; color: #00FF88; margin: 25px 0;'>{probability*100:.1f}%</p>
                    <p class='label-text' style='text-align: center; color: #808080;'>CONFIDENCE LEVEL</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style='background: #1a1a1a; padding: 35px; border-radius: 15px; border: 3px solid #FF00FF;'>
                    <h2 style='color: #FF00FF; text-align: center; border: none; padding: 0; font-size: 2rem; letter-spacing: 4px; font-weight: 900;'>❌ LESS LIKELY TO SURVIVE</h2>
                    <p class='big-number' style='text-align: center; color: #FF00FF; margin: 25px 0;'>{(1-probability)*100:.1f}%</p>
                    <p class='label-text' style='text-align: center; color: #808080;'>CONFIDENCE LEVEL</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=probability * 100,
                title={'text': "Survival Probability", 'font': {'size': 24, 'color': '#E0E0E0'}},
                gauge={
                    'axis': {'range': [0, 100], 'tickcolor': "#E0E0E0"},
                    'bar': {'color': "#00FF88"},
                    'bgcolor': "#1a1a1a",
                    'steps': [
                        {'range': [0, 40], 'color': "#FF00FF"},
                        {'range': [40, 70], 'color': "#FFD700"},
                        {'range': [70, 100], 'color': "#00FF88"}
                    ],
                    'threshold': {
                        'line': {'color': "#E0E0E0", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            fig.update_layout(
                paper_bgcolor="#000000",
                plot_bgcolor="#000000",
                font={'color': "#E0E0E0"},
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        st.markdown("<h2 style='font-size: 2rem; letter-spacing: 3px;'>🔄 MODEL COMPARISON</h2>", unsafe_allow_html=True)
        
        lr_pred = logistic_model.predict_proba(input_data)[0][1]
        rf_pred = rf_model.predict_proba(input_data)[0][1]
        
        comparison_df = pd.DataFrame({
            'Model': ['Logistic Regression', 'Random Forest'],
            'Probability': [lr_pred * 100, rf_pred * 100]
        })
        
        fig = px.bar(comparison_df, x='Model', y='Probability',
                     color='Probability',
                     color_continuous_scale=['#FF00FF', '#00D9FF', '#00FF88'],
                     text='Probability')
        fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig.update_layout(
            template="plotly_dark",
            height=300,
            showlegend=False,
            paper_bgcolor='#000000',
            plot_bgcolor='#000000'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        details = {
            "Class": pclass,
            "Gender": sex,
            "Age": age,
            "Fare": f"${fare:.2f}",
            "Siblings/Spouse": sibsp,
            "Parents/Children": parch,
            "Embarked": embarked
        }
        
        pdf_file = generate_pdf_report(details, probability * 100, prediction, model_choice)
        st.download_button(
            label="📄 DOWNLOAD PDF REPORT",
            data=pdf_file,
            file_name="prediction_report.pdf",
            mime="application/pdf"
        )

# TAB 3 - ANALYTICS
with tab3:
    st.markdown("<h2 style='font-size: 2.5rem; letter-spacing: 4px;'>📊 DATA ANALYTICS</h2>", unsafe_allow_html=True)
    
    subtab1, subtab2, subtab3 = st.tabs(["👥 DEMOGRAPHICS", "💰 ECONOMICS", "🔍 CORRELATIONS"])
    
    with subtab1:
        col1, col2 = st.columns(2)
        
        with col1:
            gender_survival = df.groupby('Sex')['Survived'].agg(['sum', 'count'])
            gender_survival['rate'] = (gender_survival['sum'] / gender_survival['count']) * 100
            
            fig = go.Figure(data=[
                go.Bar(name='Survived', x=gender_survival.index, y=gender_survival['sum'], marker_color='#00FF88'),
                go.Bar(name='Died', x=gender_survival.index, y=gender_survival['count']-gender_survival['sum'], marker_color='#FF00FF')
            ])
            fig.update_layout(
                title="Survival by Gender",
                barmode='stack',
                template="plotly_dark",
                height=350,
                paper_bgcolor='#000000',
                plot_bgcolor='#000000'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=df[df['Survived']==1]['Age'].dropna(), 
                                       name='Survived', marker_color='#00FF88', opacity=0.7))
            fig.add_trace(go.Histogram(x=df[df['Survived']==0]['Age'].dropna(), 
                                       name='Died', marker_color='#FF00FF', opacity=0.7))
            fig.update_layout(
                title="Age Distribution",
                barmode='overlay',
                template="plotly_dark",
                height=350,
                paper_bgcolor='#000000',
                plot_bgcolor='#000000'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with subtab2:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.box(df, x='Survived', y='Fare', color='Survived',
                         labels={'Survived': 'Status', 'Fare': 'Fare ($)'},
                         title="Fare by Survival",
                         color_discrete_map={0: '#FF00FF', 1: '#00FF88'})
            fig.update_layout(
                template="plotly_dark",
                height=350,
                paper_bgcolor='#000000',
                plot_bgcolor='#000000'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.violin(df, x='Pclass', y='Fare', color='Pclass',
                            title="Fare by Class",
                            color_discrete_sequence=['#00FF88', '#00D9FF', '#FF00FF'])
            fig.update_layout(
                template="plotly_dark",
                height=350,
                showlegend=False,
                paper_bgcolor='#000000',
                plot_bgcolor='#000000'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with subtab3:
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
            title="Correlation Matrix",
            template="plotly_dark",
            height=500,
            paper_bgcolor='#000000',
            plot_bgcolor='#000000'
        )
        st.plotly_chart(fig, use_container_width=True)

# TAB 4 - MODEL INSIGHTS
with tab4:
    st.markdown("<h2 style='font-size: 2.5rem; letter-spacing: 4px;'>🤖 MODEL INSIGHTS</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h3 style='font-size: 1.5rem; letter-spacing: 2px;'>📋 MODEL COMPARISON</h3>", unsafe_allow_html=True)
        st.markdown("""
        <div style='background: #1a1a1a; padding: 30px; border-radius: 15px; border: 2px solid #2a2a2a;'>
            <p class='stylish-text' style='color: #E0E0E0;'>
                <span style='color: #00FF88; font-weight: 700; font-size: 1.3rem; letter-spacing: 2px;'>LOGISTIC REGRESSION</span><br>
                <span style='color: #B0B0B0;'>✓ Fast & Interpretable</span><br>
                <span style='color: #B0B0B0;'>✓ Linear Relationships</span><br><br>
                <span style='color: #00D9FF; font-weight: 700; font-size: 1.3rem; letter-spacing: 2px;'>RANDOM FOREST</span><br>
                <span style='color: #B0B0B0;'>✓ Non-linear Patterns</span><br>
                <span style='color: #B0B0B0;'>✓ Feature Importance</span><br>
                <span style='color: #B0B0B0;'>✓ Better Accuracy</span>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<h3 style='font-size: 1.5rem; letter-spacing: 2px;'>🎯 FEATURE IMPORTANCE</h3>", unsafe_allow_html=True)
        feature_names = ["Pclass", "Sex", "Age", "Fare", "Title", "FamilySize", "IsAlone", "AgeGroup", "Embarked"]
        importances = rf_model.feature_importances_
        
        importance_df = pd.DataFrame({
            'Feature': feature_names,
            'Importance': importances
        }).sort_values('Importance', ascending=True)
        
        fig = px.bar(importance_df, x='Importance', y='Feature', orientation='h',
                     color='Importance',
                     color_continuous_scale=['#FF00FF', '#00D9FF', '#00FF88'])
        fig.update_layout(
            template="plotly_dark",
            height=400,
            paper_bgcolor='#000000',
            plot_bgcolor='#000000'
        )
        st.plotly_chart(fig, use_container_width=True)

# TAB 5 - BATCH PREDICTION
with tab5:
    st.markdown("<h2 style='font-size: 2.5rem; letter-spacing: 4px;'>📁 BATCH PREDICTION</h2>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Upload CSV", type="csv")
    
    if uploaded_file:
        batch_df = pd.read_csv(uploaded_file)
        st.success(f"✅ Loaded {len(batch_df)} records")
        
        st.markdown("<h3 style='font-size: 1.5rem; letter-spacing: 2px;'>📋 PREVIEW</h3>", unsafe_allow_html=True)
        st.dataframe(batch_df.head(), use_container_width=True)
        
        model_choice = st.selectbox("Select Model", ["Random Forest", "Logistic Regression"])
        
        if st.button("🚀 RUN PREDICTIONS"):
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
            batch_df['Probability'] = [f"{p*100:.1f}%" for p in probabilities]
            batch_df['Status'] = batch_df['Prediction'].map({1: '✅ Survived', 0: '❌ Died'})
            
            st.markdown("<h3 style='font-size: 1.5rem; letter-spacing: 2px;'>📊 RESULTS</h3>", unsafe_allow_html=True)
            st.dataframe(batch_df, use_container_width=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total", len(batch_df))
            with col2:
                st.metric("Survivors", sum(predictions))
            with col3:
                st.metric("Rate", f"{(sum(predictions)/len(predictions))*100:.1f}%")
            
            csv = batch_df.to_csv(index=False)
            st.download_button(
                label="📥 DOWNLOAD RESULTS",
                data=csv,
                file_name="batch_results.csv",
                mime="text/csv"
            )
    else:
        st.info("👆 Upload CSV file to start")
