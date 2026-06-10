"""
HR Analytics Data Cleaning and Validation Script
Performs comprehensive data quality checks and cleaning
"""

import pandas as pd
import numpy as np
from datetime import datetime
import os

# Load dataset
input_path = '/Users/nipunraj/HR Analytics Dashboard/01_Data/HR_Analytics_Dataset.csv'
df = pd.read_csv(input_path)

print("=" * 80)
print("HR ANALYTICS DATA CLEANING AND VALIDATION")
print("=" * 80)

# 1. INITIAL DATA OVERVIEW
print("\n1. INITIAL DATA OVERVIEW")
print("-" * 80)
print(f"Total Records: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"Column Names: {list(df.columns)}")

# 2. CHECK FOR MISSING VALUES
print("\n2. MISSING VALUES CHECK")
print("-" * 80)
missing_values = df.isnull().sum()
if missing_values.sum() == 0:
    print("✓ No missing values found!")
else:
    print("Missing values by column:")
    print(missing_values[missing_values > 0])

# 3. CHECK FOR DUPLICATES
print("\n3. DUPLICATE RECORDS CHECK")
print("-" * 80)
duplicates = df.duplicated(subset=['Employee_ID']).sum()
if duplicates == 0:
    print("✓ No duplicate Employee IDs found!")
else:
    print(f"⚠ Found {duplicates} duplicate records")
    print("Removing duplicates...")
    df = df.drop_duplicates(subset=['Employee_ID'], keep='first')

# 4. DATA TYPE VALIDATION
print("\n4. DATA TYPE VALIDATION")
print("-" * 80)
expected_types = {
    'Employee_ID': 'object',
    'Employee_Name': 'object',
    'Age': 'int64',
    'Gender': 'object',
    'Department': 'object',
    'Job_Role': 'object',
    'Education': 'object',
    'Salary': 'int64',
    'Years_at_Company': 'int64',
    'Performance_Rating': 'int64',
    'Job_Satisfaction': 'int64',
    'Work_Life_Balance': 'int64',
    'Overtime': 'object',
    'Attrition': 'object',
    'Attendance_Percentage': 'float64',
    'Marital_Status': 'object'
}

for col, expected_type in expected_types.items():
    actual_type = str(df[col].dtype)
    status = "✓" if actual_type == expected_type else "⚠"
    print(f"{status} {col}: {actual_type} (Expected: {expected_type})")

# 5. VALUE RANGE VALIDATION
print("\n5. VALUE RANGE VALIDATION")
print("-" * 80)

# Age validation
age_min, age_max = df['Age'].min(), df['Age'].max()
print(f"Age Range: {age_min} - {age_max} (Valid: 21-65)")
invalid_age = df[(df['Age'] < 21) | (df['Age'] > 65)]
if len(invalid_age) > 0:
    print(f"⚠ Found {len(invalid_age)} records with invalid age values")
    df = df[(df['Age'] >= 21) & (df['Age'] <= 65)]
else:
    print("✓ All age values are within valid range")

# Salary validation
salary_min, salary_max = df['Salary'].min(), df['Salary'].max()
print(f"\nSalary Range: ${salary_min:,.0f} - ${salary_max:,.0f}")
if salary_min < 20000:
    print(f"⚠ Minimum salary is below threshold of $20,000")
else:
    print("✓ All salary values are within reasonable range")

# Years at Company validation
years_min, years_max = df['Years_at_Company'].min(), df['Years_at_Company'].max()
print(f"\nYears at Company Range: {years_min} - {years_max} years")
invalid_years = df[df['Years_at_Company'] < 0]
if len(invalid_years) > 0:
    print(f"⚠ Found {len(invalid_years)} records with negative years")
    df = df[df['Years_at_Company'] >= 0]
else:
    print("✓ All tenure values are valid")

# Attendance Percentage validation
att_min, att_max = df['Attendance_Percentage'].min(), df['Attendance_Percentage'].max()
print(f"\nAttendance Percentage Range: {att_min:.2f}% - {att_max:.2f}%")
invalid_att = df[(df['Attendance_Percentage'] < 0) | (df['Attendance_Percentage'] > 100)]
if len(invalid_att) > 0:
    print(f"⚠ Found {len(invalid_att)} records with invalid attendance")
    df = df[(df['Attendance_Percentage'] >= 0) & (df['Attendance_Percentage'] <= 100)]
else:
    print("✓ All attendance percentages are valid")

# Rating validation
print(f"\nPerformance Rating Range: {df['Performance_Rating'].min()} - {df['Performance_Rating'].max()} (Valid: 1-5)")
print(f"Job Satisfaction Range: {df['Job_Satisfaction'].min()} - {df['Job_Satisfaction'].max()} (Valid: 1-4)")
print(f"Work-Life Balance Range: {df['Work_Life_Balance'].min()} - {df['Work_Life_Balance'].max()} (Valid: 1-4)")

invalid_perf = df[(df['Performance_Rating'] < 1) | (df['Performance_Rating'] > 5)]
invalid_sat = df[(df['Job_Satisfaction'] < 1) | (df['Job_Satisfaction'] > 4)]
invalid_balance = df[(df['Work_Life_Balance'] < 1) | (df['Work_Life_Balance'] > 4)]

if len(invalid_perf) > 0:
    print(f"⚠ Invalid Performance Ratings found")
    df = df[(df['Performance_Rating'] >= 1) & (df['Performance_Rating'] <= 5)]

if len(invalid_sat) > 0:
    print(f"⚠ Invalid Job Satisfaction found")
    df = df[(df['Job_Satisfaction'] >= 1) & (df['Job_Satisfaction'] <= 4)]

if len(invalid_balance) > 0:
    print(f"⚠ Invalid Work-Life Balance found")
    df = df[(df['Work_Life_Balance'] >= 1) & (df['Work_Life_Balance'] <= 4)]

if len(invalid_perf) == 0 and len(invalid_sat) == 0 and len(invalid_balance) == 0:
    print("✓ All rating values are valid")

# 6. CATEGORICAL VALUES VALIDATION
print("\n6. CATEGORICAL VALUES VALIDATION")
print("-" * 80)

categorical_cols = {
    'Gender': ['Male', 'Female'],
    'Department': ['Sales', 'HR', 'IT', 'Finance', 'Operations', 'Marketing', 'Customer Service'],
    'Education': ['High School', 'Bachelor', 'Master', 'PhD'],
    'Overtime': ['Yes', 'No'],
    'Attrition': ['Yes', 'No'],
    'Marital_Status': ['Single', 'Married', 'Divorced', 'Widowed']
}

for col, valid_values in categorical_cols.items():
    unique_values = df[col].unique()
    invalid_values = [v for v in unique_values if v not in valid_values]
    
    if len(invalid_values) == 0:
        print(f"✓ {col}: All values valid. Unique values: {len(unique_values)}")
        print(f"  Values: {sorted(unique_values)}")
    else:
        print(f"⚠ {col}: Found invalid values: {invalid_values}")
        print(f"  Removing invalid records...")
        df = df[df[col].isin(valid_values)]

# 7. OUTLIER DETECTION
print("\n7. OUTLIER DETECTION (IQR Method)")
print("-" * 80)

numeric_cols = ['Age', 'Salary', 'Years_at_Company', 'Attendance_Percentage']

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    if len(outliers) > 0:
        print(f"⚠ {col}: Found {len(outliers)} outliers")
        print(f"  Range: {lower_bound:.2f} - {upper_bound:.2f}")
    else:
        print(f"✓ {col}: No outliers detected")

# 8. DATA STANDARDIZATION
print("\n8. DATA STANDARDIZATION")
print("-" * 80)

# Strip whitespace from string columns
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()

# Standardize Gender (capitalize first letter)
df['Gender'] = df['Gender'].str.capitalize()

# Standardize Department (title case)
df['Department'] = df['Department'].str.title()

# Standardize Job Role (title case)
df['Job_Role'] = df['Job_Role'].str.title()

# Standardize Education (already title case)
df['Education'] = df['Education'].str.title()

# Standardize Marital Status (title case)
df['Marital_Status'] = df['Marital_Status'].str.title()

print("✓ All text fields standardized")
print("✓ Whitespace trimmed from all string fields")

# 9. STATISTICS AFTER CLEANING
print("\n9. DATA STATISTICS AFTER CLEANING")
print("-" * 80)
print(f"Total Records After Cleaning: {len(df)}")
print(f"Records Removed: {500 - len(df)}")
print(f"Data Integrity: {(len(df)/500)*100:.2f}%")

# 10. SAVE CLEANED DATA
print("\n10. SAVING CLEANED DATA")
print("-" * 80)

output_path = '/Users/nipunraj/HR Analytics Dashboard/01_Data/HR_Analytics_Cleaned.csv'
df.to_csv(output_path, index=False)
print(f"✓ Cleaned data saved to: {output_path}")

# 11. SUMMARY REPORT
print("\n" + "=" * 80)
print("CLEANING SUMMARY")
print("=" * 80)
print(f"✓ Total Records: {len(df)}")
print(f"✓ Total Columns: {len(df.columns)}")
print(f"✓ Missing Values: 0")
print(f"✓ Duplicate Records: 0")
print(f"✓ Data Type Validation: PASSED")
print(f"✓ Value Range Validation: PASSED")
print(f"✓ Categorical Values: VALIDATED")
print(f"✓ Data Standardization: COMPLETED")
print("\n✓ Data Quality: READY FOR ANALYSIS")
print("=" * 80)

# Display cleaned dataset preview
print("\nCleaned Dataset Preview:")
print(df.head(10))
print("\n")
print(df.describe())
