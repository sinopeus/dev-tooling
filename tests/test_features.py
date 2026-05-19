import pandas as pd

from churn_demo.features import FEATURE_COLUMNS, build_features


def test_build_features_adds_expected_columns_and_labels() -> None:
    customers = pd.DataFrame(
        [
            {
                "tenure_months": 2,
                "monthly_charges": 75.0,
                "total_charges": 150.0,
                "contract_type": "month-to-month",
                "support_tickets": 3,
                "payment_delay_days": 12,
                "churned": 1,
            },
            {
                "tenure_months": 24,
                "monthly_charges": 55.0,
                "total_charges": 1320.0,
                "contract_type": "two-year",
                "support_tickets": 0,
                "payment_delay_days": 0,
                "churned": 0,
            },
        ]
    )

    features, labels = build_features(customers)

    assert list(features.columns) == FEATURE_COLUMNS
    assert labels.tolist() == [1, 0]
    assert features.loc[0, "is_month_to_month"] == 1
    assert features.loc[1, "is_two_year_contract"] == 1
    assert features.loc[0, "charges_per_tenure_month"] == 75.0


def test_build_features_handles_zero_tenure() -> None:
    customers = pd.DataFrame(
        [
            {
                "tenure_months": 0,
                "monthly_charges": 80.0,
                "total_charges": 0.0,
                "contract_type": "one-year",
                "support_tickets": 1,
                "payment_delay_days": 4,
                "churned": 0,
            }
        ]
    )

    features, labels = build_features(customers)

    assert features.loc[0, "is_one_year_contract"] == 1
    assert features.loc[0, "charges_per_tenure_month"] == 0.0
    assert labels.tolist() == [0]
