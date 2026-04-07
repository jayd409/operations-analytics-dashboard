import sys, os
sys.path.insert(0, 'src')
os.makedirs('outputs', exist_ok=True)

from ops_data import make_ops_data
from metrics import get_metrics
from ops_charts import build_dashboard
from database import save_to_db, query

df = make_ops_data(7000)

save_to_db(df, 'ops_tickets')

metrics = get_metrics(df)

print("University Operations Dashboard")
print(f"  Total Tickets   : {len(df):,}")
print(f"  SLA Compliance  : {metrics['sla_rate']:.1%}")
print(f"  Avg Wait        : {metrics['avg_wait']:.1f} hrs")
print(f"  Satisfaction    : {metrics['avg_sat']:.2f}/5")

build_dashboard(df, metrics)

# --- SQL Analytics (SQLite) ---
print("\n--- SQL Analytics (SQLite) ---")

# SLA compliance rate by department
sla_by_dept = query("""
    SELECT dept,
           COUNT(*) as total_tickets,
           SUM(CASE WHEN sla_met THEN 1 ELSE 0 END) as sla_met_count,
           ROUND(SUM(CASE WHEN sla_met THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as sla_compliance_rate
    FROM ops_tickets
    GROUP BY dept ORDER BY sla_compliance_rate DESC
""")
print("\nSLA Compliance Rate by Department:")
print(sla_by_dept.to_string(index=False))

# Average wait time by category
wait_by_category = query("""
    SELECT category,
           COUNT(*) as ticket_count,
           ROUND(AVG(wait_hours), 2) as avg_wait_hours,
           ROUND(MIN(wait_hours), 2) as min_wait,
           ROUND(MAX(wait_hours), 2) as max_wait
    FROM ops_tickets
    GROUP BY category ORDER BY avg_wait_hours DESC
""")
print("\nAverage Wait Time by Category:")
print(wait_by_category.to_string(index=False))

# Satisfaction scores by department
satisfaction_by_dept = query("""
    SELECT dept,
           COUNT(*) as ticket_count,
           ROUND(AVG(satisfaction), 2) as avg_satisfaction,
           ROUND(MIN(satisfaction), 1) as min_satisfaction,
           ROUND(MAX(satisfaction), 1) as max_satisfaction
    FROM ops_tickets
    GROUP BY dept ORDER BY avg_satisfaction DESC
""")
print("\nSatisfaction Scores by Department:")
print(satisfaction_by_dept.to_string(index=False))

print("\nDone — open outputs/ops_dashboard.html")
