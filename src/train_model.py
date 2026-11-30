
import pandas as pd
import joblib

from sklearn.model_selection import GroupShuffleSplit
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.utils.class_weight import compute_sample_weight

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_food_waste.csv")

# 2. Take a stratified sample to reduce training time
df = df.groupby("waste_risk", group_keys=False).sample(
    frac=0.2,
    random_state=42
)

print("Training dataset shape:", df.shape)

# 3. Separate target and household groups
target = "waste_risk"

groups = df["household_key"]
y = df[target]

# 4. Remove target, identifiers, and suspicious leakage features
X = df.drop(columns=[
    "waste_risk",
    "household_key",
    "PRODUCT_ID",
    "quantity_level",
    "QUANTITY",
    "household_consumption_ratio"
])

# 5. Identify numerical and categorical columns
numerical_features = X.select_dtypes(
    include=["int64", "float64"]
).columns

categorical_features = X.select_dtypes(
    include=["object"]
).columns

# 6. Preprocessing
numerical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numerical_transformer, numerical_features),
    ("cat", categorical_transformer, categorical_features)
])

# 7. Build model pipeline
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    ))
])

# 8. Split data by household to prevent household overlap
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=groups)
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

print(
    "Household overlap:",
    len(set(groups.iloc[train_idx]) & set(groups.iloc[test_idx]))
)

# 9. Handle class imbalance
sample_weights = compute_sample_weight(
    class_weight="balanced",
    y=y_train
)

# 10. Train model
print("\nTraining model...")

model.fit(
    X_train,
    y_train,
    classifier__sample_weight=sample_weights
)

# 11. Evaluate model
predictions = model.predict(X_test)

print("\nModel Accuracy:")
print(accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# 12. Display important features
feature_names = model.named_steps[
    "preprocessor"
].get_feature_names_out()

importances = model.named_steps[
    "classifier"
].feature_importances_

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importances
})

print("\nTOP 15 IMPORTANT FEATURES:")
print(
    importance_df.sort_values(
        by="Importance",
        ascending=False
    ).head(15).to_string(index=False)
)

# 13. Save trained model
joblib.dump(model, "models/freshtrack_model.pkl")

print("\nModel saved successfully!")
