# HR ANALYTICS POWER BI DASHBOARD - COMPLETE DESIGN GUIDE

## Dashboard Overview
A comprehensive 5-page Power BI dashboard designed for HR Analytics that provides real-time insights into employee attrition, performance, compensation, and engagement metrics.

---

## PAGE 1: EXECUTIVE SUMMARY & KPI OVERVIEW

### Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ HR ANALYTICS DASHBOARD - EXECUTIVE SUMMARY                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │ Total    │  │Attrition │  │Retention │  │ Avg      │       │
│  │Employees │  │Rate      │  │Rate      │  │Salary    │       │
│  │          │  │          │  │          │  │          │       │
│  │   500    │  │ 32.60%   │  │ 67.40%   │  │$76,587   │       │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │ Avg Age  │  │ Avg      │  │Job Sat.  │  │Overtime  │       │
│  │          │  │Tenure    │  │          │  │Rate      │       │
│  │          │  │          │  │          │  │          │       │
│  │43.5 yrs  │  │14.2 yrs  │  │2.72/4.0  │  │  24%     │       │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│  Trend Gauge: Attrition Rate (24-Month Trend)  │  Monthly Trend │
│  ┌────────────────────────────────────┐         │  (Line Chart)  │
│  │ Current: 32.60% | Target: <15%    │         │                │
│  │ Status: ⚠️ ABOVE TARGET            │         │   High → Low   │
│  └────────────────────────────────────┘         │                │
└─────────────────────────────────────────────────────────────────┘
```

### Visualizations

#### 1. KPI Cards (Top Section)
- **Total Employees:** Large number display showing 500
- **Attrition Rate:** Red indicator showing 32.60% (above threshold)
- **Retention Rate:** Green indicator showing 67.40%
- **Average Salary:** $76,587.44
- **Average Age:** 43.51 years
- **Average Tenure:** 14.18 years
- **Job Satisfaction:** 2.72/4.0
- **Overtime Rate:** 24.00%

#### 2. Attrition Trend Line Chart (Upper Center)
- **X-axis:** Last 12 months
- **Y-axis:** Attrition percentage
- **Target Line:** 15% threshold
- **Current Trend:** Relatively stable around 32%
- **Insights:** Shows consistency of attrition problem

#### 3. Key Metrics Summary Table (Bottom Section)
- Department names
- Employee count per department
- Department attrition rate
- Average salary
- Employee satisfaction score

---

## PAGE 2: ATTRITION & RETENTION DEEP DIVE

### Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ ATTRITION & RETENTION ANALYSIS                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Attrition Rate vs Target │  │ Attrition by Department  │   │
│  │ (Gauge Chart)            │  │ (Horizontal Bar Chart)   │   │
│  │                          │  │                          │   │
│  │      ⚠️ 32.60%           │  │ Dept1: 35% →━━━━━━━━   │   │
│  │      (Target: 15%)       │  │ Dept2: 32% →━━━━━      │   │
│  │                          │  │ Dept3: 30% →━━━━       │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Attrition by Gender      │  │ Attrition by Tenure     │   │
│  │ (Pie Chart)              │  │ (Column Chart)          │   │
│  │                          │  │                         │   │
│  │  Male: 30% ███           │  │ 0-2yrs: 35.3% ▓▓▓▓▓    │   │
│  │  Female: 35% ███         │  │ 3-5yrs: 32.7% ▓▓▓▓     │   │
│  │                          │  │ 6-10yrs: 32.2% ▓▓▓▓    │   │
│  │                          │  │ 10+yrs: 30.6% ▓▓▓      │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ Attrition Risk Factors (Top Reasons)                   │   │
│  │ 1. Low Job Satisfaction (≤2) → 62.5% attrition       │   │
│  │ 2. Working Overtime → 50% attrition                   │   │
│  │ 3. Poor Work-Life Balance (≤2) → 40% attrition       │   │
│  │ 4. Low Performance Rating (≤2) → 38% attrition       │   │
│  │ 5. Low Attendance (<80%) → 50% attrition             │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                 │
│  🎯 High-Risk Employees: 120 (24% of workforce at risk)       │
│  ⚡ Flight Risk: 50-80 employees need immediate attention      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Visualizations

#### 1. Attrition Gauge Chart (Top Left)
- Shows 32.60% with red zone >20%
- Target marker at 15%
- Clear visual warning of issue

#### 2. Department Attrition Bar Chart (Top Right)
- Horizontal bars showing each department
- Color coding: Red if >35%, Yellow if 30-35%, Green if <30%
- Shows IT, Sales, Operations, Finance, HR, Marketing, Customer Service

#### 3. Gender Breakdown Pie Chart (Bottom Left)
- Male attrition percentage
- Female attrition percentage
- Shows slight gender difference

#### 4. Tenure Group Column Chart (Bottom Right)
- Bars for 0-2, 3-5, 6-10, 10+ year groups
- Shows new employees have highest attrition

#### 5. Risk Factors Summary Table
- Lists top 5 factors causing attrition
- Shows attrition rate for each factor
- Highlights actionable insights

---

## PAGE 3: EMPLOYEE PERFORMANCE & SATISFACTION

### Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ PERFORMANCE & ENGAGEMENT METRICS                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Performance Rating Dist. │  │ Job Satisfaction Levels  │   │
│  │ (Column Chart)           │  │ (Pie Chart)              │   │
│  │                          │  │                          │   │
│  │ ▓▓▓▓▓ Rating 5: 15.6%   │  │ Level 4: 20%  █████     │   │
│  │ ▓▓▓▓▓▓▓▓▓ Rating 4: 41%  │  │ Level 3: 44%  ██████████│   │
│  │ ▓▓▓▓▓▓ Rating 3: 29.8%  │  │ Level 2: 23%  █████     │   │
│  │ ▓▓ Rating 2: 8.4%       │  │ Level 1: 13%  ███       │   │
│  │ ▓ Rating 1: 5%          │  │                          │   │
│  │ Avg: 3.54/5.0           │  │ Avg: 2.72/4.0            │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Work-Life Balance        │  │ Overtime Impact          │   │
│  │ (Gauge Chart)            │  │ (Card + Analysis)        │   │
│  │                          │  │                          │   │
│  │ 2.40/4.0 ━━━━━          │  │ Working OT: 50% Attr.   │   │
│  │ Below Target (2.80)      │  │ Not OT: 27% Attr.       │   │
│  │ ⚠️ 60% at good/excellent │  │ Difference: 1.8x Higher │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ Performance vs Attrition Analysis                       │   │
│  │ • High Performers (4-5): 15% attrition    ✓ Good       │   │
│  │ • Average Performers (3): 27% attrition                │   │
│  │ • Low Performers (1-2): 36% attrition    ⚠️ Concern     │   │
│  │                                                         │   │
│  │ Insight: Better performance correlates with retention  │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Visualizations

#### 1. Performance Rating Distribution (Column Chart)
- Ratings 1-5 on X-axis
- Count/percentage on Y-axis
- Shows bell curve centered at Rating 4

#### 2. Job Satisfaction Levels (Pie Chart)
- 4 segments for satisfaction levels 1-4
- Color gradient from red (unsatisfied) to green (very satisfied)
- 44% in "Satisfied" is the largest segment

#### 3. Work-Life Balance Gauge
- Current: 2.40/4.0
- Target: >2.80 (red zone currently)
- Shows trend and target line

#### 4. Overtime Impact Card
- Side-by-side comparison
- Shows 50% vs 27% attrition
- Highlights 1.8x differential

#### 5. Performance vs Attrition Summary
- Table or text box showing analysis
- Performance ratings vs attrition rates
- Actionable insights highlighted

---

## PAGE 4: COMPENSATION & BENEFITS ANALYSIS

### Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ COMPENSATION & BENEFITS DASHBOARD                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Salary by Department     │  │ Salary by Education      │   │
│  │ (Horizontal Bar)         │  │ (Horizontal Bar)         │   │
│  │                          │  │                          │   │
│  │ HR: $80,688 ████         │  │ PhD: $103,012 ███████   │   │
│  │ IT: $78,574 ████         │  │ Master: $90,922 ██████  │   │
│  │ Marketing: $77,364 ████  │  │ Bachelor: $72,670 ████  │   │
│  │ Operations: $76,596 ████ │  │ HS: $51,814 ███         │   │
│  │ Finance: $75,554 ████    │  │                          │   │
│  │ CSR: $74,424 ████        │  │ Education ROI Clear ✓   │   │
│  │ Sales: $73,193 ████      │  │                          │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Pay Equity Analysis      │  │ Salary vs Performance    │   │
│  │ (Text Box + Metrics)     │  │ (Scatter Chart)          │   │
│  │                          │  │                          │   │
│  │ Gender Pay Gap: +1.3%    │  │ ●●●●●●●●●●●●●●●●●●●●   │   │
│  │ Status: ✓ Acceptable     │  │ Clear positive trend     │   │
│  │ (Target: <5%)            │  │ High performers paid     │   │
│  │                          │  │ significantly more       │   │
│  │ Top 10% earn: $110K+     │  │ (38% differential)       │   │
│  │ Bottom 10%: $48K-        │  │                          │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ PAYROLL METRICS                                         │   │
│  │ • Total Payroll: $38,293,721                           │   │
│  │ • Average Salary: $76,587                              │   │
│  │ • Median Salary: $76,388                               │   │
│  │ • Salary Range: $24,030 - $127,596                     │   │
│  │ • Salary Gini Coefficient: 0.2847 (Low inequality) ✓  │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Visualizations

#### 1. Salary by Department (Horizontal Bar Chart)
- Shows average salary for each department
- HR highest, Sales lowest
- Helps identify compensation imbalances

#### 2. Salary by Education Level (Horizontal Bar Chart)
- PhD highest, High School lowest
- Shows ROI of education clearly
- Justifies education programs

#### 3. Pay Equity Analysis (Text Box + Numbers)
- Gender pay gap: +1.3% (acceptable)
- Top vs bottom earners
- Salary percentiles
- Status indicators (✓ or ⚠️)

#### 4. Salary vs Performance (Scatter Chart)
- Each dot represents employee
- X-axis: Performance rating
- Y-axis: Salary
- Shows positive correlation

#### 5. Payroll Summary Table
- Total payroll
- Average, median, min, max salaries
- Gini coefficient
- Distribution statistics

---

## PAGE 5: WORKFORCE ANALYTICS & PREDICTIVE INSIGHTS

### Layout
```
┌─────────────────────────────────────────────────────────────────┐
│ WORKFORCE INSIGHTS & PREDICTIVE ANALYTICS                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Risk Score Distribution  │  │ Attendance vs Attrition  │   │
│  │ (Histogram)              │  │ (Column Chart)           │   │
│  │                          │  │                          │   │
│  │ Low Risk (0-1): 36%   ▓▓ │  │ Excellent(95-100%): 18% │   │
│  │ Med Risk (2-3): 40%   ▓▓ │  │ Good (90-95%): 25%      │   │
│  │ High Risk (4-7): 24%  ▓  │  │ Average (80-90%): 38%   │   │
│  │                          │  │ Poor (<80%): 50% ⚠️     │   │
│  │ 120 HIGH-RISK employees  │  │                          │   │
│  │ Immediate attention req. │  │ Strong inverse relation  │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌──────────────────────────┐  ┌──────────────────────────┐   │
│  │ Employee Segmentation    │  │ Demographic Overview     │   │
│  │ (Pie Chart)              │  │ (Multiple Metrics)       │   │
│  │                          │  │                          │   │
│  │ Attrited: 32.6% ▓▓▓▓▓▓▓ │  │ Gender: M 56% / F 44%   │   │
│  │ Star Performers: 12% ███ │  │ Avg Age: 43.5 years     │   │
│  │ Long-term: 25% ██████    │  │ Avg Tenure: 14.2 years  │   │
│  │ New Emp: 10% ██          │  │ 10+ years: 66%          │   │
│  │ At Risk: 15% ███          │  │                          │   │
│  │ Steady: 6% ░             │  │ Workforce Stability: ✓  │   │
│  └──────────────────────────┘  └──────────────────────────┘   │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ RECOMMENDED ACTIONS (Prioritized)                      │   │
│  │                                                         │   │
│  │ 🔴 CRITICAL (This Month)                               │   │
│  │   • Address 120 high-risk employees with interventions │   │
│  │   • Reduce overtime: 24% is excessive                  │   │
│  │   • Improve satisfaction programs                      │   │
│  │                                                         │   │
│  │ 🟠 HIGH PRIORITY (Next Month)                          │   │
│  │   • Strengthen new employee onboarding (35% leaving)   │   │
│  │   • Improve work-life balance (2.40/4.0 target: 2.8)  │   │
│  │   • Department-specific retention strategies           │   │
│  │                                                         │   │
│  │ 🟡 MEDIUM PRIORITY (Next Quarter)                      │   │
│  │   • Performance improvement plans for 13.4% low rated  │   │
│  │   • Career development for 100 promotable employees    │   │
│  │   • Continue pay equity monitoring                     │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Visualizations

