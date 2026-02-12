import pandas as pd


def preprocess_data(df):
    """
    Perform advanced preprocessing and feature engineering.
    Returns cleaned dataframe ready for model training.
    """

    # -------------------------
    # Feature 1: Title Extraction
    # -------------------------
    df["Title"] = df["Name"].str.extract(" ([A-Za-z]+)\.", expand=False)

    # Simplify titles
    df["Title"] = df["Title"].replace(
        ["Lady", "Countess", "Capt", "Col", "Don", "Dr",
         "Major", "Rev", "Sir", "Jonkheer", "Dona"],
        "Rare"
    )

    df["Title"] = df["Title"].replace(["Mlle", "Ms"], "Miss")
    df["Title"] = df["Title"].replace("Mme", "Mrs")

    # Convert Title to numeric
    df["Title"] = df["Title"].map({
        "Mr": 0,
        "Miss": 1,
        "Mrs": 2,
        "Master": 3,
        "Rare": 4
    })

    # -------------------------
    # Handle Missing Values
    # -------------------------
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Fare"] = df["Fare"].fillna(df["Fare"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

    # Encode Sex
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

    # Encode Embarked
    df["Embarked"] = df["Embarked"].map({"S": 0, "C": 1, "Q": 2})

    # -------------------------
    # Feature 2: Family Size
    # -------------------------
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

    # Feature 3: IsAlone
    df["IsAlone"] = 0
    df.loc[df["FamilySize"] == 1, "IsAlone"] = 1

    # Feature 4: Age Group
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[0, 12, 18, 40, 60, 80],
        labels=[0, 1, 2, 3, 4]
    )

    df["AgeGroup"] = df["AgeGroup"].astype(int)

    # -------------------------
    # Final Features for Model
    # -------------------------
    features = [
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

    X = df[features]
    y = df["Survived"]

    return X, y
