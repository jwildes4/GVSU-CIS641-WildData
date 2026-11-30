import re
import pandas as pd

from mapping import DATABASE_FIELDS, REQUIRED_FIELDS


def is_missing(value):
    return pd.isna(value) or str(value).strip() == ""


def parse_integer(value):
    number = float(value)

    if not number.is_integer():
        raise ValueError("Value must be an integer.")

    return int(number)


# Validate column mapping and report errors
def validate_data(df, column_mapping, existing_ids=None):
    existing_ids = set(existing_ids or [])
    errors = []
    valid_records = []
    seen_ids = set()

    for index, row in df.iterrows():
        # Excel row 1 contains the column headers
        row_number = index + 2
        record = {}
        row_errors = []

        for field in DATABASE_FIELDS:
            column = column_mapping.get(field)
            value = row[column] if column else None

            # Check for missing values
            if is_missing(value):
                if field in REQUIRED_FIELDS:
                    row_errors.append({
                        "row": row_number,
                        "field": field,
                        "message": "Required value is missing."
                    })

                record[field] = None
                continue

            try:
                if field == "customer_id":
                    value = parse_integer(value)

                    if not -2147483648 <= value <= 2147483647:
                        raise ValueError(
                            "Customer ID exceeds the integer range."
                        )

                    if value in seen_ids:
                        raise ValueError("Duplicate customer ID in spreadsheet.")

                    seen_ids.add(value)

                    if value in existing_ids:
                        raise ValueError("Customer ID already exists in database.")

                elif field in ["first_name", "last_name"]:
                    if not isinstance(value, str):
                        raise ValueError("Value must be text.")

                    value = value.strip()

                    if len(value) > 100:
                        raise ValueError(
                            "Maximum length is 100 characters."
                        )

                elif field == "email":
                    value = str(value).strip()

                    if len(value) > 255:
                        raise ValueError(
                            "Maximum length is 255 characters."
                        )

                    if not re.fullmatch(
                        r"[^@\s]+@[^@\s]+\.[^@\s]+", value
                    ):
                        raise ValueError("Invalid email format.")

                elif field == "age":
                    value = parse_integer(value)

                    if not 0 <= value <= 120:
                        raise ValueError(
                            "Age must be between 0 and 120."
                        )

                record[field] = value

            except (ValueError, TypeError, OverflowError) as e:
                row_errors.append({
                    "row": row_number,
                    "field": field,
                    "message": str(e)
                })

        if row_errors:
            errors.extend(row_errors)
        else:
            valid_records.append(record)

    return {
        "total_rows": len(df),
        "valid_rows": len(valid_records),
        "invalid_rows": len(df) - len(valid_records),
        "errors": errors,
        "valid_records": valid_records
    }
