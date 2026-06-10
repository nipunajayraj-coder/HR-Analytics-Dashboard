"""
HR Analytics Dataset Generator
Creates a realistic HR dataset with 500 employees for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Parameters
n_employees = 500

# Generate Employee IDs
employee_ids = [f"EMP{str(i).zfill(4)}" for i in range(1, n_employees + 1)]

# Generate Employee Names
first_names = ['John', 'Emily', 'Michael', 'Sarah', 'David', 'Jessica', 'Robert', 'Lisa', 'James', 'Maria',
               'William', 'Anna', 'Richard', 'Jennifer', 'Joseph', 'Patricia', 'Charles', 'Barbara', 'Thomas', 'Carol',
               'Christopher', 'Sandra', 'Daniel', 'Nancy', 'Matthew', 'Karen', 'Anthony', 'Betty', 'Mark', 'Catherine']

last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
              'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
              'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson']

employee_names = [f"{random.choice(first_names)} {random.choice(last_names)}" for _ in range(n_employees)]

# Generate Age
age = np.random.randint(22, 65, n_employees)

# Generate Gender
gender = np.random.choice(['Male', 'Female'], n_employees, p=[0.55, 0.45])

# Generate Department
departments = ['Sales', 'HR', 'IT', 'Finance', 'Operations', 'Marketing', 'Customer Service']
department = np.random.choice(departments, n_employees, p=[0.20, 0.10, 0.25, 0.12, 0.15, 0.10, 0.08])

# Generate Job Role based on Department
job_roles_map = {
    'Sales': ['Sales Executive', 'Sales Manager', 'Sales Lead', 'Account Manager', 'Business Development Manager'],
    'HR': ['HR Manager', 'Recruiter', 'HR Specialist', 'Payroll Specialist', 'HR Coordinator'],
    'IT': ['Software Developer', 'IT Manager', 'Systems Administrator', 'Database Administrator', 'Tech Lead'],
    'Finance': ['Financial Analyst', 'Accountant', 'Finance Manager', 'Controller', 'Budget Analyst'],
    'Operations': ['Operations Manager', 'Process Analyst', 'Logistics Coordinator', 'Operations Specialist', 'Supply Chain Analyst'],
    'Marketing': ['Marketing Manager', 'Digital Marketing Specialist', 'Content Writer', 'Marketing Analyst', 'Brand Manager'],
    'Customer Service': ['Customer Service Representative', 'Customer Support Specialist', 'Customer Service Supervisor', 'Support Lead', 'Quality Analyst']
}

job_role = [random.choice(job_roles_map[dept]) for dept in department]

# Generate Education
education = np.random.choice(['High School', 'Bachelor', 'Master', 'PhD'], n_employees, p=[0.15, 0.50, 0.30, 0.05])

# Generate Salary (based on education and age)
salary = []
for i in range(n_employees):
    base_salary = {
        'High School': 30000,
        'Bachelor': 50000,
        'Master': 70000,
        'PhD': 85000
    }[education[i]]
    experience_factor = (age[i] - 22) * 1000  # ~1000 per year of potential experience
    salary.append(int(base_salary + experience_factor + np.random.normal(0, 5000)))

# Generate Years at Company
years_at_company = np.random.randint(0, 30, n_employees)

# Generate Performance Rating (1-5)
performance_rating = np.random.choice([1, 2, 3, 4, 5], n_employees, p=[0.05, 0.10, 0.30, 0.40, 0.15])

# Generate Job Satisfaction (1-4 scale)
job_satisfaction = np.random.choice([1, 2, 3, 4], n_employees, p=[0.15, 0.25, 0.40, 0.20])

# Generate Work-Life Balance (1-4 scale)
work_life_balance = np.random.choice([1, 2, 3, 4], n_employees, p=[0.20, 0.30, 0.35, 0.15])

# Generate Overtime (Yes/No) - more likely for lower satisfaction
overtime = []
for i in range(n_employees):
    if job_satisfaction[i] <= 2:
        overtime.append(np.random.choice(['Yes', 'No'], p=[0.70, 0.30]))
    else:
        overtime.append(np.random.choice(['Yes', 'No'], p=[0.25, 0.75]))

# Generate Attrition (Yes/No) - influenced by satisfaction and salary
attrition = []
for i in range(n_employees):
    # Higher attrition for lower satisfaction, lower salary, longer tenure
    attrition_prob = 0.1  # base probability
    
    if job_satisfaction[i] <= 2:
        attrition_prob += 0.25
    elif job_satisfaction[i] == 3:
        attrition_prob += 0.10
    
    if work_life_balance[i] <= 2:
        attrition_prob += 0.15
    
    if salary[i] < 40000:
        attrition_prob += 0.10
    
    if performance_rating[i] <= 2:
        attrition_prob += 0.12
    
    attrition_prob = min(attrition_prob, 0.60)  # Cap at 60%
    attrition.append(np.random.choice(['Yes', 'No'], p=[attrition_prob, 1 - attrition_prob]))

# Generate Attendance Percentage
attendance_percentage = []
for i in range(n_employees):
    if attrition[i] == 'Yes':
        # People leaving tend to have lower attendance
        att = np.random.normal(82, 8)
    else:
        att = np.random.normal(92, 5)
    attendance_percentage.append(max(60, min(100, round(att, 2))))

# Generate Marital Status
marital_status = np.random.choice(['Single', 'Married', 'Divorced', 'Widowed'], n_employees, p=[0.35, 0.50, 0.12, 0.03])

# Create DataFrame
df = pd.DataFrame({
    'Employee_ID': employee_ids,
    'Employee_Name': employee_names,
    'Age': age,
    'Gender': gender,
    'Department': department,
    'Job_Role': job_role,
    'Education': education,
    'Salary': salary,
    'Years_at_Company': years_at_company,
    'Performance_Rating': performance_rating,
    'Job_Satisfaction': job_satisfaction,
    'Work_Life_Balance': work_life_balance,
    'Overtime': overtime,
    'Attrition': attrition,
    'Attendance_Percentage': attendance_percentage,
    'Marital_Status': marital_status
})

# Save to CSV
output_path = '/Users/nipunraj/HR Analytics Dashboard/01_Data/HR_Analytics_Dataset.csv'
df.to_csv(output_path, index=False)

print(f"✓ HR Analytics Dataset created successfully!")
print(f"✓ Total Records: {len(df)}")
print(f"✓ File saved to: {output_path}")
print(f"\nDataset Preview:")
print(df.head(10))
print(f"\nDataset Info:")
print(df.info())
print(f"\nBasic Statistics:")
print(df.describe())
