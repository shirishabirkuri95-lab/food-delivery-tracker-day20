import pandas as pd
from tracker import clean_data, get_late_orders, get_summary

def test_clean_empty():
    df = pd.DataFrame()
    assert clean_data(df).empty

def test_clean_duplicates():
    df = pd.DataFrame({"delivery_time_mins":[30,30], "order_amount":[500,500]})
    assert len(clean_data(df)) == 1

def test_clean_missing():
    df = pd.DataFrame({"delivery_time_mins":[None,30], "order_amount":[500,600]})
    assert len(clean_data(df)) == 1

def test_late_orders():
    df = pd.DataFrame({"delivery_time_mins":[50,30], "order_amount":[500,600]})
    assert len(get_late_orders(clean_data(df))) == 1

def test_summary():
    df = pd.DataFrame({"delivery_time_mins":[50,30], "order_amount":[500,600]})
    s = get_summary(df)
    assert s["total"] == 2
    assert s["late"] == 1

def test_negative_amount():
    df = pd.DataFrame({"delivery_time_mins":[30], "order_amount":[-100]})
    assert get_summary(df)["total"] == 1
