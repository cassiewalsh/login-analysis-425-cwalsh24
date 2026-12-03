# Facts (course 425, cwalsh24)

- **a. Total login attempts:** 1,292,180
- **b. Failed logins:** 19.85%
- **c. Login attempts by day of week:**

| Day | Attempts |
|---|---|
| Monday | 235,521 |
| Tuesday | 252,117 |
| Wednesday | 249,695 |
| Thursday | 232,287 |
| Friday | 240,374 |
| Saturday | 59,952 |
| Sunday | 22,234 |

![Login attempts by day of week](logins_by_day_of_week.png)

- **d. Avg login attempts per employee per active day:** 19.68
- **Employee login summary (employee_logins.csv):** 1,474 rows
- **Top 15 usernames by failure rate** (failed ÷ attempts with a known outcome; blank = null):

| UserName | IsEmployee | TotalAttempts | FailedLogins | FailureRate (%) |
|---|---|---|---|---|
| Admin | No | 1,277 | 1,277 | 100.00 |
| EJeanneau51 | Yes | 10,526 | 8,630 | 81.99 |
| ABragger43 | Yes | 2,504 | 1,429 | 57.07 |
| LEvennett22 | Yes | 1,473 | 786 | 53.36 |
| MVedeniktov67 | Yes | 2,569 | 1,218 | 47.41 |
| GDunstone64 | Yes | 2,580 | 1,215 | 47.09 |
| MCowdray63 | Yes | 1,239 | 570 | 46.00 |
| EMaclaine19 | Yes | 2,235 | 1,008 | 45.10 |
| SSpeariett40 | Yes | 1,320 | 580 | 43.94 |
| EDoveston85 | Yes | 4,220 | 1,748 | 41.42 |
| JGuerra86 | Yes | 2,266 | 928 | 40.95 |
| WDeller12 | Yes | 1,643 | 654 | 39.81 |
| ZGirodias96 | Yes | 2,090 | 816 | 39.04 |
| LMaylor89 | Yes | 1,356 | 510 | 37.61 |
| MForrestor62 | Yes | 1,161 | 427 | 36.78 |

![Top 15 usernames by failure rate](failure_rates_top15.png)


## Data quality

- Attempts with no LoginSuccess value (excluded from b): 0
- Attempts with missing/invalid Date (excluded from c and d): 0
