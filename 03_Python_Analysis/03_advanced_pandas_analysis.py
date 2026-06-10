"""
HR Analytics Advanced Analysis using Pandas
Comprehensive statistical and predictive analysis
"""

import pandas as pd
import numpy as np
from scipy import stats

# Load cleaned dataset
df = pd.read_csv('/Users/nipunraj/HR Analytics Dashboard/01_Data/HR_Analytics_Cleaned.csv')

print("=" * 100)
print("HR ANALYTICS - ADVANCED PANDAS ANALYSIS")
print("=" * 100)

# ============================================================================
# 1. ATTRITION PREDICTION ANALYSIS
# ============================================================================
print("\n1. ATTRITION RISK FACTORS ANALYSIS")
print("-" * 100)

# Create numeric version for analysis
df_analysis = df.copy()
df_analysis['Attrition_Binary'] = (df_analysis['Attrition'] == 'Yes').astype(int)

# Identify high-risk employees (multiple risk factors)
risk_factors = 0
df_analysis['Risk_Score'] = 0

# Low job satisfaction
df_analysis.loc[df_analysis['Job_Satisfaction'] <= 2, 'Risk_Score'] += 2

# High overtime
df_analysis.loc[df_analysis['Overtime'] == 'Yes', 'Risk_Score'] += 1

# Low work-life balance
df_analysis.loc[df_analysis['Work_Life_Balance'] <= 2, 'Risk_Score'] += 1

# Low performance rating
df_analysis.loc[df_analysis['Performance_Rating'] <= 2, 'Risk_Score'] += 1

# Low salary (bottom 25%)
salary_q25 = df_analysis['Salary'].quantile(0.25)
df_analysis.loc[df_analysis['Salary'] < salary_q25, 'Risk_Score'] += 1

# Low attendance
df_analysis.loc[df_analysis['Attendance_Percentage'] < 80, 'Risk_Score'] += 1

print("\nEmployee Risk Scores (0-7 scale):")
risk_dist = df_analysis['Risk_Score'].value_counts().sort_index()
for score, count in risk_dist.items():
    pct = (count / len(df_analysis)) * 100
    risk_level = 'Low' if score <= 1 else 'Medium' if score <= 3 else 'High'
    attrition_rate = (df_analysis[df_analysis['Risk_Score'] == score]['Attrition_Binary'].sum() / count) * 100
    print(f"  Score {score} ({risk_level:6s}): {count:3d} employees ({pct:5.2f}%) | Attrition: {attrition_rate:.2f}%")

# High-risk employees
high_risk = df_analysis[df_analysis['Risk_Score'] >= 4]
print(f"\n⚠️  HIGH-RISK EMPLOYEES (Score ≥ 4): {len(high_risk)} employees ({(len(high_risk)/len(df_analysis))*100:.2f}%)")
high_risk_attrition = high_risk['Attrition_Binary'].sum()
print(f"   Already Attrited: {high_risk_attrition}")
print(f"   Still at Company but At Risk: {len(high_risk) - high_risk_attrition}")

# ============================================================================
# 2. SEGMENT ANALYSIS
# ============================================================================
print("\n2. EMPLOYEE SEGMENTATION ANALYSIS")
print("-" * 100)

# Create segments based on characteristics
def create_employee_segment(row):
    if row['Attrition'] == 'Yes':
        return 'Attrited'
    elif row['Performance_Rating'] >= 4 and row['Job_Satisfaction'] >= 3:
        return 'Star Performer'
    elif row['Performance_Rating'] >= 4 and row['Salary'] > df['Salary'].quantile(0.75):
        return 'Senior High Performer'
    elif row['Years_at_Company'] >= 10:
        return 'Long-term Employee'
    elif row['Years_at_Company'] < 3:
        return 'New Employee'
    elif row['Job_Satisfaction'] <= 2:
        return 'At-Risk Employee'
    else:
        return 'Steady Performer'

df_analysis['Segment'] = df_analysis.apply(create_employee_segment, axis=1)

print("\nEmployee Segments:")
segment_analysis = df_analysis.groupby('Segment').agg({
    'Employee_ID': 'count',
    'Salary': ['mean', 'median'],
    'Years_at_Company': 'mean',
    'Performance_Rating': 'mean',
    'Job_Satisfaction': 'mean',
    'Attrition_Binary': lambda x: (x.sum() / len(x)) * 100
}).round(2)

segment_analysis.columns = ['Count', 'Avg_Salary', 'Median_Salary', 'Avg_Tenure', 'Avg_Performance', 'Avg_Satisfaction', 'Attrition_Rate_%']

