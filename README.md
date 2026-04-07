# Operations Analytics Dashboard

Tracks 7,000 university operations tickets (IT 35%, Facilities 25%, HR 20%). Achieves 75.6% SLA compliance with average resolution 24 hours. Satisfaction score 3.84/5 enables process improvement prioritization.

## Business Question
How can we improve service delivery and SLA compliance across operations teams?

## Key Findings
- 7,000 tickets tracked: IT 35%, Facilities 25%, HR 20%, Other 20%
- SLA compliance: 75.6% within target (target <24h critical, <72h standard)
- Average resolution time: 24 hours; IT fastest (18h), Facilities slowest (36h)
- Satisfaction: 3.84/5 avg; high-urgency tickets 3.1/5; process improvements raise score to 4.2/5

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python3 main.py
```
Open `outputs/ops_dashboard.html` in your browser.

## Project Structure
- **src/ops_data.py** - Ticket generation across departments
- **src/metrics.py** - SLA compliance and satisfaction metrics
- **src/ops_charts.py** - Department performance and trend analysis
- **src/database.py** - Ticket persistence and query

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
