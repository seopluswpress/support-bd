import pandas as pd

def generate_dataset_summary(df: pd.DataFrame) -> str:
    return f"""Total Rows: {len(df)}
Total Columns: {len(df.columns)}
Columns: {list(df.columns)}
Data Types: {df.dtypes.astype(str).to_dict()}
Null Counts: {df.isnull().sum().to_dict()}
Sample Records: {df.head(10).to_dict(orient='records')}
"""
