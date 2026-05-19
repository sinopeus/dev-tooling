from pathlib import Path

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from churn_demo.features import build_features, load_customers

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "sample_customers.csv"


def train_model(data_path: Path = DATA_PATH) -> float:
    customers = load_customers(data_path)
    features, labels = build_features(customers)

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.33,
        random_state=42,
        stratify=labels,
    )

    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=500, random_state=42),
    )
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)

    print("Churn model demo")
    print(f"Rows: {len(customers)}")
    print(f"Features: {', '.join(features.columns)}")
    print(f"Holdout accuracy: {accuracy:.2f}")
    print()
    print(classification_report(y_test, predictions, zero_division=0))

    return accuracy


def main() -> None:
    train_model()


if __name__ == "__main__":
    main()