#### 1. Risk Score Distribution (Histogram)
- Risk scores 0-7 on X-axis
- Employee count on Y-axis
- Shows 24% in high-risk category

#### 2. Attendance vs Attrition (Column Chart)
- Attendance categories on X-axis
- Attrition percentage on Y-axis
- Shows strong inverse correlation
- Last bar (<80%) highlighted in red

#### 3. Employee Segmentation (Pie Chart)
- 6 segments:
  - Attrited (32.6%)
  - Star Performers (12%)
  - Long-term Employees (25%)
  - New Employees (10%)
  - At-Risk Employees (15%)
  - Steady Performers (6%)

#### 4. Demographic Overview (KPI Cards or Table)
- Gender distribution
- Average age
- Average tenure
- % of 10+ year employees
- Workforce stability status

#### 5. Recommended Actions (Text Box)
- Color-coded priority levels
- Specific, actionable items
- Time frames for implementation
- Quantified targets

---

## DASHBOARD INTERACTIVITY & FILTERS

### Global Filters (All Pages)
1. **Department Filter** - Dropdown to select one or all departments
2. **Gender Filter** - Option to view by Male/Female/All
3. **Age Group Filter** - 21-30, 30-40, 40-50, 50+
4. **Tenure Group Filter** - 0-2, 3-5, 6-10, 10+ years
5. **Performance Rating Filter** - Filter by rating levels
6. **Date Range Picker** - Last 30/60/90 days or custom

