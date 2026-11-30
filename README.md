# insightkit

> Smart EDA in 3 lines. Flags data issues and tells you how to fix them.

## The Problem
Exploratory Data Analysis (EDA) takes forever. You write the same pandas code every time to check for missing values, skew, duplicates, and constant columns. Then you still have to decide what to fix.

## The Solution
`insightkit` does the boring part in one call, and tells you *where to look*.

## Quick Start
```python
import pandas as pd
import core # (Note: Package name will be updated to insightkit in v0.2)

# Load your data
df = pd.read_csv("your_data.csv")

# Run EDA
core.inspect(df)
What It Checks

    Missing values → suggests imputation or dropping

    Skewed distributions → suggests a log transform

    Constant columns → suggests dropping them

    Duplicate rows → suggests deduplication

Why This Exists

I built this because I was tired of writing the same 50 lines of pandas code every time I opened a new dataset.
text