for segment in segment_analysis.index:
    data = segment_analysis.loc[segment]
    print(f"\n  {segment}:")
    print(f"    Count: {int(data['Count'])} employees")
    print(f"    Avg Salary: ${data['Avg_Salary']:,.0f}")
    print(f"    Avg Tenure: {data['Avg_Tenure']:.1f} years")
    print(f"    Avg Performance: {data['Avg_Performance']:.2f}/5")
    print(f"    Avg Satisfaction: {data['Avg_Satisfaction']:.2f}/4")
    print(f"    Attrition Rate: {data['Attrition_Rate_%']:.2f}%")

# ============================================================================
# 3. DEPARTMENT PERFORMANCE SCORECARD
# ============================================================================
print("\n3. DEPARTMENT PERFORMANCE SCORECARD")
print("-" * 100)

dept_scorecard = df_analysis.groupby('Department').agg({
    'Employee_ID': 'count',
    'Salary': 'mean',
    'Years_at_Company': 'mean',
    'Performance_Rating': 'mean',
    'Job_Satisfaction': 'mean',
    'Work_Life_Balance': 'mean',
    'Attendance_Percentage': 'mean',
    'Attrition_Binary': lambda x: (x.sum() / len(x)) * 100,
    'Overtime': lambda x: (x == 'Yes').sum() / len(x) * 100
}).round(2)

dept_scorecard.columns = ['Count', 'Avg_Salary', 'Avg_Tenure', 'Avg_Performance', 
                          'Avg_Satisfaction', 'Avg_WorkLifeBalance', 'Avg_Attendance', 
                          'Attrition_%', 'Overtime_%']

print("\nDepartment Metrics Ranked by Attrition:")
dept_scorecard_sorted = dept_scorecard.sort_values('Attrition_%', ascending=False)

for dept in dept_scorecard_sorted.index:
    data = dept_scorecard_sorted.loc[dept]
    print(f"\n  {dept} (n={int(data['Count'])}):")
    print(f"    Attrition: {data['Attrition_%']:.2f}% | Satisfaction: {data['Avg_Satisfaction']:.2f}/4 | Attendance: {data['Avg_Attendance']:.2f}%")
    print(f"    Salary: ${data['Avg_Salary']:,.0f} | Performance: {data['Avg_Performance']:.2f}/5 | Overtime: {data['Overtime_%']:.2f}%")

# ============================================================================
# 4. STATISTICAL CORRELATION ANALYSIS
# ============================================================================
print("\n4. STATISTICAL CORRELATION WITH ATTRITION")
print("-" * 100)

numeric_features = ['Age', 'Salary', 'Years_at_Company', 'Performance_Rating', 
                    'Job_Satisfaction', 'Work_Life_Balance', 'Attendance_Percentage']

print("\nPearson Correlation Coefficients with Attrition:")
correlations_with_attrition = {}
for feature in numeric_features:
    correlation = df_analysis[feature].corr(df_analysis['Attrition_Binary'])
    correlations_with_attrition[feature] = correlation

sorted_corr = sorted(correlations_with_attrition.items(), key=lambda x: abs(x[1]), reverse=True)
for feature, corr in sorted_corr:
    direction = "↓ Negative" if corr < 0 else "↑ Positive"
    strength = "Strong" if abs(corr) > 0.3 else "Moderate" if abs(corr) > 0.15 else "Weak"
    print(f"  {feature:30s}: {corr:7.4f} ({strength} {direction})")

# ============================================================================
# 5. INCOME INEQUALITY ANALYSIS
# ============================================================================
print("\n5. SALARY EQUITY & INEQUALITY ANALYSIS")
print("-" * 100)

# Gini coefficient calculation (measure of inequality)
def gini_coefficient(values):
    sorted_values = np.sort(values)
    n = len(sorted_values)
    cumsum = np.cumsum(sorted_values)
    return (2 * np.sum(np.arange(1, n + 1) * sorted_values)) / (n * np.sum(sorted_values)) - (n + 1) / n

gini = gini_coefficient(df_analysis['Salary'].values)
print(f"\nSalary Gini Coefficient: {gini:.4f}")
print(f"  (0 = Perfect equality, 1 = Perfect inequality)")
print(f"  Interpretation: {'High inequality' if gini > 0.35 else 'Moderate inequality' if gini > 0.25 else 'Low inequality'}")

# Salary distribution percentiles
percentiles = [10, 25, 50, 75, 90]
print(f"\nSalary Distribution by Percentile:")
for p in percentiles:
    val = df_analysis['Salary'].quantile(p / 100)
    print(f"  {p}th Percentile: ${val:,.0f}")