### Page-Specific Interactions
- **Attrition Page:** Click on department bars to drill down to individual records
- **Performance Page:** Hover over performance ratings to see employee count
- **Compensation Page:** Click salary ranges to see affected employees
- **Attendance Page:** Select attendance ranges to view risk assessment

---

## COLOR SCHEME & DESIGN STANDARDS

### KPI Status Colors
- 🟢 **Green** - Good/Target Met (≥Target)
- 🟡 **Yellow** - Warning/Slightly Below Target
- 🔴 **Red** - Critical/Significantly Below Target

### Department Colors (Consistent)
- IT: Blue
- Sales: Orange
- Operations: Green
- Finance: Purple
- HR: Red
- Marketing: Pink
- Customer Service: Teal

### Charts & Visualizations
- Primary Color: Corporate Blue (#0066CC)
- Secondary Color: Accent Orange (#FF6B35)
- Neutral: Gray (#808080)
- Positive: Green (#00AA44)
- Negative: Red (#CC0000)
- Font: Arial/Segoe UI for clarity

---

## DATA SOURCES & REFRESH SCHEDULE

### Data Connection
- Source: HR_Analytics_Cleaned.csv or SQL Server database
- Refresh Schedule: Daily at 6:00 AM
- Last Refresh: Automatic

### Data Tables Required
1. HR_Employees (main table with all 16 columns)
2. Department_Lookup (department names and codes)
3. Calendar (for date hierarchies)

---

## DASHBOARD PERFORMANCE OPTIMIZATION

### Recommendations
1. Use aggregated data where possible
2. Implement row-level security for sensitive data
3. Cache frequently accessed measures
4. Limit filter options to reduce load time
5. Use DAX measures instead of calculated columns where possible

---

## SAMPLE DAX FORMULAS FOR POWER BI

```dax
// Total Attrition Rate
Attrition_Rate = DIVIDE(
    COUNTIF(HR_Employees[Attrition], "Yes"),
    COUNTA(HR_Employees[Employee_ID]),
    0
) * 100

// Average Salary
Avg_Salary = AVERAGE(HR_Employees[Salary])

// Attrition by Department
Dept_Attrition = CALCULATE(
    [Attrition_Rate],
    FILTER(ALL(HR_Employees), 
        HR_Employees[Department] = SELECTEDVALUE(HR_Employees[Department]))
)

// High Risk Employee Count
High_Risk_Count = COUNTIFS(
    HR_Employees[Risk_Score], ">=4"
)

// Performance vs Salary
Perf_Salary_Ratio = DIVIDE(
    [Avg_Salary],
    [Avg_Performance]
)
```

---

## DASHBOARD EXPORT OPTIONS

- **PDF Export:** Full dashboard snapshot
- **PowerPoint:** Slide deck format for presentations
- **Excel:** Detailed data export with pivot tables
- **Email Subscription:** Automated weekly reports
- **Mobile View:** Responsive design for tablets/phones

---

**Dashboard Version:** 1.0  
**Created:** June 10, 2026  
**Last Modified:** June 10, 2026  
**Owner:** HR Analytics Team  
**Stakeholders:** HR Leadership, Finance, Executive Leadership
