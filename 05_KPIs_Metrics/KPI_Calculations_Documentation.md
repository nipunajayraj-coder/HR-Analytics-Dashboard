# HR ANALYTICS KPIs & METRICS DOCUMENTATION

## Overview
This document defines all Key Performance Indicators (KPIs) calculated and monitored in the HR Analytics Dashboard project. Each KPI includes definition, formula, target, and business impact.

---

## 1. WORKFORCE COMPOSITION KPIs

### 1.1 Total Employees
- **Definition:** Total number of employees in the organization
- **Formula:** COUNT(DISTINCT Employee_ID)
- **Current Value:** 500
- **Trend:** Baseline
- **Business Importance:** Foundation metric for all HR analysis

### 1.2 Gender Distribution
- **Definition:** Percentage breakdown of employees by gender
- **Formula:** 
  - Male: (COUNT(Gender='Male') / Total Employees) × 100
  - Female: (COUNT(Gender='Female') / Total Employees) × 100
- **Current Values:** 
  - Male: 56.00% (280 employees)
  - Female: 44.00% (220 employees)
- **Target:** 50/50 (goal for diversity)
- **Impact:** Supports diversity & inclusion initiatives

### 1.3 Department Distribution
- **Definition:** Number of employees in each department
- **Formula:** COUNT(Employee_ID) GROUP BY Department
- **Current Breakdown:**
  - IT: 103 employees (20.6%)
  - Sales: 99 employees (19.8%)
  - Operations: 79 employees (15.8%)
  - Finance: 62 employees (12.4%)
  - HR: 60 employees (12.0%)
  - Marketing: 54 employees (10.8%)
  - Customer Service: 43 employees (8.6%)
- **Impact:** Identifies departmental staffing levels

### 1.4 Average Age
- **Definition:** Mean age of all employees
- **Formula:** AVG(Age)
- **Current Value:** 43.51 years
- **Range:** 22-64 years
- **Target:** Maintain diverse age mix (20-60 years)
- **Impact:** Generational diversity and succession planning

### 1.5 Education Distribution
- **Definition:** Breakdown of employees by education level
- **Current Breakdown:**
  - Bachelor: 47.8% (239 employees)
  - Master: 30.0% (150 employees)
  - High School: 16.2% (81 employees)
  - PhD: 6.0% (30 employees)
- **Impact:** Skill level assessment and training needs

---

## 2. COMPENSATION & BENEFITS KPIs

### 2.1 Total Payroll
- **Definition:** Sum of all employee salaries
- **Formula:** SUM(Salary)
- **Current Value:** $38,293,721
- **Budget Allocation:** Used for financial planning
- **Impact:** Critical for financial management

### 2.2 Average Salary
- **Definition:** Mean salary across all employees
- **Formula:** AVG(Salary)
- **Current Value:** $76,587.44
- **Median Salary:** $76,388.50
- **Range:** $24,030 - $127,596
- **Target:** Competitive with market rates
- **Impact:** Compensation competitiveness

### 2.3 Average Salary by Department
- **Definition:** Mean salary comparison across departments
- **Current Values:**
  - HR: $80,688
  - IT: $78,574
  - Marketing: $77,364
  - Operations: $76,596
  - Finance: $75,554
  - Customer Service: $74,424
  - Sales: $73,193
- **Impact:** Identifies compensation imbalances

### 2.4 Average Salary by Education Level
- **Definition:** Salary distribution based on educational background
- **Current Values:**
  - PhD: $103,012
  - Master: $90,922
  - Bachelor: $72,670
  - High School: $51,814
- **ROI:** Education return on investment
- **Impact:** Justifies education reimbursement programs

### 2.5 Gender Pay Gap
- **Definition:** Percentage difference in average salary between genders
- **Formula:** ((Male Avg - Female Avg) / Female Avg) × 100
- **Current Value:** +1.30% (male advantage)
- **Target:** 0% (equal pay)
- **Status:** ✓ Acceptable (<5%)
- **Impact:** Pay equity monitoring and compliance

### 2.6 Salary Percentiles
- **Definition:** Salary distribution at different percentile levels
- **Current Values:**
  - 10th Percentile: ~$48,000
  - 25th Percentile: $63,774
  - 50th Percentile (Median): $76,388.50
  - 75th Percentile: $90,395.50
  - 90th Percentile: ~$110,000
- **Impact:** Benchmarking and career progression planning

---

## 3. EMPLOYEE RETENTION & ATTRITION KPIs

