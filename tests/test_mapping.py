from mapping import validate_mapping


EXCEL_COLUMNS = [
    "ID",
    "First Name",
    "Last Name",
    "Email Address",
    "Customer Age"
]

VALID_MAPPING = {
    "customer_id": "ID",
    "first_name": "First Name",
    "last_name": "Last Name",
    "email": "Email Address",
    "age": "Customer Age"
}


def test_valid_mapping():
    errors = validate_mapping(VALID_MAPPING, EXCEL_COLUMNS)

    assert errors == []


def test_missing_required_mapping():
    mapping = VALID_MAPPING.copy()
    mapping["first_name"] = ""

    errors = validate_mapping(mapping, EXCEL_COLUMNS)

    assert len(errors) > 0


def test_duplicate_column_mapping():
    mapping = VALID_MAPPING.copy()
    mapping["last_name"] = "First Name"

    errors = validate_mapping(mapping, EXCEL_COLUMNS)

    assert len(errors) > 0


def test_invalid_column_mapping():
    mapping = VALID_MAPPING.copy()
    mapping["email"] = "Nonexistent Column"

    errors = validate_mapping(mapping, EXCEL_COLUMNS)

    assert len(errors) > 0


def test_optional_field_mapping():
    mapping = VALID_MAPPING.copy()
    mapping["age"] = ""

    errors = validate_mapping(mapping, EXCEL_COLUMNS)

    assert errors == []
