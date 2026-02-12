# 🚢 Titanic Survival Predictor - Professional ML Dashboard

A modern, interactive machine learning dashboard for predicting Titanic passenger survival using advanced visualization and dual-model comparison.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

### 🎯 Core Functionality
- **Dual Model Prediction**: Compare Logistic Regression vs Random Forest
- **Real-time Predictions**: Instant survival probability calculations
- **Interactive Visualizations**: Plotly-powered charts and graphs
- **Batch Processing**: Upload CSV files for bulk predictions
- **PDF Reports**: Generate professional prediction reports

### 📊 Analytics Dashboard
- **Demographics Analysis**: Gender, age, and class distributions
- **Economic Insights**: Fare analysis and correlations
- **Feature Importance**: Understand model decision factors
- **Interactive Explorer**: Custom feature comparisons

### 🎨 Professional UI/UX
- **Modern Design**: Gradient backgrounds and glassmorphism effects
- **Responsive Layout**: Wide-screen optimized interface
- **Interactive Charts**: Hover, zoom, and explore data
- **Intuitive Navigation**: Sidebar with clear sections

## 🚀 Quick Start

### Installation

1. **Clone the repository**
```bash
cd titanic-survival-predictor
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app_enhanced.py
```

4. **Open your browser**
Navigate to `http://localhost:8501`

## 📁 Project Structure

```
titanic-survival-predictor/
│
├── app_enhanced.py          # Enhanced main application
├── app.py                   # Original application
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
│
├── data/
│   └── train.csv           # Training dataset
│
├── model/
│   ├── logistic_model.pkl  # Trained Logistic Regression
│   └── rf_model.pkl        # Trained Random Forest
│
└── utils/
    ├── preprocessing.py    # Data preprocessing
    └── train_models.py     # Model training scripts
```

## 🎮 Usage Guide

### 1. Home Page
- View dataset statistics
- Quick survival rate overview
- Class-based survival comparison

### 2. Prediction Page
- Enter passenger details
- Select ML model
- View probability gauge
- Compare both models
- Download PDF report

### 3. Analytics Page
- **Demographics Tab**: Gender and age analysis
- **Economics Tab**: Fare distributions
- **Correlations Tab**: Feature relationships

### 4. Model Insights
- Feature importance visualization
- Model comparison details
- Interactive feature explorer

### 5. Batch Prediction
- Upload CSV with passenger data
- Get bulk predictions
- Download results

## 📊 Model Performance

| Model | Accuracy | Strengths |
|-------|----------|-----------|
| Logistic Regression | ~80% | Fast, interpretable, linear relationships |
| Random Forest | ~83% | Non-linear patterns, feature importance |

## 🎨 Key Improvements

### Visual Enhancements
- ✅ Gradient backgrounds with modern color schemes
- ✅ Interactive Plotly charts (replaced matplotlib)
- ✅ Glassmorphism UI elements
- ✅ Animated gauge charts
- ✅ Professional color palette

### New Features
- ✅ Home dashboard with quick stats
- ✅ Batch prediction capability
- ✅ Model comparison side-by-side
- ✅ Interactive feature explorer
- ✅ Enhanced PDF reports
- ✅ Multiple analytics tabs
- ✅ Correlation heatmap

### UX Improvements
- ✅ Wide layout for better space utilization
- ✅ Intuitive navigation with icons
- ✅ Helpful tooltips and descriptions
- ✅ Responsive design
- ✅ Loading optimizations with caching

## 🛠️ Technologies Used

- **Frontend**: Streamlit
- **ML Models**: Scikit-learn
- **Visualizations**: Plotly, Matplotlib, Seaborn
- **Data Processing**: Pandas, NumPy
- **Reports**: ReportLab

## 📝 CSV Format for Batch Prediction

```csv
Pclass,Sex,Age,Fare,SibSp,Parch,Embarked
3,Male,22,7.25,1,0,S
1,Female,38,71.28,1,0,C
3,Female,26,7.92,0,0,S
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Created with ❤️ for machine learning enthusiasts

## 🙏 Acknowledgments

- Dataset: Kaggle Titanic Competition
- Inspiration: Data science community
- UI Design: Modern web design trends

---

**Note**: Run `app_enhanced.py` for the new professional version or `app.py` for the original version.
