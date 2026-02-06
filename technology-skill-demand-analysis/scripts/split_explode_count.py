

# Cleaning multi-value text columns
# Some survey fields contained multiple values in a single cell (e.g. `"Python; SQL; JavaScript"`).
# To normalize and analyze these fields, I used the following approach:


clean_counts = (
    df["Messy_column"]
    .dropna()
    .str.split(";")
    .explode()
    .str.strip()
    .value_counts()
)
