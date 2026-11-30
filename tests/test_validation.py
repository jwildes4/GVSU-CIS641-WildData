import pandas as pd
import pytest

from validation import validate_data


COLUMN_MAPPING = {
    "customer_id": "ID",
    "first_name": "First Name",
    "last_name": "Last Name",
    "email": "Email Address",
    "age": "Customer Age"
}


@pytest.fixture
def valid_data():
    return pd.DataFrame({
        "ID": [101, 102],
        "First Name": ["Alice", "Bob"],
        "Last Name": ["Smith", "Johnson"],
        "Email Address": [
            "alice@example.com",
            "bob@example.com"
        ],
        "Customer Age": [25, 32]
    })


def test_valid_data(valid_data):
    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["valid_rows"] == 2
    assert results["invalid_rows"] == 0
    assert results["errors"] == []


def test_missing_required_value(valid_data):
    valid_data.loc[0, "First Name"] = None

    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["invalid_rows"] == 1


def test_invalid_email(valid_data):
    valid_data.loc[0, "Email Address"] = "invalid-email"

    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["invalid_rows"] == 1


def test_invalid_age(valid_data):
    valid_data.loc[0, "Customer Age"] = 150

    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["invalid_rows"] == 1


def test_duplicate_spreadsheet_id(valid_data):
    valid_data.loc[1, "ID"] = 101

    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["invalid_rows"] == 1


def test_duplicate_database_id(valid_data):
    results = validate_data(
        valid_data, COLUMN_MAPPING, existing_ids={101}
    )

    assert results["invalid_rows"] == 1


def test_optional_age(valid_data):
    valid_data.loc[0, "Customer Age"] = None

    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["invalid_rows"] == 0


def test_noninteger_customer_id(valid_data):
    valid_data["ID"] = [101.5, 102]

    results = validate_data(valid_data, COLUMN_MAPPING)

    assert results["invalid_rows"] == 1