# Gender pay gap
print(f"\nGender Pay Gap Analysis:")
male_salary = df_analysis[df_analysis['Gender'] == 'Male']['Salary'].mean()
female_salary = df_analysis[df_analysis['Gender'] == 'Female']['Salary'].mean()
gap_pct = ((male_salary - female_salary) / female_salary) * 100
print(f"  Male Average Salary: ${male_salary:,.0f}")
print(f"  Female Average Salary: ${female_salary:,.0f}")
print(f"  Gap: {gap_pct:+.2f}% ({'Male advantage' if gap_pct > 0 else 'Female advantage'})")

# ============================================================================
# 6. PERFORMANCE vs COMPENSATION ANALYSIS
# ============================================================================
print("\n6. PERFORMANCE vs COMPENSATION ANALYSIS")
print("-" * 100)

perf_salary = df_analysis.groupby('Performance_Rating').agg({
    'Salary': ['mean', 'median', 'std'],
    'Employee_ID': 'count',
    'Attrition_Binary': lambda x: (x.sum() / len(x)) * 100
}).round(2)

print("\nSalary Distribution by Performance Rating:")
for rating in sorted(df_analysis['Performance_Rating'].unique()):
    data = df_analysis[df_analysis['Performance_Rating'] == rating]
    mean_sal = data['Salary'].mean()
    median_sal = data['Salary'].median()
    performance_text = {1: 'Poor', 2: 'Below Average', 3: 'Average', 4: 'Good', 5: 'Excellent'}
    print(f"  Rating {rating} ({performance_text[rating]}): Mean ${mean_sal:,.0f} | Median ${median_sal:,.0f} | n={len(data)}")

# Performance reward analysis
print(f"\nPerformance Rating vs Average Salary Increase:")
low_perf = df_analysis[df_analysis['Performance_Rating'].isin([1, 2])]['Salary'].mean()
high_perf = df_analysis[df_analysis['Performance_Rating'].isin([4, 5])]['Salary'].mean()
reward_gap = ((high_perf - low_perf) / low_perf) * 100
print(f"  Low Performers (1-2) Average: ${low_perf:,.0f}")
print(f"  High Performers (4-5) Average: ${high_perf:,.0f}")
print(f"  Reward Differential: {reward_gap:.2f}%")

# ============================================================================
# 7. EDUCATION ROI ANALYSIS
# ============================================================================
print("\n7. EDUCATION LEVEL ROI ANALYSIS")
print("-" * 100)

edu_analysis = df_analysis.groupby('Education').agg({
    'Salary': ['mean', 'median', 'std'],
    'Performance_Rating': 'mean',
    'Employee_ID': 'count',
    'Attrition_Binary': lambda x: (x.sum() / len(x)) * 100
}).round(2)

edu_levels = ['High School', 'Bachelor', 'Master', 'PhD']
print("\nEducation Level Impact on Compensation and Performance:")
for edu in edu_levels:
    if edu in df_analysis['Education'].values:
        data = df_analysis[df_analysis['Education'] == edu]
        mean_sal = data['Salary'].mean()
        perf = data['Performance_Rating'].mean()
        count = len(data)
        attrition = (data['Attrition_Binary'].sum() / count) * 100
        print(f"  {edu:15s}: Avg Salary ${mean_sal:>8,.0f} | Performance {perf:.2f}/5 | Attrition {attrition:5.2f}% (n={count})")

# ============================================================================
# 8. CAREER PROGRESSION ANALYSIS
# ============================================================================
print("\n8. CAREER PROGRESSION & TENURE ANALYSIS")
print("-" * 100)

tenure_bins = [0, 3, 6, 11, 31]
tenure_labels = ['0-2 years', '3-5 years', '6-10 years', '10+ years']
df_analysis['Tenure_Group'] = pd.cut(df_analysis['Years_at_Company'], bins=tenure_bins, labels=tenure_labels, right=False)

tenure_progression = df_analysis.groupby('Tenure_Group').agg({
    'Employee_ID': 'count',
    'Salary': 'mean',
    'Performance_Rating': 'mean',
    'Job_Satisfaction': 'mean',
    'Attrition_Binary': lambda x: (x.sum() / len(x)) * 100
}).round(2)

print("\nCareer Progression by Tenure:")
for tenure_group in tenure_labels:
    if tenure_group in tenure_progression.index:
        data = tenure_progression.loc[tenure_group]
        print(f"  {tenure_group}:")
        print(f"    Count: {int(data['Employee_ID'])} | Avg Salary: ${data['Salary']:,.0f} | Performance: {data['Performance_Rating']:.2f} | Attrition: {data['Attrition_Binary']:.2f}%")