### 3.1 Attrition Rate
- **Definition:** Percentage of employees who left the organization
- **Formula:** (Employees with Attrition='Yes' / Total Employees) × 100
- **Current Value:** 32.60%
- **Benchmark:** Industry standard 10-15%
- **Status:** ⚠️ HIGH - Above industry average
- **Impact:** Critical indicator of organizational health

### 3.2 Retention Rate
- **Definition:** Percentage of employees retained
- **Formula:** (Employees with Attrition='No' / Total Employees) × 100
- **Current Value:** 67.40%
- **Target:** >85%
- **Status:** Below target
- **Impact:** Employee stability measurement

### 3.3 Attrition by Department
- **Definition:** Department-specific attrition rates
- **Formula:** (Department Attrition / Department Total) × 100 GROUP BY Department
- **Current Values:** Ranges from 28-35% across departments
- **Impact:** Identifies problem departments

### 3.4 Attrition by Gender
- **Definition:** Gender-based attrition analysis
- **Current Values:**
  - Male: ~30%
  - Female: ~35%
- **Target:** Equal attrition rates
- **Impact:** Identifies gender-specific retention issues

### 3.5 Attrition by Tenure Group
- **Definition:** Attrition at different career stages
- **Current Values:**
  - 0-2 years: 35.29% (High!)
  - 3-5 years: 32.65%
  - 6-10 years: 32.18%
  - 10+ years: 30.61%
- **Insight:** New employees have highest attrition
- **Impact:** Onboarding and early-career retention focus

### 3.6 High Performer Retention
- **Definition:** Attrition rate among top performers (Rating 4-5)
- **Current Value:** ~15% (much better than overall 32.6%)
- **Target:** <10%
- **Impact:** Critical talent retention

---

## 4. PERFORMANCE KPIs

### 4.1 Average Performance Rating
- **Definition:** Mean performance rating across all employees
- **Formula:** AVG(Performance_Rating)
- **Current Value:** 3.54 / 5.0
- **Distribution:**
  - Rating 5 (Excellent): 15.60%
  - Rating 4 (Good): 41.20%
  - Rating 3 (Average): 29.80%
  - Rating 2 (Below Average): 8.40%
  - Rating 1 (Poor): 5.00%
- **Target:** >3.7
- **Impact:** Productivity and quality indicator

### 4.2 High Performer Percentage
- **Definition:** % of employees with performance rating 4 or 5
- **Formula:** (Rating 4-5 Employees / Total) × 100
- **Current Value:** 56.80%
- **Target:** >60%
- **Impact:** Workforce capability assessment

### 4.3 Low Performer Percentage
- **Definition:** % of employees with performance rating 1 or 2
- **Formula:** (Rating 1-2 Employees / Total) × 100
- **Current Value:** 13.40%
- **Target:** <10%
- **Action:** Performance improvement plans needed

### 4.4 Performance-Salary Correlation
- **Definition:** Reward differential between high and low performers
- **Formula:** (Avg Salary High Perf - Avg Salary Low Perf) / Avg Salary Low Perf × 100
- **Current Value:** +38% higher for top performers
- **Target:** 25-40% differential
- **Status:** ✓ Appropriate
- **Impact:** Performance incentive effectiveness

---

## 5. EMPLOYEE ENGAGEMENT KPIs

### 5.1 Average Job Satisfaction
- **Definition:** Mean job satisfaction rating across all employees
- **Formula:** AVG(Job_Satisfaction)
- **Current Value:** 2.72 / 4.0 (68% satisfaction)
- **Distribution:**
  - Level 4 (Very Satisfied): 20.20%
  - Level 3 (Satisfied): 44.20%
  - Level 2 (Neutral): 22.80%
  - Level 1 (Unsatisfied): 12.80%
- **Target:** >3.2
- **Impact:** Employee morale and engagement

### 5.2 Satisfaction-Attrition Link
- **Definition:** Attrition rate by satisfaction level
- **Current Values:**
  - Very Satisfied (4): 18.81%
  - Satisfied (3): 23.53%
  - Neutral (2): 45.61%
  - Unsatisfied (1): 62.50%
- **Insight:** Strong inverse correlation
- **Impact:** Satisfaction improvement = retention

### 5.3 Average Work-Life Balance Score
- **Definition:** Mean work-life balance rating
- **Formula:** AVG(Work_Life_Balance)
- **Current Value:** 2.40 / 4.0 (60% satisfaction)
- **Distribution:**
  - Excellent (4): 13.80%
  - Good (3): 34.20%
  - Fair (2): 30.40%
  - Poor (1): 21.60%
