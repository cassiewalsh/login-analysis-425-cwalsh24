# Findings and Interpretation

**Course/NetID:** [fill in, e.g. "ACC 625, jsmith22"]

This file is entirely yours — `bot.py` never reads or writes it. `FACTS.md`, the CSVs, and the charts are the computed half of this lab; this file is the judgment half. Replace every bracketed placeholder below with your actual answer. A few sentences per item is normally enough.

## Part 2 — Logins by day of week

[Does the day-of-week pattern make sense? Does the chart make anything easier to see than the numbers alone?]

## Part 3 — The failure-rate list

[What did you notice at the very top of the username failure-rate ranking, and why is it suspicious?]

**Post-termination logins:** There were 4,595 login attempts, 3,413 of them successful, made one or more days after the employee's termination date, from 5 former employees. Most came from Kameko Mathwen (3,255 attempts), who was terminated on 2013-09-14 but logged in from May through November 2022. The other four (Bancroft Aldington, Dennie Olech, Hugues MacMenamin and Richard Giannoni) were terminated between late September and late November 2022 and kept logging in through the end of the log.

**Inactive accounts (30+ days, not terminated):** Two current employees had not logged in for 30 or more days as of December 1, 2022: AFilon70 (last login 2022-08-16, 107 days) and EJeanneau51 (last login 2022-10-17, 45 days).

**Non-employee logins:** There were 1,277 login attempts from usernames not in the employee file, all from the single username "Admin." None succeeded and all 1,277 failed. The failures came from 42 countries, led by China (220), Canada (168), Germany (159) and the United Kingdom (96).

## Part 4 — Who deleted the records

Your candidate and one-sentence reasoning:

[Your answer and reasoning.]

The agent's take:
- Agent's answer: [paste it]
- Do you agree? [yes/no, and why or why not]

## Part 5 — Holidays

Your baseline/expectation and what the bot found:

[What did you expect, and what did the bot compute?]

The agent's take:
- Agent's answer: [paste it]
- Do you agree? [yes/no, and why or why not]

## Part 6 — Travel distance

Your threshold and what the bot flagged:

[What threshold or rule did you use, and how many pairs did it flag?]

The agent's take:
- Agent's answer: [paste it]
- Do you agree? [yes/no, and why or why not]

## Part 7 — What we found on our own

[What did you look for? What (if anything) did you find? Do you think it's worth escalating? What's one additional check that would help you decide?]