# ============================================================================
# 9. SATISFACTION DRIVERS ANALYSIS
# ============================================================================
print("\n9. SATISFACTION DRIVERS ANALYSIS")
print("-" * 100)

# Analyze what correlates with high satisfaction
high_sat = df_analysis[df_analysis['Job_Satisfaction'] >= 3]
low_sat = df_analysis[df_analysis['Job_Satisfaction'] <= 2]

print(f"\nHigh Satisfaction (3-4) Employees (n={len(high_sat)}):")
print(f"  Avg Salary: ${high_sat['Salary'].mean():,.0f}")
print(f"  Avg Performance: {high_sat['Performance_Rating'].mean():.2f}/5")
print(f"  Avg Work-Life Balance: {high_sat['Work_Life_Balance'].mean():.2f}/4")
print(f"  Avg Attendance: {high_sat['Attendance_Percentage'].mean():.2f}%")
print(f"  Attrition Rate: {(high_sat['Attrition_Binary'].sum() / len(high_sat)) * 100:.2f}%")
print(f"  Overtime Rate: {(high_sat['Overtime'].eq('Yes').sum() / len(high_sat)) * 100:.2f}%")

print(f"\nLow Satisfaction (1-2) Employees (n={len(low_sat)}):")
print(f"  Avg Salary: ${low_sat['Salary'].mean():,.0f}")
print(f"  Avg Performance: {low_sat['Performance_Rating'].mean():.2f}/5")
print(f"  Avg Work-Life Balance: {low_sat['Work_Life_Balance'].mean():.2f}/4")
print(f"  Avg Attendance: {low_sat['Attendance_Percentage'].mean():.2f}%")
print(f"  Attrition Rate: {(low_sat['Attrition_Binary'].sum() / len(low_sat)) * 100:.2f}%")
print(f"  Overtime Rate: {(low_sat['Overtime'].eq('Yes').sum() / len(low_sat)) * 100:.2f}%")

# ============================================================================
# 10. PREDICTIVE INSIGHTS
# ============================================================================
print("\n10. PREDICTIVE INSIGHTS & RECOMMENDATIONS")
print("-" * 100)

# Identify potential promotable employees
promotable = df_analysis[
    (df_analysis['Performance_Rating'] >= 4) & 
    (df_analysis['Years_at_Company'] >= 3) & 
    (df_analysis['Job_Satisfaction'] >= 3)
]

print(f"\n🎯 Promotable Candidates: {len(promotable)} employees")
print(f"  Characteristics: Performance ≥4, Tenure ≥3 years, Satisfaction ≥3")

# Identify flight risk (likely to leave)
flight_risk = df_analysis[
    (df_analysis['Job_Satisfaction'] <= 2) | 
    ((df_analysis['Overtime'] == 'Yes') & (df_analysis['Job_Satisfaction'] <= 2)) |
    ((df_analysis['Performance_Rating'] <= 2) & (df_analysis['Years_at_Company'] < 2))
]

print(f"\n⚠️  Flight Risk Employees: {len(flight_risk)} employees")
print(f"  These employees need immediate attention and support")

# Identify engagement opportunities
engagement_opportunity = df_analysis[
    (df_analysis['Performance_Rating'] >= 3) & 
    (df_analysis['Job_Satisfaction'] < 3) & 
    (df_analysis['Attrition'] == 'No')
]

print(f"\n💡 Engagement Opportunities: {len(engagement_opportunity)} employees")
print(f"  Good performers but average/low satisfaction - high potential if engaged")

# ============================================================================
# 11. SUMMARY STATISTICS
# ============================================================================
print("\n" + "=" * 100)
print("ADVANCED ANALYSIS SUMMARY")
print("=" * 100)

summary_stats = {
    'Total Employees': len(df_analysis),
    'Attrition Rate': f"{(df_analysis['Attrition_Binary'].mean() * 100):.2f}%",
    'High Risk Employees': f"{len(high_risk)} ({(len(high_risk)/len(df_analysis))*100:.2f}%)",
    'Flight Risk Employees': f"{len(flight_risk)} ({(len(flight_risk)/len(df_analysis))*100:.2f}%)",
    'Promotable Candidates': f"{len(promotable)} ({(len(promotable)/len(df_analysis))*100:.2f}%)",
    'Salary Gini Coefficient': f"{gini:.4f}",
    'Gender Pay Gap': f"{gap_pct:+.2f}%",
    'Performance-Salary Reward Differential': f"{reward_gap:.2f}%"
}

for metric, value in summary_stats.items():
    print(f"  {metric:35s}: {value}")

print("\n" + "=" * 100)
print("ADVANCED ANALYSIS COMPLETED")
print("=" * 100)
