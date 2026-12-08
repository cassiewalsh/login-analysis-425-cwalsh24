# Findings and Interpretation

**Course/NetID:** 425, cwalsh24

This file is entirely yours — `bot.py` never reads or writes it. `FACTS.md`, the CSVs, and the charts are the computed half of this lab; this file is the judgment half. Replace every bracketed placeholder below with your actual answer. A few sentences per item is normally enough.

## Part 2 — Logins by day of week

**Does the pattern make sense?** Yes. Every weekday has between 232,287 (Thursday) and 252,117 (Tuesday) login attempts, while Saturday drops to 59,952 and Sunday to 22,234. That is what a company working a normal Monday–Friday schedule should look like: most people log in on workdays, some work on Saturday, and very few on Sunday. Monday's total (235,521) is slightly lowered by two closed Monday holidays (Memorial Day and Labor Day) and slightly raised by the July 4 password attack (8,444 failed attempts), but neither changes the overall pattern.

**Does the chart make anything easier to see?** Yes. The chart makes the drop from weekdays to the weekend obvious at a glance: five bars of almost the same height and then a cliff. It also shows that Sunday is far lower than Saturday, and that the small differences between weekdays, which can look meaningful in the table, are minor next to the weekend drop. The numbers are still needed for exact values, but the chart shows the shape of the week immediately.

| Day | Attempts |
|---|---|
| Monday | 235,521 |
| Tuesday | 252,117 |
| Wednesday | 249,695 |
| Thursday | 232,287 |
| Friday | 240,374 |
| Saturday | 59,952 |
| Sunday | 22,234 |

## Part 3 — The failure-rate list

The very top of the ranking is the username "Admin," which failed 1,277 out of 1,277 attempts (100.00%). It is the only username in the top 15 that is not in the employee file. It is suspicious because "Admin" is a generic, high-privilege account name rather than a person, and it never logged in successfully. Its attempts also came from 42 different countries, which is the pattern of someone repeatedly guessing passwords for an administrator account, not an employee mistyping a password. Second on the list is employee EJeanneau51 at 81.99% (8,630 of 10,526 failed), far above the 19.85% failure rate across all 1,292,180 attempts. As Part 5 shows, almost all of those failures (8,444) came from a single password attack from North Korea on July 4; without that day, EJeanneau51's failure rate is 8.9% (186 of 2,081), below the company average.

| # | UserName | Employee? | Total attempts | Failed | Failure rate |
|---|---|---|---|---|---|
| 1 | Admin | No | 1,277 | 1,277 | 100.00% |
| 2 | EJeanneau51 | Yes | 10,526 | 8,630 | 81.99% |
| 3 | ABragger43 | Yes | 2,504 | 1,429 | 57.07% |
| 4 | LEvennett22 | Yes | 1,473 | 786 | 53.36% |
| 5 | MVedeniktov67 | Yes | 2,569 | 1,218 | 47.41% |
| 6 | GDunstone64 | Yes | 2,580 | 1,215 | 47.09% |
| 7 | MCowdray63 | Yes | 1,239 | 570 | 46.00% |
| 8 | EMaclaine19 | Yes | 2,235 | 1,008 | 45.10% |
| 9 | SSpeariett40 | Yes | 1,320 | 580 | 43.94% |
| 10 | EDoveston85 | Yes | 4,220 | 1,748 | 41.42% |
| 11 | JGuerra86 | Yes | 2,266 | 928 | 40.95% |
| 12 | WDeller12 | Yes | 1,643 | 654 | 39.81% |
| 13 | ZGirodias96 | Yes | 2,090 | 816 | 39.04% |
| 14 | LMaylor89 | Yes | 1,356 | 510 | 37.61% |
| 15 | MForrestor62 | Yes | 1,161 | 427 | 36.78% |

**Post-termination logins:** There were 4,595 login attempts, 3,413 of them successful, made one or more days after the employee's termination date, from 5 former employees. Most came from Kameko Mathwen (3,255 attempts), who was terminated on 2013-09-14 but logged in from May through November 2022. The other four (Bancroft Aldington, Dennie Olech, Hugues MacMenamin and Richard Giannoni) were terminated between late September and late November 2022 and kept logging in through the end of the log.

