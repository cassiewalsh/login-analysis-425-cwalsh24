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

- **Logins 1+ day after termination (post_termination_logins.csv):** 4,595 rows from 5 employees
- **Not-terminated employees with no login for 30+ days as of 2022-12-01 (inactive_accounts.csv):** 2 rows
- **Attempts from usernames not in the employee file:** 1,277 attempts from 1 username(s); 0 succeeded, 1,277 failed

| Country | Failed attempts |
|---|---|
| China | 220 |
| Canada | 168 |
| Germany | 159 |
| United Kingdom | 96 |
| Taiwan | 63 |
| Australia | 56 |
| Hong Kong S.A.R. | 55 |
| South Korea | 51 |
| Netherlands | 42 |
| Italy | 40 |
| India | 39 |
| Japan | 32 |
| Belgium | 31 |
| Colombia | 21 |
| Switzerland | 20 |
| Israel | 18 |
| Mexico | 17 |
| Spain | 16 |
| Turkey | 13 |
| Thailand | 13 |
| Sweden | 10 |
| France | 9 |
| New Zealand | 9 |
| Austria | 8 |
| Finland | 6 |
| Russia | 6 |
| Greece | 5 |
| Malaysia | 5 |
| Trinidad and Tobago | 5 |
| Kenya | 5 |
| Norway | 5 |
| Brazil | 5 |
| Czechia | 4 |
| Costa Rica | 4 |
| Guatemala | 4 |
| Bahamas | 4 |
| Ireland | 4 |
| Uruguay | 4 |
| Chile | 2 |
| Vietnam | 1 |
| Denmark | 1 |
| Philippines | 1 |

- **Missing LogEntry numbers (missing_log_entries.csv):** 439 (expected every number from 5,042,020 to 6,334,638)
- **Holiday logins (holiday_summary.csv):** expectation = the average for the same weekday across every non-holiday week in the log (the other holidays are excluded from the baseline)

| Holiday | Date | Attempts | Successful | Same-weekday avg attempts | % of avg | Top failing user (failures, country) |
|---|---|---|---|---|---|---|
| Memorial Day | 2022-05-30 (Mon) | 164 | 134 | 8,094.82 | 2.03% | AFullicks10 (2, United States) |
| Independence Day | 2022-07-04 (Mon) | 8,533 | 75 | 8,094.82 | 105.41% | EJeanneau51 (8,444, North Korea) |
| Labor Day | 2022-09-05 (Mon) | 169 | 139 | 8,094.82 | 2.09% | DVitet93 (2, United States) |
| Thanksgiving | 2022-11-24 (Thu) | 180 | 139 | 8,003.69 | 2.25% | SBenito53 (3, United States) |

![Holiday login attempts vs. same-weekday average](holiday_logins_vs_baseline.png)

- **Travel distance flags (distance_flags.csv):** 31 pairs flagged (1 user(s)); 0 on the same day
  - Rule: consecutive U.S. logins by the same username are flagged when they are more than 100 miles apart and the implied speed is over 100 mph (too fast to have driven). 1,281,988 consecutive pairs checked.
  - Other thresholds (same 100-mile minimum): over 50 mph = 73 pairs, over 100 mph = 31 pairs, over 500 mph = 0 pairs

- **Part 7: did the attacks get in, and do retries look normal?**
  - Attack IPs (used by a non-employee username, or from a country where no login ever succeeded): 430. Other logins from those IPs: 0 (0 successful)
  - Failures immediately followed by a success for the same user: 187,981. After any failure, the next attempt succeeds 73.33% of the time
  - Seconds from failure to that success: median 20, 90th percentile 34; same IP as the failure 95.51% of the time
  - Successes from a different IP within 60 seconds of a failure: 0

![Seconds between a failed login and the next successful attempt (first 60 s; 174,191 pairs)](failure_to_success_seconds.png)

## Data quality

- Blank LogEntry values: 0
- Duplicate LogEntry values: 0
- U.S. logins at the round-number point (38.0, -97.0), likely an IP-geolocation default rather than a real location: 20,814
- Attempts with no LoginSuccess value (excluded from b): 0
- Attempts with missing/invalid Date (excluded from c and d): 0
- Employees whose EndDate is before their StartDate: 4 (BNatalie80, CMiquelet93, EGlossop59, RFibbings28)
  - Of those, appearing in the post-termination list: 0
- Employees with a blank StartDate (kept null): 3 (ALewis1, DLunt07, NNemrow20)