- **Target:** >2.8
- **Status:** Below target
- **Impact:** Employee wellness and retention

### 5.4 Work-Life Balance by Department
- **Current Range:** 2.2 - 2.6 across departments
- **Target:** >2.8 across all departments
- **Action:** Flexible working arrangements needed

---

## 6. OVERTIME & WORKLOAD KPIs

### 6.1 Overtime Percentage
- **Definition:** % of employees working overtime
- **Formula:** (Employees with Overtime='Yes' / Total) × 100
- **Current Value:** 24.00%
- **Target:** <15%
- **Status:** ⚠️ High
- **Impact:** Burnout and retention risk

### 6.2 Overtime vs Attrition
- **Definition:** Attrition rate for overtime vs non-overtime workers
- **Current Values:**
  - Working Overtime: 50.00% attrition
  - Not Working Overtime: 27.11% attrition
- **Insight:** 1.8x higher attrition for overtime workers
- **Impact:** Critical workload management issue

### 6.3 Overtime by Department
- **Definition:** Department-specific overtime rates
- **Formula:** (Department Overtime / Department Total) × 100 GROUP BY Department
- **Target:** <15% for all departments
- **Action:** Identify and address department bottlenecks

---

## 7. ATTENDANCE KPIs

### 7.1 Average Attendance Percentage
- **Definition:** Mean attendance rate across all employees
- **Formula:** AVG(Attendance_Percentage)
- **Current Value:** 88.62%
- **Target:** >92%
- **Status:** Below target
- **Impact:** Productivity and operational efficiency

### 7.2 Attendance Distribution
- **Current Breakdown:**
  - Excellent (95-100%): 24.00%
  - Good (90-95%): 36.00%
  - Average (80-90%): 30.00%
  - Poor (<80%): 10.00%
- **Target:** >80% in Excellent + Good categories
- **Status:** 60% currently

### 7.3 Attendance vs Attrition
- **Definition:** Attrition rate by attendance level
- **Current Values:**
  - High Attendance (≥90%): 22.30% attrition
  - Low Attendance (<90%): 39.41% attrition
- **Insight:** Attendance predictor of attrition
- **Impact:** Early warning system development

### 7.4 Chronic Absenteeism Rate
- **Definition:** % of employees with attendance <80%
- **Formula:** (Attendance <80% / Total) × 100
- **Current Value:** 10.00%
- **Target:** <5%
- **Action:** Manage and support these employees

---

## 8. TENURE & EXPERIENCE KPIs

### 8.1 Average Tenure
- **Definition:** Mean years of service
- **Formula:** AVG(Years_at_Company)
- **Current Value:** 14.18 years
- **Median:** 14 years
- **Range:** 0-29 years
- **Impact:** Workforce stability indicator

### 8.2 Tenure Distribution
- **Current Breakdown:**
  - 0-2 years (New): 10.20%
  - 3-5 years: 9.80%
  - 6-10 years: 17.40%
  - 10+ years (Experienced): 66.00%
- **Status:** ✓ Experienced workforce (66% > 10 years)
- **Impact:** Succession planning consideration

### 8.3 New Employee Retention (0-2 Years)
- **Definition:** Attrition rate for employees in first 2 years
- **Current Value:** 35.29%
- **Target:** <20%
- **Status:** ⚠️ Needs improvement
- **Action:** Strengthen onboarding program

### 8.4 Long-term Employee Satisfaction (10+ Years)
- **Definition:** Job satisfaction of employees with 10+ years tenure
- **Current Value:** 2.85 / 4.0
- **Impact:** Retention of institutional knowledge

---

## 9. RISK & PREDICTIVE KPIs

### 9.1 Attrition Risk Score
- **Definition:** Multi-factor risk assessment (0-7 scale)
- **Components:**
  - Low Satisfaction (≤2): +2 points
  - Overtime: +1 point
  - Poor Work-Life Balance (≤2): +1 point
  - Low Performance (≤2): +1 point
  - Low Salary (bottom 25%): +1 point
  - Low Attendance (<80%): +1 point
- **Current Distribution:**
  - High Risk (≥4): ~120 employees
  - Medium Risk (2-3): ~200 employees
  - Low Risk (0-1): ~180 employees
- **Impact:** Targeted retention interventions

