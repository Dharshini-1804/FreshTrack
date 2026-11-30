
import pandas as pd

# Load dataset
DATA_PATH = (
    "data/final_food_waste_dataset_v2/"
    "final_food_waste_dataset_v2.csv"
)

df = pd.read_csv(DATA_PATH)

print("Original shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
df["purchase_interval"] = df["purchase_interval"].fillna(
    df["purchase_interval"].median()
)

# Remove columns that could cause data leakage
leakage_columns = [
    "waste_score",
    "category_risk_score",
    "shopping_recommendation"
]

df = df.drop(columns=leakage_columns)

# Save cleaned dataset
df.to_csv("data/cleaned_food_waste.csv", index=False)

print("Cleaned shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicates:", df.duplicated().sum())
print("\nRisk distribution:")
print(df["waste_risk"].value_counts())

print("\nCleaned dataset saved successfully!")
print("\nAverage values by waste risk:")

print(
    df.groupby("waste_risk")[
        [
            "SALES_VALUE",
            "estimated_shelf_life",
            "average_spending_per_item",
            "purchase_frequency",
            "average_purchase_interval"
        ]
    ].mean()
)

print("\nRisk distribution:")
print(df["waste_risk"].value_counts())
print("\nRisk vs estimated shelf life:")
print(pd.crosstab(df["waste_risk"], df["estimated_shelf_life"].round()))

print("\nRisk vs final category:")
print(pd.crosstab(df["waste_risk"], df["final_category"]))
print("\nRisk percentage within each category:")

risk_percentage = pd.crosstab(
    df["final_category"],
    df["waste_risk"],
    normalize="index"
) * 100

print(risk_percentage.round(2))