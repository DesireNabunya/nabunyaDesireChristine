import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def main():
    cols = [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
        "class",
    ]

    # Read the raw iris.data (no header) and add column names
    df = pd.read_csv("iris.data", header=None, names=cols)

    # Save a clean CSV with header
    df.to_csv("iris.csv", index=False)
    print("Wrote iris.csv with shape:", df.shape)
    print(df.head())

    # Prepare data for scikit-learn
    X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]].values
    le = LabelEncoder()
    y = le.fit_transform(df["class"].values)

    # Quick train/test example
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42, test_size=0.25)
    clf = LogisticRegression(max_iter=200)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print("Label classes:", list(le.classes_))
    print(f"Quick logistic regression accuracy: {acc:.3f}")


if __name__ == "__main__":
    main()