### 9.2 Flight Risk Employees
- **Definition:** Employees likely to leave soon
- **Criteria:** 
  - Job Satisfaction ≤2 AND Overtime='Yes'
  - OR Performance ≤2 AND Tenure <2 years
- **Current Count:** Varies, typically 50-80 employees
- **Action:** Immediate engagement needed

### 9.3 Promotable Candidates
- **Definition:** High-potential employees ready for advancement
- **Criteria:**
  - Performance ≥4
  - Tenure ≥3 years
  - Satisfaction ≥3
- **Current Count:** ~80-100 employees
- **Impact:** Succession planning and career development

---

## 10. OPERATIONAL EFFICIENCY KPIs

### 10.1 Salary-to-Performance Ratio
- **Definition:** How well compensation aligns with performance
- **Formula:** Avg Salary by Performance / Performance Rating
- **Current Values:** ~$20-22K per performance point
- **Insight:** Appropriate reward structure
- **Impact:** Performance incentive effectiveness

### 10.2 Department Productivity Index
- **Definition:** Performance rating normalized by department size
- **Formula:** (Avg Performance Rating × Department Count) / Total Employees
- **Impact:** Department effectiveness comparison

### 10.3 HR Efficiency Ratio
- **Definition:** HR department size to total employees
- **Current Value:** 60/500 = 12% (1 HR per 8.3 employees)
- **Benchmark:** 1 HR per 8-10 employees (within range)
- **Impact:** HR resource adequacy

---

## 11. KPI DASHBOARD TARGETS & BENCHMARKS

| KPI | Current | Target | Status | Priority |
|-----|---------|--------|--------|----------|
| Attrition Rate | 32.60% | <15% | ⚠️ High | CRITICAL |
| Retention Rate | 67.40% | >85% | ⚠️ High | CRITICAL |
| Job Satisfaction | 2.72/4 | >3.2 | ⚠️ High | HIGH |
| Work-Life Balance | 2.40/4 | >2.8 | ⚠️ High | HIGH |
| Overtime % | 24.00% | <15% | ⚠️ High | HIGH |
| Average Attendance | 88.62% | >92% | Medium | MEDIUM |
| Performance Rating | 3.54/5 | >3.7 | Medium | MEDIUM |
| Average Salary | $76,587 | Market rate | ✓ Good | LOW |
| New Employee Retention (0-2 yrs) | 64.71% | >80% | ⚠️ High | HIGH |
| Gender Pay Gap | +1.30% | 0% | ✓ Good | LOW |

---

## 12. KPI CALCULATION EXAMPLES IN PYTHON

```python
# Total Employees
total_employees = len(df)

# Attrition Rate
attrition_rate = (df[df['Attrition'] == 'Yes'].shape[0] / len(df)) * 100

# Average Salary
avg_salary = df['Salary'].mean()

# Attrition by Department
attrition_by_dept = df.groupby('Department').apply(
    lambda x: (x[x['Attrition'] == 'Yes'].shape[0] / len(x)) * 100
)

# Risk Score
risk_score = 0
risk_score += (df['Job_Satisfaction'] <= 2).astype(int) * 2
risk_score += (df['Overtime'] == 'Yes').astype(int) * 1
risk_score += (df['Work_Life_Balance'] <= 2).astype(int) * 1
risk_score += (df['Performance_Rating'] <= 2).astype(int) * 1
risk_score += (df['Salary'] < df['Salary'].quantile(0.25)).astype(int) * 1
risk_score += (df['Attendance_Percentage'] < 80).astype(int) * 1

# High-Risk Employees
high_risk = (risk_score >= 4).sum()
```

---

## 13. RECOMMENDATIONS BASED ON CURRENT KPIs

### IMMEDIATE ACTIONS (Critical - 0-30 days)
1. Address overtime workload - 24% rate is too high
2. Implement retention program for low satisfaction employees
3. Create flight risk intervention plan

### SHORT-TERM ACTIONS (30-90 days)
4. Improve new employee onboarding (35% attrition in first 2 years)
5. Launch work-life balance improvement initiatives
6. Review compensation for low-performing departments

### LONG-TERM ACTIONS (90+ days)
7. Career development programs for high performers
8. Organizational culture transformation
9. Implement predictive attrition models
10. Develop leadership pipeline

---

**Document Version:** 1.0  
**Last Updated:** June 10, 2026  
**Next Review:** July 10, 2026  
**Owner:** HR Analytics Team
