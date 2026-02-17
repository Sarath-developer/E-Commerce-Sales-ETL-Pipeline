def validate_data(df):

    # Remove null values
    df = df.dropna()

    # Remove negative quantity or price
    df = df[(df['quantity'] > 0) & (df['price'] > 0)]

    print("Data Validated Successfully")
    return df