| Employee | EndDate | Attempts after EndDate | Successful | Failed | First login after | Last login after |
|---|---|---|---|---|---|---|
| Kameko Mathwen | 2013-09-14 | 3,255 | 2,289 | 966 | 2022-05-02 | 2022-11-30 |
| Bancroft Aldington | 2022-10-04 | 458 | 379 | 79 | 2022-10-05 | 2022-11-29 |
| Dennie Olech | 2022-09-28 | 440 | 409 | 31 | 2022-09-29 | 2022-11-30 |
| Hugues MacMenamin | 2022-11-18 | 319 | 239 | 80 | 2022-11-21 | 2022-11-30 |
| Richard Giannoni | 2022-11-22 | 123 | 97 | 26 | 2022-11-23 | 2022-11-30 |
| **Total** | | **4,595** | **3,413** | **1,182** | | |

**Inactive accounts (30+ days, not terminated):** Two current employees had not logged in for 30 or more days as of December 1, 2022: AFilon70 (last login 2022-08-16, 107 days) and EJeanneau51 (last login 2022-10-17, 45 days).

| UserName | Last login date | Days since last login (as of 2022-12-01) |
|---|---|---|
| AFilon70 | 2022-08-16 | 107 |
| EJeanneau51 | 2022-10-17 | 45 |

**Non-employee logins:** There were 1,277 login attempts from usernames not in the employee file, all from the single username "Admin." None succeeded and all 1,277 failed. The failures came from 42 countries, led by China (220), Canada (168), Germany (159) and the United Kingdom (96).

| | Attempts |
|---|---|
| Total from non-employee usernames | 1,277 |
| Succeeded | 0 |
| Failed | 1,277 |

Failed attempts by country:

| Country | Failed | Country | Failed | Country | Failed |
|---|---|---|---|---|---|
| China | 220 | Mexico | 17 | Kenya | 5 |
| Canada | 168 | Spain | 16 | Norway | 5 |
| Germany | 159 | Turkey | 13 | Brazil | 5 |
| United Kingdom | 96 | Thailand | 13 | Czechia | 4 |
| Taiwan | 63 | Sweden | 10 | Costa Rica | 4 |
| Australia | 56 | France | 9 | Guatemala | 4 |
| Hong Kong S.A.R. | 55 | New Zealand | 9 | Bahamas | 4 |
| South Korea | 51 | Austria | 8 | Ireland | 4 |
| Netherlands | 42 | Finland | 6 | Uruguay | 4 |
| Italy | 40 | Russia | 6 | Chile | 2 |
| India | 39 | Greece | 5 | Vietnam | 1 |
| Japan | 32 | Malaysia | 5 | Denmark | 1 |
| Belgium | 31 | Trinidad and Tobago | 5 | Philippines | 1 |
| Colombia | 21 | | | | |
| Switzerland | 20 | | | | |
| Israel | 18 | | | | |

## Part 4 — Who deleted the records

Your candidate and one-sentence reasoning:

**David Sketch (DSketch54)**: he has zero log entries on all 13 days with missing records despite normally appearing on 80% of weekdays, and the 439 missing rows match his usual volume (about 34 per day versus his 34.53 average) and his usual 11:00–23:00 login hours, so the deleted records were almost certainly his own.

The agent's take:
- Agent's answer (written by Claude in Claude Code, based on the bot's missing-LogEntry findings): The 439 missing LogEntry numbers aren't random. They fall on only 13 days in two windows (May 28–June 7 and August 2–9, 2022), at 11:00–23:00, about 34 per day. A deletion that targeted one person's activity would remove that person's rows and leave everyone else's intact, so the best test is to find a user who normally logs in on most workdays but has no records at all on the gap days. In this data that is DSketch54 (David Sketch): he appears on 80% of normal weekdays but on none of the 13 gap days, he averages 34.53 attempts per active day, and his login hours (11:00–23:00, peaking at noon) match the hours of the gaps. I would name him as the most likely person whose records were deleted, and therefore the most likely person to have deleted them. The log alone can't prove who ran the deletion, though; I'd confirm with the database's audit trail and a list of who has delete rights on the log table.
- Do you agree? Yes. The agent reached the same candidate by the same reasoning, and the evidence is strong because three separate measurements (which days, how many rows, and what times) all point to DSketch54 and to no one else. I also agree with its caution: the missing rows show whose activity was removed, not who removed it, so an administrator deleting his records for him (or to frame him) can't be ruled out without the database's own audit trail.

## Part 5 — Holidays

Your baseline/expectation and what the bot found:

**Expectation:** Because the company is closed on these four holidays, I expected far fewer logins than on a normal workday. My baseline is the average number of login attempts on the same weekday across every non-holiday week in the log: 8,094.82 for a Monday (28 Mondays) and 8,003.69 for a Thursday (29 Thursdays). The other holidays are left out of the baseline so they don't pull the average down.

**What the bot found:**

| Holiday | Attempts | Successful | Same-weekday average | % of average |
|---|---|---|---|---|
| Memorial Day (Mon 5/30) | 164 | 134 | 8,094.82 | 2.03% |
| Independence Day (Mon 7/4) | 8,533 | 75 | 8,094.82 | 105.41% |
| Labor Day (Mon 9/5) | 169 | 139 | 8,094.82 | 2.09% |
| Thanksgiving (Thu 11/24) | 180 | 139 | 8,003.69 | 2.25% |

Memorial Day, Labor Day and Thanksgiving each had only about 2% of a normal day's attempts, which is what a closed office should look like. A small number of employees (114–124) still logged in.

Independence Day looks normal by attempt count but is not. 8,444 of its 8,533 attempts were failed logins on one account, EJeanneau51, all from North Korea (Pyongyang), from 112 different IP addresses, between 4:00 and 7:00 a.m. None of them succeeded, and North Korea appears nowhere else in the log. This is a password-guessing attack timed for a holiday morning when no one would be watching. Without it, July 4 had 89 attempts (75 successful), in line with the other holidays. Measured by successful logins, all four holidays were between 1% and 2% of normal.

Other points of importance:
- The July 4 attack is the reason EJeanneau51 ranks #2 on the failure-rate list (81.99%). Without that day the account's failure rate is 8.9% (186 of 2,081), below the company average of 19.85%.
- Memorial Day falls inside the window when log records were deleted (it has 1 missing LogEntry), so its count may be understated by one.
- The day after Thanksgiving (Fri 11/25) had 7,722 attempts, close to a normal Friday (about 8,022), so the company appears to have been open that day.

The agent's take:
- Agent's answer (written by Claude in Claude Code, based only on the holiday summary table): Independence Day (July 4) doesn't match the expectation. Memorial Day, Labor Day and Thanksgiving each had about 2% of a normal day's attempts, but July 4 had 8,533 attempts, 105% of a normal Monday. It is not a normal workday in disguise, though: only 75 attempts succeeded (about 1% of a normal Monday's successes, the same as the other holidays), 8,458 failed, and only 73 distinct users appear. That means a very small number of accounts produced thousands of failed logins on a day when almost no one was working, which looks like an automated password-guessing or credential-stuffing attack, or possibly a misconfigured script retrying a bad password. To find out why, I would break July 4's failures down by username (are they concentrated on one or a few accounts?), by country and IP address (do they come from places the company's employees never log in from?), and by hour (did they arrive in a burst outside business hours?). I would also check whether any attempt from the same source eventually succeeded, and whether the targeted account was locked out after repeated failures.
- Do you agree? Yes. The agent picked the right holiday and correctly saw that 105% of normal attempts with only 1% of normal successes means a flood of failures, not a normal workday. The breakdown it asked for confirmed its main explanation: 8,444 of the failures were on one account (EJeanneau51), all from North Korea, from 112 IP addresses, between 4:00 and 7:00 a.m., and none succeeded. That rules out its alternative idea of a misconfigured company script, because a company script wouldn't run from North Korea. Its follow-up questions were also the right ones; the next steps would be to confirm the account was locked out and to block the 175.45.176.x address range.

## Part 6 — Travel distance

Your threshold and what the bot flagged:

**Expectation:** Using only U.S. logins, I compared each username's consecutive logins (ordered by date and time) and expected an employee to be able to drive between one login location and the next. For each pair I computed the straight-line distance between the two locations, the hours between the two logins, and the implied travel speed (miles ÷ hours).

**Rule:** A pair is flagged when the two logins are **more than 100 miles apart** and the implied speed is **over 100 mph**. Driving averages well under 100 mph, so a faster pair means the person would have had to fly between logins. The 100-mile minimum is there because the latitude and longitude are approximate, and small location errors shouldn't trigger a flag.

