import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

from utils.preprocessing import preprocess_data


def train_models():

    # Load dataset
    df = pd.read_csv("data/train.csv")

    # Preprocess
    X, y = preprocess_data(df)

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # -----------------------------
    # Model 1: Logistic Regression
    # -----------------------------
    logistic_model = LogisticRegression(max_iter=1000)
    logistic_model.fit(X_train, y_train)

    y_pred_log = logistic_model.predict(X_test)

    log_acc = accuracy_score(y_test, y_pred_log)
    log_f1 = f1_score(y_test, y_pred_log)

    print("Logistic Regression Performance")
    print("Accuracy:", log_acc)
    print("F1 Score:", log_f1)
    print("-" * 40)

    # -----------------------------
    # Model 2: Random Forest
    # -----------------------------
    rf_model = RandomForestClassifier(
        n_estimators=200,
        random_state=42
    )

    rf_model.fit(X_train, y_train)

    y_pred_rf = rf_model.predict(X_test)

    rf_acc = accuracy_score(y_test, y_pred_rf)
    rf_f1 = f1_score(y_test, y_pred_rf)

    print("Random Forest Performance")
    print("Accuracy:", rf_acc)
    print("F1 Score:", rf_f1)
    print("-" * 40)

    # Save models
    joblib.dump(logistic_model, "model/logistic_model.pkl")
    joblib.dump(rf_model, "model/rf_model.pkl")

    print("Models saved successfully!")


if __name__ == "__main__":
    train_models()
