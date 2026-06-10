"""
HR Analytics Exploratory Data Analysis (EDA)
Comprehensive analysis of HR dataset with statistics and insights
"""

import pandas as pd
import numpy as np
from collections import Counter

# Load cleaned dataset
df = pd.read_csv('/Users/nipunraj/HR Analytics Dashboard/01_Data/HR_Analytics_Cleaned.csv')

print("=" * 90)
print("HR ANALYTICS - EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 90)

# ============================================================================
# 1. DATASET OVERVIEW
# ============================================================================
print("\n1. DATASET OVERVIEW")
print("-" * 90)
print(f"Total Employees: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"Analysis Date: {pd.Timestamp.now().strftime('%Y-%m-%d')}")
print(f"\nColumn Names and Types:")
for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
    print(f"  {i:2d}. {col:30s} - {str(dtype):15s}")

# ============================================================================
# 2. DEMOGRAPHIC ANALYSIS
# ============================================================================
print("\n2. DEMOGRAPHIC ANALYSIS")
print("-" * 90)

# Gender Distribution
print("\n📊 GENDER DISTRIBUTION:")
gender_dist = df['Gender'].value_counts()
for gender, count in gender_dist.items():
    pct = (count / len(df)) * 100
    print(f"  {gender:15s}: {count:3d} employees ({pct:5.2f}%)")

# Age Distribution
print("\n📊 AGE DISTRIBUTION:")
print(f"  Mean Age: {df['Age'].mean():.2f} years")
print(f"  Median Age: {df['Age'].median():.0f} years")
print(f"  Std Deviation: {df['Age'].std():.2f} years")
print(f"  Min Age: {df['Age'].min()} years")
print(f"  Max Age: {df['Age'].max()} years")

age_groups = {
    '21-30': len(df[(df['Age'] >= 21) & (df['Age'] < 30)]),
    '30-40': len(df[(df['Age'] >= 30) & (df['Age'] < 40)]),
    '40-50': len(df[(df['Age'] >= 40) & (df['Age'] < 50)]),
    '50+': len(df[df['Age'] >= 50])
}
print("\n  Age Groups:")
for group, count in age_groups.items():
    pct = (count / len(df)) * 100
    print(f"    {group:10s}: {count:3d} ({pct:5.2f}%)")

# Marital Status
print("\n📊 MARITAL STATUS DISTRIBUTION:")
marital_dist = df['Marital_Status'].value_counts()
for status, count in marital_dist.items():
    pct = (count / len(df)) * 100
    print(f"  {status:15s}: {count:3d} employees ({pct:5.2f}%)")

# ============================================================================
# 3. DEPARTMENT & ROLE ANALYSIS
# ============================================================================
print("\n3. DEPARTMENT & ROLE ANALYSIS")
print("-" * 90)

# Department Distribution
print("\n📊 EMPLOYEES BY DEPARTMENT:")
dept_dist = df['Department'].value_counts().sort_values(ascending=False)
for dept, count in dept_dist.items():
    pct = (count / len(df)) * 100
    print(f"  {dept:20s}: {count:3d} employees ({pct:5.2f}%)")

# Education Distribution
print("\n📊 EDUCATION LEVEL DISTRIBUTION:")
edu_dist = df['Education'].value_counts().sort_values(ascending=False)
for edu, count in edu_dist.items():
    pct = (count / len(df)) * 100
    print(f"  {edu:20s}: {count:3d} employees ({pct:5.2f}%)")

# ============================================================================
# 4. SALARY ANALYSIS
# ============================================================================
print("\n4. SALARY ANALYSIS")
print("-" * 90)

print(f"\nSalary Statistics:")
print(f"  Mean Salary: ${df['Salary'].mean():,.2f}")
print(f"  Median Salary: ${df['Salary'].median():,.2f}")
print(f"  Std Deviation: ${df['Salary'].std():,.2f}")
print(f"  Min Salary: ${df['Salary'].min():,.0f}")
print(f"  Max Salary: ${df['Salary'].max():,.0f}")
print(f"  Total Payroll: ${df['Salary'].sum():,.0f}")

# Salary by Education
print(f"\nAverage Salary by Education Level:")
sal_by_edu = df.groupby('Education')['Salary'].agg(['mean', 'count']).sort_values('mean', ascending=False)
for edu, row in sal_by_edu.iterrows():
    print(f"  {edu:20s}: ${row['mean']:8,.0f} (n={int(row['count'])})")

# Salary by Department
print(f"\nAverage Salary by Department:")
sal_by_dept = df.groupby('Department')['Salary'].agg(['mean', 'count']).sort_values('mean', ascending=False)
for dept, row in sal_by_dept.iterrows():
    print(f"  {dept:20s}: ${row['mean']:8,.0f} (n={int(row['count'])})")

# Salary by Gender (Check for pay equity)
print(f"\nAverage Salary by Gender (Pay Equity Check):")
sal_by_gender = df.groupby('Gender')['Salary'].agg(['mean', 'median', 'count'])
for gender, row in sal_by_gender.iterrows():
    print(f"  {gender:15s}: Mean ${row['mean']:,.0f} | Median ${row['median']:,.0f} (n={int(row['count'])})")

# ============================================================================
# 5. TENURE & EXPERIENCE ANALYSIS
# ============================================================================
print("\n5. TENURE & EXPERIENCE ANALYSIS")
print("-" * 90)

print(f"\nYears at Company Statistics:")
print(f"  Mean Tenure: {df['Years_at_Company'].mean():.2f} years")
print(f"  Median Tenure: {df['Years_at_Company'].median():.0f} years")
print(f"  Std Deviation: {df['Years_at_Company'].std():.2f} years")
print(f"  Min Tenure: {df['Years_at_Company'].min()} year(s)")
print(f"  Max Tenure: {df['Years_at_Company'].max()} years")

tenure_groups = {
    '0-2 years': len(df[(df['Years_at_Company'] >= 0) & (df['Years_at_Company'] < 3)]),
    '3-5 years': len(df[(df['Years_at_Company'] >= 3) & (df['Years_at_Company'] < 6)]),
    '6-10 years': len(df[(df['Years_at_Company'] >= 6) & (df['Years_at_Company'] < 11)]),
    '10+ years': len(df[df['Years_at_Company'] >= 10])
}
print("\nTenure Groups:")
for group, count in tenure_groups.items():
    pct = (count / len(df)) * 100
    print(f"  {group:15s}: {count:3d} ({pct:5.2f}%)")

# ============================================================================
# 6. PERFORMANCE & SATISFACTION ANALYSIS
# ============================================================================
print("\n6. PERFORMANCE & SATISFACTION ANALYSIS")
print("-" * 90)

# Performance Rating
print(f"\nPerformance Rating Distribution:")
perf_dist = df['Performance_Rating'].value_counts().sort_index()
for rating, count in perf_dist.items():
    pct = (count / len(df)) * 100
    print(f"  Rating {rating}: {count:3d} employees ({pct:5.2f}%)")
print(f"  Average Rating: {df['Performance_Rating'].mean():.2f} / 5.0")

# Job Satisfaction
print(f"\nJob Satisfaction Distribution (1=Unsatisfied, 4=Very Satisfied):")
sat_dist = df['Job_Satisfaction'].value_counts().sort_index()
for level, count in sat_dist.items():
    pct = (count / len(df)) * 100
    satisfaction_text = {1: 'Unsatisfied', 2: 'Neutral', 3: 'Satisfied', 4: 'Very Satisfied'}
    print(f"  Level {level} ({satisfaction_text[level]:12s}): {count:3d} ({pct:5.2f}%)")
print(f"  Average Satisfaction: {df['Job_Satisfaction'].mean():.2f} / 4.0")

# Work-Life Balance
print(f"\nWork-Life Balance Distribution (1=Poor, 4=Excellent):")
balance_dist = df['Work_Life_Balance'].value_counts().sort_index()
for level, count in balance_dist.items():
    pct = (count / len(df)) * 100
    balance_text = {1: 'Poor', 2: 'Fair', 3: 'Good', 4: 'Excellent'}
    print(f"  Level {level} ({balance_text[level]:10s}): {count:3d} ({pct:5.2f}%)")
print(f"  Average Work-Life Balance: {df['Work_Life_Balance'].mean():.2f} / 4.0")

# ============================================================================
# 7. ATTRITION ANALYSIS
# ============================================================================
print("\n7. ATTRITION ANALYSIS")
print("-" * 90)

attrition_count = df[df['Attrition'] == 'Yes'].shape[0]
attrition_rate = (attrition_count / len(df)) * 100
retained_count = df[df['Attrition'] == 'No'].shape[0]
retention_rate = (retained_count / len(df)) * 100

print(f"\nOverall Attrition:")
print(f"  Attrition Count: {attrition_count} employees")
print(f"  Attrition Rate: {attrition_rate:.2f}%")
print(f"  Retained Count: {retained_count} employees")
print(f"  Retention Rate: {retention_rate:.2f}%")

# Attrition by Department
print(f"\nAttrition by Department:")
for dept in sorted(df['Department'].unique()):
    dept_data = df[df['Department'] == dept]
    dept_attrition = dept_data[dept_data['Attrition'] == 'Yes'].shape[0]
    dept_attrition_rate = (dept_attrition / len(dept_data)) * 100
    print(f"  {dept:20s}: {dept_attrition_rate:5.2f}% (n={len(dept_data)})")

# Attrition by Gender
print(f"\nAttrition by Gender:")
for gender in sorted(df['Gender'].unique()):
    gender_data = df[df['Gender'] == gender]
    gender_attrition = gender_data[gender_data['Attrition'] == 'Yes'].shape[0]
    gender_attrition_rate = (gender_attrition / len(gender_data)) * 100
    print(f"  {gender:15s}: {gender_attrition_rate:5.2f}% (n={len(gender_data)})")

# Attrition by Tenure
print(f"\nAttrition by Tenure:")
for group, condition in [('0-2 years', (df['Years_at_Company'] >= 0) & (df['Years_at_Company'] < 3)),
                          ('3-5 years', (df['Years_at_Company'] >= 3) & (df['Years_at_Company'] < 6)),
                          ('6-10 years', (df['Years_at_Company'] >= 6) & (df['Years_at_Company'] < 11)),
                          ('10+ years', df['Years_at_Company'] >= 10)]:
    tenure_data = df[condition]
    tenure_attrition = tenure_data[tenure_data['Attrition'] == 'Yes'].shape[0]
    tenure_attrition_rate = (tenure_attrition / len(tenure_data)) * 100
    print(f"  {group:15s}: {tenure_attrition_rate:5.2f}% (n={len(tenure_data)})")

# Attrition by Performance Rating
print(f"\nAttrition by Performance Rating:")
for rating in sorted(df['Performance_Rating'].unique()):
    rating_data = df[df['Performance_Rating'] == rating]
    rating_attrition = rating_data[rating_data['Attrition'] == 'Yes'].shape[0]
    rating_attrition_rate = (rating_attrition / len(rating_data)) * 100
    print(f"  Rating {rating}: {rating_attrition_rate:5.2f}% (n={len(rating_data)})")

# Attrition by Job Satisfaction
print(f"\nAttrition by Job Satisfaction:")
for level in sorted(df['Job_Satisfaction'].unique()):
    level_data = df[df['Job_Satisfaction'] == level]
    level_attrition = level_data[level_data['Attrition'] == 'Yes'].shape[0]
    level_attrition_rate = (level_attrition / len(level_data)) * 100
    satisfaction_text = {1: 'Unsatisfied', 2: 'Neutral', 3: 'Satisfied', 4: 'Very Satisfied'}
    print(f"  Level {level} ({satisfaction_text[level]:12s}): {level_attrition_rate:5.2f}% (n={len(level_data)})")

# ============================================================================
# 8. OVERTIME ANALYSIS
# ============================================================================
print("\n8. OVERTIME ANALYSIS")
print("-" * 90)

overtime_count = len(df[df['Overtime'] == 'Yes'])
overtime_rate = (overtime_count / len(df)) * 100
print(f"\nEmployees Working Overtime: {overtime_count} ({overtime_rate:.2f}%)")
print(f"Employees Not Working Overtime: {len(df) - overtime_count} ({100 - overtime_rate:.2f}%)")

# Overtime vs Attrition
print(f"\nOvertime vs Attrition:")
for overtime_status in ['Yes', 'No']:
    ot_data = df[df['Overtime'] == overtime_status]
    ot_attrition = ot_data[ot_data['Attrition'] == 'Yes'].shape[0]
    ot_attrition_rate = (ot_attrition / len(ot_data)) * 100
    print(f"  {overtime_status:5s} Overtime: {ot_attrition_rate:5.2f}% attrition (n={len(ot_data)})")

# ============================================================================
# 9. ATTENDANCE ANALYSIS
# ============================================================================
print("\n9. ATTENDANCE ANALYSIS")
print("-" * 90)

print(f"\nAttendance Statistics:")
print(f"  Average Attendance: {df['Attendance_Percentage'].mean():.2f}%")
print(f"  Median Attendance: {df['Attendance_Percentage'].median():.2f}%")
print(f"  Std Deviation: {df['Attendance_Percentage'].std():.2f}%")
print(f"  Min Attendance: {df['Attendance_Percentage'].min():.2f}%")
print(f"  Max Attendance: {df['Attendance_Percentage'].max():.2f}%")

# Attendance categories
high_att = len(df[df['Attendance_Percentage'] >= 95])
good_att = len(df[(df['Attendance_Percentage'] >= 90) & (df['Attendance_Percentage'] < 95)])
avg_att = len(df[(df['Attendance_Percentage'] >= 80) & (df['Attendance_Percentage'] < 90)])
low_att = len(df[df['Attendance_Percentage'] < 80])

print(f"\nAttendance Categories:")
print(f"  Excellent (95-100%): {high_att} ({(high_att/len(df))*100:.2f}%)")
print(f"  Good (90-95%): {good_att} ({(good_att/len(df))*100:.2f}%)")
print(f"  Average (80-90%): {avg_att} ({(avg_att/len(df))*100:.2f}%)")
print(f"  Below Average (<80%): {low_att} ({(low_att/len(df))*100:.2f}%)")

# Attendance vs Attrition
print(f"\nAttendance vs Attrition:")
high_att_data = df[df['Attendance_Percentage'] >= 90]
low_att_data = df[df['Attendance_Percentage'] < 90]
high_att_attrition = high_att_data[high_att_data['Attrition'] == 'Yes'].shape[0]
low_att_attrition = low_att_data[low_att_data['Attrition'] == 'Yes'].shape[0]
print(f"  High Attendance (≥90%): {(high_att_attrition/len(high_att_data))*100:.2f}% attrition")
print(f"  Low Attendance (<90%): {(low_att_attrition/len(low_att_data))*100:.2f}% attrition")

# ============================================================================
# 10. CORRELATION ANALYSIS
# ============================================================================
print("\n10. CORRELATION ANALYSIS WITH ATTRITION")
print("-" * 90)

# Create numeric version for correlation
df_numeric = df.copy()
df_numeric['Attrition_Numeric'] = (df_numeric['Attrition'] == 'Yes').astype(int)

# Correlation with numeric columns
numeric_cols = ['Age', 'Salary', 'Years_at_Company', 'Performance_Rating', 
                'Job_Satisfaction', 'Work_Life_Balance', 'Attendance_Percentage']

correlations = {}
for col in numeric_cols:
    corr = df_numeric[col].corr(df_numeric['Attrition_Numeric'])
    correlations[col] = corr

print("\nNumerical Correlations with Attrition:")
sorted_corr = sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)
for col, corr in sorted_corr:
    print(f"  {col:30s}: {corr:7.4f}")

# ============================================================================
# 11. KEY INSIGHTS
# ============================================================================
print("\n11. KEY INSIGHTS & OBSERVATIONS")
print("-" * 90)

insights = []

# Attrition insights
if attrition_rate > 15:
    insights.append(f"⚠️  High Attrition Rate: {attrition_rate:.2f}% is above typical industry average (10-15%)")
else:
    insights.append(f"✓ Attrition Rate: {attrition_rate:.2f}% is within acceptable range")

# Satisfaction vs Attrition
low_sat = df[df['Job_Satisfaction'] <= 2]
low_sat_attrition = (low_sat[low_sat['Attrition'] == 'Yes'].shape[0] / len(low_sat)) * 100
if low_sat_attrition > 40:
    insights.append(f"⚠️  Low Job Satisfaction strongly linked to attrition: {low_sat_attrition:.2f}% attrition rate")

# Overtime insights
ot_yes = df[df['Overtime'] == 'Yes']
ot_yes_attrition = (ot_yes[ot_yes['Attrition'] == 'Yes'].shape[0] / len(ot_yes)) * 100
ot_no = df[df['Overtime'] == 'No']
ot_no_attrition = (ot_no[ot_no['Attrition'] == 'Yes'].shape[0] / len(ot_no)) * 100
if ot_yes_attrition > ot_no_attrition * 1.5:
    insights.append(f"⚠️  Overtime strongly correlates with attrition: {ot_yes_attrition:.2f}% vs {ot_no_attrition:.2f}%")

# Salary equity
sal_by_gen = df.groupby('Gender')['Salary'].mean()
max_sal = sal_by_gen.max()
min_sal = sal_by_gen.min()
salary_gap = ((max_sal - min_sal) / min_sal) * 100
if salary_gap > 5:
    insights.append(f"⚠️  Pay Gap Identified: {salary_gap:.2f}% difference between genders")
else:
    insights.append(f"✓ Pay Equity: Minimal gender-based salary differences")

# Department performance
high_att_dept = df.groupby('Department')['Attrition'].apply(lambda x: (x == 'Yes').sum() / len(x) * 100).max()
low_att_dept = df.groupby('Department')['Attrition'].apply(lambda x: (x == 'Yes').sum() / len(x) * 100).min()
dept_variance = high_att_dept - low_att_dept
if dept_variance > 10:
    insights.append(f"⚠️  Significant attrition variance by department: {dept_variance:.2f}% difference")

# Tenure insights
new_emp = df[df['Years_at_Company'] < 1]
if len(new_emp) > 0:
    new_emp_attrition = (new_emp[new_emp['Attrition'] == 'Yes'].shape[0] / len(new_emp)) * 100
    if new_emp_attrition > 20:
        insights.append(f"⚠️  High early tenure attrition: {new_emp_attrition:.2f}% for employees < 1 year")

for i, insight in enumerate(insights, 1):
    print(f"{i}. {insight}")

# ============================================================================
# 12. SUMMARY STATISTICS
# ============================================================================
print("\n" + "=" * 90)
print("SUMMARY STATISTICS")
print("=" * 90)

summary_data = {
    'Total Employees': len(df),
    'Departments': df['Department'].nunique(),
    'Attrition Rate': f"{attrition_rate:.2f}%",
    'Retention Rate': f"{retention_rate:.2f}%",
    'Average Age': f"{df['Age'].mean():.1f}",
    'Average Salary': f"${df['Salary'].mean():,.0f}",
    'Average Tenure': f"{df['Years_at_Company'].mean():.1f} years",
    'Avg Performance': f"{df['Performance_Rating'].mean():.2f}/5",
    'Avg Satisfaction': f"{df['Job_Satisfaction'].mean():.2f}/4",
    'Overtime %': f"{overtime_rate:.2f}%"
}

for metric, value in summary_data.items():
    print(f"  {metric:25s}: {value}")

print("\n" + "=" * 90)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 90)
