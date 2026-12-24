import pandas as pd
import pytest
from app import clean_data, analyze_sales

def test_clean_data_removes_empty_rows():
    df = pd.DataFrame({
        'date': ['2023-01-10', None],
        'product': ['Пломбир', 'Эскимо'],
        'quantity': [45, 30],
        'price': [60, 50]
    })
    cleaned = clean_data(df)
    assert len(cleaned) == 1
    assert cleaned['product'].iloc[0] == 'Пломбир'

def test_clean_data_adds_month_column():
    df = pd.DataFrame({
        'date': ['2023-01-10', '2023-07-15'],
        'product': ['Пломбир', 'Эскимо'],
        'quantity': [45, 30],
        'price': [60, 50]
    })
    cleaned = clean_data(df)
    assert 'month' in cleaned.columns
    assert list(cleaned['month']) == [1, 7]

def test_analyze_sales_revenue():
    df = pd.DataFrame({
        'date': pd.to_datetime(['2023-01-10', '2023-01-20', '2023-07-01']),
        'product': ['Пломбир', 'Эскимо', 'Пломбир'],
        'quantity': [10, 20, 100],
        'price': [60, 50, 60]
    })
    df['month'] = df['date'].dt.month
    result = analyze_sales(df)
    jan = result.loc[result['month'] == 1, 'revenue'].iloc[0]
    jul = result.loc[result['month'] == 7, 'revenue'].iloc[0]
    assert jan == 1600
    assert jul == 6000

def test_clean_data_missing_columns():
    df = pd.DataFrame({
        'date': ['2023-01-10'],
        'product': ['Пломбир'],
        'quantity': [45]
    })
    with pytest.raises(SystemExit):
        clean_data(df)

def test_clean_data_bad_date_format():
    df = pd.DataFrame({
        'date': ['not-a-date'],
        'product': ['Пломбир'],
        'quantity': [45],
        'price': [60]
    })
    with pytest.raises(SystemExit):
        clean_data(df)