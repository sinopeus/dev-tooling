import sys
from typing import Tuple
import os
from pathlib import Path

import pandas as pd


FEATURE_COLUMNS = [
"tenure_months", "monthly_charges", "total_charges",
"support_tickets", "payment_delay_days",
"is_month_to_month", "is_one_year_contract",
"is_two_year_contract", "charges_per_tenure_month" ]


def load_customers(path: str | Path) -> pd.DataFrame:
    return pd.read_csv(path)


def build_features( customers: pd.DataFrame ) -> Tuple[pd.DataFrame, pd.Series]:
    raw = customers.copy( )

    raw["is_month_to_month"]=( raw["contract_type"] == "month-to-month" ).astype( int )
    raw["is_one_year_contract"] = ( raw["contract_type"]=="one-year" ).astype(int)
    raw["is_two_year_contract"] = (raw["contract_type"] == "two-year").astype( int )
    raw["charges_per_tenure_month"] = raw["total_charges"] / raw["tenure_months"].clip( lower=1 )

    features = raw[ FEATURE_COLUMNS ]
    labels = raw [ "churned" ].astype( int )
    return features, labels