**What the bot flagged:** Out of 1,281,988 consecutive U.S. pairs, **31 pairs were flagged, and 0 of them are on the same day.** All 31 belong to one user, **MPiddlesden66 (Marney Piddlesden)**, who switches between California and Illinois (about 1,760–1,790 miles apart) every few days. Each switch happens overnight, 8 to 18 hours apart (implied speeds of 100–219 mph), with the next login around 7:50 a.m. on the other side of the country. A single overnight flight like that is possible, but doing it 31 times in seven months is not believable. Two people sharing one account, or a VPN that switches locations, is a more likely explanation.

**How I chose the threshold:**

| Rule (with the 100-mile minimum) | Pairs flagged | What they are |
|---|---|---|
| Over 500 mph (faster than a jet) | 0 | No pair is physically impossible |
| **Over 100 mph (my rule)** | **31** | Only MPiddlesden66 |
| Over 50 mph | 73 | Adds about 42 pairs from 5 users that are mostly bad location data |

A 500 mph rule would say everything is fine and miss the MPiddlesden66 pattern. A 50 mph rule mostly picks up location errors: 20,814 U.S. logins sit at the round-number point (38.0, −97.0), which looks like an IP-geolocation default rather than a real place, and creates fake ~492-mile jumps. 100 mph is the level that separates "couldn't have driven" from data noise.

The agent's take:
- Agent's answer (written by Claude in Claude Code, based on the bot's distance flags and threshold table): The 100 mph rule is reasonable: it flags trips that couldn't have been driven while ignoring short hops caused by approximate coordinates, and the threshold table shows why stricter or looser rules are worse. No single flagged pair is impossible, since a red-eye flight between California and Illinois can be done overnight. What matters is the pattern: one user, MPiddlesden66, making 31 cross-country switches in seven months, always overnight, always with a first login around 7:50 a.m. in the new location. That is far more consistent with two people using the same credentials, one in California and one in Illinois, or with a VPN that sometimes exits in California, than with real travel. I would check whether the California IP addresses (such as the 173.230.116.x range) belong to a VPN or hosting provider, whether the two locations ever overlap on the same day, whether the employee's travel or expense records show trips to California, and whether the account has multi-factor authentication.
- Do you agree? Yes. The agent agrees that the threshold is defensible and, like me, treats the pattern rather than any single pair as the red flag. Its idea of checking who owns the California IP addresses is a good one I hadn't included: if they belong to a VPN provider, the explanation is innocent; if they are residential addresses, account sharing becomes much more likely. I'd add that the same-day count of 0 fits both explanations, so the IP ownership and travel records are what would actually decide it.

## Part 7 — What we found on our own

**What I looked for:** I checked eleven things not covered in Parts 1–6: logins at odd hours (midnight–5 a.m.), successful logins from outside the U.S., long streaks of failures, days when a person's volume was far above their own normal, IP addresses shared by many users, IP addresses with unusually high failure rates (password spraying), sudden shifts in a person's working hours, sudden jumps in a person's monthly failure rate, the (38.0, −97.0) "Kansas" location point, whether any IP address used in the two attacks (the "Admin" account and the July 4 North Korea attack) ever appears in another login, and how failed and successful logins relate to each other. I added the last two to `bot.py` as the Part 7 check.

**What I found:** Nothing new that looks like a real problem. None of the 430 attack IP addresses ever appears in any other login (0 rows, 0 successes), so neither attack got in, and no login from outside the U.S. ever succeeded. Failed-then-successful logins look like ordinary mistyped passwords: 187,981 failures were immediately followed by a success, usually from the same IP address (95.51% of the time) and quickly (median 20 seconds, 90th percentile 34 seconds), and there were 0 successes from a different IP within 60 seconds of a failure, which is what stolen credentials being used from somewhere else would look like. The other checks also had innocent explanations: the most-shared IP addresses are each used by 274 employees, which fits office or internet-provider addresses; nobody logs in between midnight and 4 a.m. except the July 4 attackers; and no IP or person shows a sudden change in failure rate or working hours. One oddity is that the retries are spread evenly between about 5 and 35 seconds and stop sharply at 35, as the chart shows. Real people would produce a long tail of slower retries, so this looks like a feature of how the log (or the login system's retry) works, not a security problem.

**Worth escalating?** Not on its own. These checks mainly confirm that the two known attacks failed and that retry behavior is normal. The issues worth escalating are the ones already found in Parts 3–6.

**One additional check:** Compare the IP addresses of successful logins against the company's list of office and VPN addresses, and check whether accounts use multi-factor authentication. That would confirm that the shared IPs are the company's own and would show whether a stolen password alone is enough to log in.
