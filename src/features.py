
def create_features(df):
    df['high_amount_flag'] = (df['amount'] > 200000).astype(int)
    df['night_transaction'] = ((df['hour'] >= 0) & (df['hour'] <= 5)).astype(int)
    return df
