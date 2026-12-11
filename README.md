# Operations Analytics Dashboard

A university service desk handles everything from IT problems to facilities requests. This dashboard shows where tickets come from, which teams meet their service targets and when staffing gets stretched.

**Live case study:** https://jayd409.github.io/projects/operations-analytics-dashboard/

## Business question
Where is a university service desk missing its service targets, and when does staffing get stretched?

## Approach
- Generates service tickets across IT, Facilities, HR, Finance and Library.
- Uses SQL to measure SLA compliance by department and wait time by ticket category.
- Maps ticket volume by hour and weekday to show staffing pressure.

## Key results
- 7,000 tickets with 75.6% SLA compliance, a 36.0-hour average wait and 3.84/5 satisfaction.
- IT Support has the lowest SLA compliance (74.17%); Facilities the highest (77.35%).
- Leak Repair tickets wait longest (44.97 hours on average).

## Data
Simulated with a fixed random seed, so every run produces identical results.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/operations-analytics-dashboard.git
cd operations-analytics-dashboard
pip install -r requirements.txt
python main.py
```

Then open `outputs/ops_dashboard.html` in a browser.

## Outputs
- `outputs/ops_dashboard.html`
- `outputs/data.db` (SQLite database)

## Project structure
```
.gitignore
main.py
requirements.txt
src/database.py
src/metrics.py
src/ops_charts.py
src/ops_data.py
src/utils.py
```

## Tech stack
Python, pandas, NumPy, SQLite, Matplotlib, Seaborn

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
