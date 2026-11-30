import pandas as pd
import pytest

from spreadsheet import read_spreadsheet


def test_read_valid_spreadsheet(tmp_path):
    file = tmp_path / "sample.xlsx"

    df = pd.DataFrame({
        "ID": [101, 102],
        "First Name": ["Alice", "Bob"]
    })

    df.to_excel(file, index=False)

    result = read_spreadsheet(file)

    assert len(result) == 2
    assert list(result.columns) == ["ID", "First Name"]


def test_read_empty_spreadsheet(tmp_path):
    file = tmp_path / "empty.xlsx"

    pd.DataFrame().to_excel(file, index=False)

    with pytest.raises(ValueError):
        read_spreadsheet(file)
