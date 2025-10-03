import pandas as pd

# Load the diagnosis data
print("Loading diagnosis data...")
df = pd.read_csv("diagnoses_icd.csv")

print(f"Data shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print("\nFirst few rows:")
print(df.head())

# Define ICD code prefixes for hypertension and heart failure
# Hypertension ICD-9 prefixes
htn_icd9_prefixes = ["401", "402", "403", "404", "405"]
# Hypertension ICD-10 prefixes  
htn_icd10_prefixes = ["I10", "I11", "I12", "I13", "I15", "I16", "I1A"]

# Heart failure ICD-9 prefixes
hf_icd9_prefixes = ["428"]
# Heart failure ICD-10 prefixes
hf_icd10_prefixes = ["I50"]

print("\nAdding hypertension labels...")
# Add hypertension column
df["is_hypertension"] = (
    ((df["icd_version"] == 9) & df["icd_code"].str.startswith(tuple(htn_icd9_prefixes)))
    | ((df["icd_version"] == 10) & df["icd_code"].str.startswith(tuple(htn_icd10_prefixes)))
).astype(int)

print("Adding heart failure labels...")
# Add heart failure column
df["is_heart_failure"] = (
    ((df["icd_version"] == 9) & df["icd_code"].str.startswith(tuple(hf_icd9_prefixes)))
    | ((df["icd_version"] == 10) & df["icd_code"].str.startswith(tuple(hf_icd10_prefixes)))
).astype(int)

# Display statistics
print(f"\nHypertension cases: {df['is_hypertension'].sum()}")
print(f"Heart failure cases: {df['is_heart_failure'].sum()}")
print(f"Both conditions: {(df['is_hypertension'] & df['is_heart_failure']).sum()}")

# Save the processed data
print("\nSaving processed data...")
df.to_csv("diagnoses_with_labels.csv", index=False)

print("Processing complete!")
print("\nSample of processed data:")
print(df[(df['is_hypertension'] == 1) | (df['is_heart_failure'] == 1)].head(10))
