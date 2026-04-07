import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from utils import make_html

def build_dashboard(df, metrics):
    charts = []

    # 1. Weekly trend (tickets by month)
    fig, ax = plt.subplots(figsize=(9, 4))
    monthly = metrics['monthly'].sort_values('month')
    ax.bar(monthly['month'], monthly['tickets'], color='#3b82f6', alpha=0.7)
    ax.plot(monthly['month'], monthly['tickets'], marker='o', color='#1e3a5f', linewidth=2)
    ax.set_xlabel('Month')
    ax.set_ylabel('Number of Tickets')
    ax.set_title('Monthly Ticket Volume')
    charts.append(('Monthly Volume', fig))

    # 2. SLA by department
    fig, ax = plt.subplots(figsize=(8, 5))
    dept_data = metrics['dept_summary'].sort_values('sla_rate')
    colors = ['#ef4444' if x < 0.75 else '#10b981' for x in dept_data['sla_rate']]
    ax.barh(dept_data['dept'], dept_data['sla_rate'] * 100, color=colors)
    ax.set_xlabel('SLA Rate (%)')
    ax.set_title('SLA Compliance by Department')
    ax.set_xlim([0, 105])
    charts.append(('SLA by Department', fig))

    # 3. Staffing heatmap (hour × day_of_week)
    fig, ax = plt.subplots(figsize=(10, 6))
    heatmap_data = metrics['hourly_volume']
    sns.heatmap(heatmap_data, cmap='YlOrRd', annot=False, fmt='d', cbar_kws={'label': 'Tickets'}, ax=ax)
    ax.set_xlabel('Day of Week')
    ax.set_ylabel('Hour of Day')
    ax.set_title('Staffing Heatmap: Ticket Volume by Hour & Day')
    charts.append(('Staffing Heatmap', fig))

    # 4. Priority breakdown by dept
    fig, ax = plt.subplots(figsize=(10, 5))
    priority_dept = df.pivot_table(
        index='dept',
        columns='priority',
        values='ticket_id',
        aggfunc='count',
        fill_value=0
    )
    priority_cols = ['Critical', 'High', 'Medium', 'Low']
    priority_dept = priority_dept[[col for col in priority_cols if col in priority_dept.columns]]
    priority_dept.plot(kind='bar', ax=ax, color=['#ef4444', '#f59e0b', '#3b82f6', '#10b981'])
    ax.set_ylabel('Count')
    ax.set_xlabel('Department')
    ax.set_title('Ticket Priority Distribution by Department')
    ax.legend(title='Priority')
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
    charts.append(('Priority by Dept', fig))

    # 5. Satisfaction by dept
    fig, ax = plt.subplots(figsize=(8, 4))
    dept_sat = df.groupby('dept')['satisfaction'].mean().sort_values(ascending=False)
    ax.bar(dept_sat.index, dept_sat.values, color='#8b5cf6')
    ax.set_ylabel('Avg Satisfaction')
    ax.set_title('User Satisfaction by Department')
    ax.set_ylim([0, 5])
    charts.append(('Satisfaction by Dept', fig))

    # 6. Bottleneck flags
    fig, ax = plt.subplots(figsize=(8, 4))
    dept_wait = metrics['dept_summary'].sort_values('avg_wait', ascending=False)
    colors_wait = ['#ef4444' if x > 15 else '#f59e0b' if x > 8 else '#10b981' for x in dept_wait['avg_wait']]
    ax.bar(dept_wait['dept'], dept_wait['avg_wait'], color=colors_wait)
    ax.axhline(15, color='red', linestyle='--', alpha=0.5, label='High Wait Threshold')
    ax.set_ylabel('Avg Wait (hrs)')
    ax.set_title('Wait Time Bottlenecks by Department')
    ax.legend()
    charts.append(('Bottlenecks', fig))

    kpis = [
        ('Total Tickets', f"{len(df):,}"),
        ('SLA Rate', f"{metrics['sla_rate']:.1%}"),
        ('Avg Wait (hrs)', f"{metrics['avg_wait']:.1f}"),
        ('Satisfaction', f"{metrics['avg_sat']:.2f}/5")
    ]

    html = make_html(charts, 'University Operations Dashboard', kpis)
    with open('outputs/ops_dashboard.html', 'w') as f:
        f.write(html)
