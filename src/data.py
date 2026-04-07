import numpy as np
import pandas as pd

def make_ops_data(n=7000):
    """Generate realistic university service desk tickets over ~2 years.

    Distribution based on real benchmarks:
    - IT Support: 35%
    - Facilities: 25%
    - HR Services: 20%
    - Finance: 15%
    - Library: 5%
    """
    rng = np.random.default_rng(42)

    departments = ['IT Support', 'Facilities', 'HR Services', 'Finance', 'Library']
    dept_weights = [0.35, 0.25, 0.20, 0.15, 0.05]

    it_issues = ['VPN Connection Issue', 'Printer Not Working', 'Software Installation',
                 'Password Reset', 'Network Outage', 'Email Configuration', 'Hardware Replacement']
    facilities_issues = ['HVAC Issue', 'Leak Repair', 'Lighting Problem', 'Elevator Service',
                        'Door Lock Issue', 'Carpet Cleaning', 'Temperature Control']
    hr_issues = ['Benefits Question', 'Leave Request', 'Payroll Inquiry', 'Policy Clarification',
                'Background Check', 'Onboarding Support', 'Training Registration']
    finance_issues = ['Expense Report', 'Purchase Order', 'Invoice Payment', 'Budget Inquiry',
                     'Grant Administration', 'Travel Reimbursement', 'Account Access']
    library_issues = ['Book Request', 'Access Problem', 'Technical Support', 'Printing Issue',
                     'Database Access', 'Loan Renewal', 'Equipment Checkout']

    # Priority distribution: Critical 5%, High 20%, Medium 50%, Low 25%
    priorities = ['Critical', 'High', 'Medium', 'Low']
    priority_weights = [0.05, 0.20, 0.50, 0.25]

    months = list(range(1, 25))  # 2 years
    days_of_week = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

    dept_arr = rng.choice(departments, n, p=dept_weights)

    issue_arr = np.empty(n, dtype=object)
    for i, dept in enumerate(dept_arr):
        if dept == 'IT Support':
            issue_arr[i] = rng.choice(it_issues)
        elif dept == 'Facilities':
            issue_arr[i] = rng.choice(facilities_issues)
        elif dept == 'HR Services':
            issue_arr[i] = rng.choice(hr_issues)
        elif dept == 'Finance':
            issue_arr[i] = rng.choice(finance_issues)
        else:  # Library
            issue_arr[i] = rng.choice(library_issues)

    priority_arr = rng.choice(priorities, n, p=priority_weights)

    month_arr = rng.choice(months, n)
    day_arr = rng.choice(range(7), n)
    # More tickets during business hours (8am-5pm)
    hour_arr = np.where(day_arr < 5,  # Weekdays
                       rng.normal(13, 3, n).astype(int),  # Peak business hours
                       rng.integers(8, 17, n))  # Weekends, narrower range
    hour_arr = np.clip(hour_arr, 8, 18)  # Constrain to 8am-6pm

    # Wait hours based on priority and department
    # SLA targets: Critical 4hrs, High 8hrs, Medium 24hrs, Low 72hrs
    wait_hours = np.zeros(n)
    for i, (p, d) in enumerate(zip(priority_arr, dept_arr)):
        # Base SLA hours
        base = {'Critical': 4, 'High': 8, 'Medium': 24, 'Low': 72}.get(p, 24)

        # Department multiplier (some depts respond faster)
        dept_mult = {
            'IT Support': 0.9,      # Quick response
            'Facilities': 1.2,      # Slower, needs coordination
            'HR Services': 1.0,     # Standard
            'Finance': 1.1,         # Moderate
            'Library': 0.85         # Usually quick
        }.get(d, 1.0)

        # Add variability (some meet SLA, some don't)
        variance = rng.uniform(0.7, 1.5)
        wait_hours[i] = max(0.25, base * dept_mult * variance)

    sla_met = np.zeros(n, dtype=bool)
    for i, (wait, p) in enumerate(zip(wait_hours, priority_arr)):
        sla_target = {'Critical': 4, 'High': 8, 'Medium': 24, 'Low': 72}.get(p, 24)
        # 85% compliance on Critical, 80% on High, 75% on Medium, 70% on Low
        compliance_rate = {'Critical': 0.85, 'High': 0.80, 'Medium': 0.75, 'Low': 0.70}.get(p, 0.75)
        sla_met[i] = rng.random() < compliance_rate

    # Satisfaction: higher when SLA met, lower when not
    # Mean around 3.8/5 across all tickets
    satisfaction = np.where(sla_met,
                           rng.normal(4.2, 0.5, n),
                           rng.normal(2.8, 0.7, n))
    satisfaction = np.clip(satisfaction, 1.0, 5.0)

    df = pd.DataFrame({
        'ticket_id': [f'TKT-{i:06d}' for i in range(n)],
        'dept': dept_arr,
        'category': issue_arr,  # Using 'category' for compatibility with existing queries
        'priority': priority_arr,
        'created_hour': hour_arr,
        'day_of_week': [days_of_week[d] for d in day_arr],
        'month': month_arr,
        'wait_hours': np.round(wait_hours, 1),
        'sla_met': sla_met,
        'satisfaction': np.round(satisfaction, 1)
    })

    return df
