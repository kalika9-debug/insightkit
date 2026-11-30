import pandas as pd

def inspect(df):
    """
    Takes ANY pandas DataFrame and returns smart insights.
    """
    print(f"🔍 Analyzing dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    issues_found = False

    # 1. Check for missing values in ANY column
    missing = df.isna().sum()
    for col, count in missing.items():
        if count > 0:
            percent = (count / len(df)) * 100
            print(f"⚠️ '{col}': {percent:.1f}% missing → consider imputing or dropping.")
            issues_found = True

    # 2. Check for constant columns (columns where every row is exactly the same)
    for col in df.columns:
        if df[col].nunique() == 1:
            print(f"⚠️ '{col}': constant value → drop this column.")
            issues_found = True

    # 3. Check for skewed numbers (where a few huge numbers mess up the average)
    numeric_cols = df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        if abs(df[col].skew()) > 1.0:
            print(f"⚠️ '{col}': highly skewed → consider a log transform (np.log1p).")
            issues_found = True

    if not issues_found:
        print("✅ No major issues found! Data looks clean.")
