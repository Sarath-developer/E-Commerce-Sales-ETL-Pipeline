def transform_data(df):

    # Create new column
    df['total_amount'] = df['quantity'] * df['price']

    print("Data Transformed Successfully")
    return df
