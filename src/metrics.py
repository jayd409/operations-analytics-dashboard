import pandas as pd

def get_metrics(df):
    """Compute ops dashboard metrics"""

    sla_rate = df['sla_met'].mean()
    avg_wait = df['wait_hours'].mean()
    avg_sat = df['satisfaction'].mean()

    # Department summary
    dept_summary = df.groupby('dept').agg({
        'ticket_id': 'count',
        'sla_met': 'mean',
        'wait_hours': 'mean'
    }).rename(columns={'ticket_id': 'tickets', 'sla_met': 'sla_rate', 'wait_hours': 'avg_wait'}).reset_index()
    dept_summary.columns = ['dept', 'tickets', 'sla_rate', 'avg_wait']

    # Hourly volume by day
    hourly_volume = df.pivot_table(
        index='created_hour',
        columns='day_of_week',
        values='ticket_id',
        aggfunc='count',
        fill_value=0
    )
    # Reorder columns
    day_order = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    hourly_volume = hourly_volume[[col for col in day_order if col in hourly_volume.columns]]

    # Monthly trend
    monthly = df.groupby('month').agg({
        'ticket_id': 'count',
        'sla_met': 'mean'
    }).rename(columns={'ticket_id': 'tickets', 'sla_met': 'sla_rate'}).reset_index()

    # Bottlenecks
    bottlenecks = dept_summary[dept_summary['sla_rate'] < 0.75].copy()

    return {
        'sla_rate': sla_rate,
        'avg_wait': avg_wait,
        'avg_sat': avg_sat,
        'dept_summary': dept_summary,
        'hourly_volume': hourly_volume,
        'monthly': monthly,
        'bottlenecks': bottlenecks
    }
