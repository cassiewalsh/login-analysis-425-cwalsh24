"""bot.py: IST/course 425 bot."""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts to files; no display needed
import matplotlib.pyplot as plt

COURSE = "425"
NETID = "cwalsh24"

LOGIN_PATH = "data/login_log.csv.gz"
EMPLOYEE_PATH = "data/employee_data.csv"
FACTS_PATH = "FACTS.md"
DOW_CHART = "logins_by_day_of_week.png"
DOW_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
EMPLOYEE_LOGINS_PATH = "employee_logins.csv"
FAIL_CHART = "failure_rates_top15.png"
EMPLOYEE_COLOR = "#257de0"      # blue
NON_EMPLOYEE_COLOR = "#f47230"  # orange: the highlight


def plot_failure_rates(top_fail):
    """Bar chart of the top failure rates; returns how many null rates were skipped."""
    # Null rates can't be drawn; leave them out rather than draw them as 0
    data = top_fail.dropna(subset=["FailureRate"]).iloc[::-1]  # highest on top
    skipped = len(top_fail) - len(data)
    colors = [EMPLOYEE_COLOR if e else NON_EMPLOYEE_COLOR
              for e in data["IsEmployee"]]

    fig, ax = plt.subplots(figsize=(8, 0.4 * len(data) + 1.5))
    ax.barh(data["UserName"], data["FailureRate"], color=colors,
            height=0.7, edgecolor="white", linewidth=2)
    for y, r in enumerate(data.itertuples(index=False)):
        ax.text(r.FailureRate + 1, y,
                f"{r.FailureRate:.2f}% ({r.FailedLogins}/{r.KnownOutcome})",
                va="center", fontsize=8, color="#191919")

    ax.set_xlim(0, 115)  # room for labels past 100%
    ax.set_xticks(range(0, 101, 20))
    ax.set_xlabel("Failure rate (%)", color="#666666")
    ax.set_title("Top 15 usernames by login failure rate", loc="left")
    ax.grid(axis="x", color="#e5e5e5")
    ax.set_axisbelow(True)
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    ax.legend(handles=[
        plt.Rectangle((0, 0), 1, 1, color=NON_EMPLOYEE_COLOR, label="Not an employee"),
        plt.Rectangle((0, 0), 1, 1, color=EMPLOYEE_COLOR, label="Employee"),
    ], loc="lower right", frameon=False, fontsize=8)
    plt.tight_layout()
    plt.savefig(FAIL_CHART, dpi=150)
    plt.close()
    return skipped


def build_employee_logins(logins, employees):
    """One row per employee: successful and failed login counts."""
    status = logins["LoginSuccess"].str.strip().str.lower()

    # Count per user first, then join, so login rows can't be duplicated
    counts = (pd.DataFrame({"UserName": logins["UserName"], "status": status})
              .dropna(subset=["status"])  # unknown outcome is neither
              .assign(SuccessfulLogins=lambda d: d["status"] == "success",
                      FailedLogins=lambda d: d["status"] == "failure")
              .groupby("UserName")[["SuccessfulLogins", "FailedLogins"]]
              .sum())

    # Left join: keep every employee, even those with no logins
    result = employees.merge(counts, on="UserName", how="left")

    # Real 0 counts: no matching attempts means zero logins, not unknown
    for col in ["SuccessfulLogins", "FailedLogins"]:
        result[col] = result[col].fillna(0).astype(int)

    # Name stays null if both parts are missing; never "nan nan"
    result["EmployeeName"] = (result[["FirstName", "LastName"]]
                              .apply(lambda r: " ".join(r.dropna()) or None,
                                     axis=1))

    result = (result[["UserName", "EmployeeName",
                      "SuccessfulLogins", "FailedLogins"]]
              .sort_values(["SuccessfulLogins", "UserName"],
                           ascending=[False, True]))
    result.to_csv(EMPLOYEE_LOGINS_PATH, index=False)
    return len(result)


def top_failure_rates(logins, employees, n=15):
    """Failure rate for every username in the log, employee or not."""
    df = pd.DataFrame({
        "UserName": logins["UserName"],
        "status": logins["LoginSuccess"].str.strip().str.lower(),
    }).dropna(subset=["UserName"])  # a blank username isn't a username

    g = df.groupby("UserName")["status"]
    rates = pd.DataFrame({
        "TotalAttempts": g.size(),       # every attempt
        "KnownOutcome": g.count(),       # attempts with a non-null outcome
        "FailedLogins": g.apply(lambda s: (s == "failure").sum()),
    })
    # Null is not zero: rate uses only known outcomes; all-null -> rate is null
    rates["FailureRate"] = (rates["FailedLogins"]
                            / rates["KnownOutcome"].where(rates["KnownOutcome"] > 0)
                            * 100).round(2)
    rates["IsEmployee"] = rates.index.isin(employees["UserName"])

    rates = (rates.reset_index()
             .sort_values(["FailureRate", "TotalAttempts", "UserName"],
                          ascending=[False, False, True], na_position="last"))
    return rates.head(n)


POST_TERM_PATH = "post_termination_logins.csv"
INACTIVE_PATH = "inactive_accounts.csv"
AS_OF = pd.Timestamp("2022-12-01")


def full_name(df):
    """First + last name; stays null if both parts are missing."""
    name = (df["FirstName"].fillna("") + " " + df["LastName"].fillna("")).str.strip()
    return name.where(name != "")


def post_termination_logins(logins, employees):
    """Every login 1+ day after the employee's EndDate."""
    terminated = employees.dropna(subset=["EndDate"])  # blank EndDate never compared
    m = logins.merge(terminated, on="UserName", how="inner")
    m = m[(m["Date"] - m["EndDate"]).dt.days >= 1].copy()
    m["EmployeeName"] = full_name(m)
    out = (m.rename(columns={"Date": "LoginDate"})
           [["LogEntry", "EmployeeName", "EndDate", "LoginDate", "LoginSuccess",
             "UserName"]]
           .sort_values("LogEntry"))
    out.drop(columns="UserName").to_csv(POST_TERM_PATH, index=False,
                                        date_format="%Y-%m-%d")
    return out


def inactive_accounts(logins, employees):
    """Not-terminated employees with 1+ login whose last attempt is 30+ days before AS_OF."""
    active = employees[employees["EndDate"].isna()]
    last = (logins.dropna(subset=["Date"])
            .groupby("UserName")["Date"].max().rename("LastLoginDate"))
    out = active[["UserName"]].merge(last, left_on="UserName",
                                     right_index=True, how="inner")
    out["TimeToLogin"] = (AS_OF - out["LastLoginDate"]).dt.days
    out = (out[out["TimeToLogin"] >= 30]
           .sort_values(["TimeToLogin", "UserName"], ascending=[False, True]))
    out.to_csv(INACTIVE_PATH, index=False, date_format="%Y-%m-%d")
    return out


def non_employee_attempts(logins, employees):
    """Attempts whose username isn't in the employee file."""
    ne = logins[~logins["UserName"].isin(employees["UserName"])]
    status = ne["LoginSuccess"].str.strip().str.lower()
    by_country = (ne.loc[status == "failure", "Country"]
                  .fillna("(null)")  # a label for missing country, not a 0
                  .value_counts())
    return {
        "total": len(ne),
        "usernames": ne["UserName"].nunique(),
        "succeeded": (status == "success").sum(),
        "failed": (status == "failure").sum(),
        "unknown": status.isna().sum(),
        "failures_by_country": by_country,
    }


MISSING_LOG_PATH = "missing_log_entries.csv"


def missing_log_entries(logins):
    """Every LogEntry number absent between the first and last entry."""
    ids = logins["LogEntry"].dropna().astype("int64")  # a blank ID is not ID 0
    expected = pd.RangeIndex(ids.min(), ids.max() + 1)
    missing = expected.difference(ids)  # already sorted ascending
    pd.DataFrame({"MissingLogEntry": missing}).to_csv(MISSING_LOG_PATH, index=False)
    return {
        "missing": len(missing),
        "first": ids.min(), "last": ids.max(),
        "blank_ids": logins["LogEntry"].isna().sum(),
        "duplicate_ids": ids.duplicated().sum(),
    }


HOLIDAYS = {
    "Memorial Day": "2022-05-30",
    "Independence Day": "2022-07-04",
    "Labor Day": "2022-09-05",
    "Thanksgiving": "2022-11-24",
}
HOLIDAY_PATH = "holiday_summary.csv"
HOLIDAY_CHART = "holiday_logins_vs_baseline.png"
ACTUAL_COLOR = "#257de0"    # blue: the holiday itself
BASELINE_COLOR = "#a3a3a3"  # neutral gray: the reference it's compared to


def holiday_summary(logins):
    """Each holiday vs. the same weekday on every non-holiday week in the log."""
    df = logins.dropna(subset=["Date"]).copy()
    status = df["LoginSuccess"].str.strip().str.lower()
    df["success"] = status == "success"
    df["failure"] = status == "failure"

    daily = df.groupby("Date").agg(
        LoginAttempts=("LogEntry", "size"),
        SuccessfulLogins=("success", "sum"),
        FailedLogins=("failure", "sum"),
        DistinctUsers=("UserName", "nunique"),
    )
    # A calendar day with no rows had zero attempts: a real count, not unknown
    daily = daily.reindex(pd.date_range(daily.index.min(), daily.index.max()),
                          fill_value=0)

    holiday_dates = pd.to_datetime(list(HOLIDAYS.values()))
    rows = []
    for name, date_str in HOLIDAYS.items():
        d = pd.Timestamp(date_str)
        day = daily.loc[d]
        same = daily[(daily.index.dayofweek == d.dayofweek)
                     & ~daily.index.isin(holiday_dates)]

        # Biggest single source of failures that day (ties broken by name)
        fails = df[(df["Date"] == d) & df["failure"]]
        top_user = top_n = top_country = None  # null if no failures
        if len(fails):
            counts = (fails.groupby("UserName").size().reset_index(name="n")
                      .sort_values(["n", "UserName"], ascending=[False, True]))
            top_user, top_n = counts.iloc[0]["UserName"], int(counts.iloc[0]["n"])
            countries = (fails[fails["UserName"] == top_user]
                         .groupby("Country").size().reset_index(name="n")
                         .sort_values(["n", "Country"], ascending=[False, True]))
            top_country = countries.iloc[0]["Country"] if len(countries) else None

        avg_att = same["LoginAttempts"].mean()
        avg_succ = same["SuccessfulLogins"].mean()
        rows.append({
            "Holiday": name,
            "Date": d.strftime("%Y-%m-%d"),
            "DayOfWeek": d.day_name(),
            "LoginAttempts": int(day["LoginAttempts"]),
            "SuccessfulLogins": int(day["SuccessfulLogins"]),
            "FailedLogins": int(day["FailedLogins"]),
            "DistinctUsers": int(day["DistinctUsers"]),
            "SameWeekdayDaysCompared": len(same),
            "SameWeekdayAvgAttempts": round(avg_att, 2),
            "SameWeekdayMinAttempts": int(same["LoginAttempts"].min()),
            "SameWeekdayAvgSuccessful": round(avg_succ, 2),
            "PctOfAvgAttempts": round(day["LoginAttempts"] / avg_att * 100, 2),
            "PctOfAvgSuccessful": round(day["SuccessfulLogins"] / avg_succ * 100, 2),
            "TopFailingUser": top_user,
            "TopFailingUserFailures": top_n,
            "TopFailingUserCountry": top_country,
        })

    summary = pd.DataFrame(rows)
    summary.to_csv(HOLIDAY_PATH, index=False)
    return summary


def plot_holidays(summary):
    """Grouped bars: each holiday's attempts next to its same-weekday average."""
    x = range(len(summary))
    w = 0.38
    fig, ax = plt.subplots(figsize=(8, 4.5))
    actual = ax.bar([i - w / 2 for i in x], summary["LoginAttempts"], w,
                    color=ACTUAL_COLOR, edgecolor="white", linewidth=2,
                    label="Holiday (actual)")
    base = ax.bar([i + w / 2 for i in x], summary["SameWeekdayAvgAttempts"], w,
                  color=BASELINE_COLOR, edgecolor="white", linewidth=2,
                  label="Same weekday, non-holiday average")
    for bars in (actual, base):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 120,
                    f"{b.get_height():,.0f}", ha="center", va="bottom",
                    fontsize=8, color="#191919")

    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{h}\n{d} ({dw[:3]})" for h, d, dw in
                        zip(summary["Holiday"], summary["Date"], summary["DayOfWeek"])],
                       fontsize=9)
    ax.set_ylabel("Login attempts", color="#666666")
    ax.set_title("Holiday login attempts vs. a normal day of the same weekday",
                 loc="left")
    ax.set_ylim(0, max(summary["LoginAttempts"].max(),
                       summary["SameWeekdayAvgAttempts"].max()) * 1.15)
    ax.yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
    ax.grid(axis="y", color="#e5e5e5")
    ax.set_axisbelow(True)
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="upper right",
              bbox_to_anchor=(1, 1.02))
    plt.tight_layout()
    plt.savefig(HOLIDAY_CHART, dpi=150, metadata={"Software": None})
    plt.close()


DISTANCE_PATH = "distance_flags.csv"
MAX_MPH = 100        # faster than this between logins means they'd have had to fly
MIN_MILES = 100      # ignore short hops: lat/long are approximate
EARTH_RADIUS_MI = 3958.8


def us_login_pairs(logins):
    """Each username's consecutive U.S. logins, with distance, hours and mph."""
    us = logins[logins["Country"] == "United States"].dropna(
        subset=["UserName", "Date", "LoginTime", "Latitude", "Longitude"]).copy()
    us["ts"] = pd.to_datetime(us["Date"].dt.strftime("%Y-%m-%d") + " " + us["LoginTime"],
                              format="%Y-%m-%d %H:%M:%S", errors="coerce")
    us = us.dropna(subset=["ts"]).sort_values(["UserName", "ts", "LogEntry"])

    cols = ["LogEntry", "ts", "State", "IPAddress", "Latitude", "Longitude"]
    prev = us.groupby("UserName")[cols].shift()
    prev.columns = ["Prev" + c for c in cols]
    pairs = pd.concat([us, prev], axis=1).dropna(subset=["PrevLogEntry"])

    lat1, lon1, lat2, lon2 = (np.radians(pairs[c]) for c in
                              ["PrevLatitude", "PrevLongitude", "Latitude", "Longitude"])
    a = (np.sin((lat2 - lat1) / 2) ** 2
         + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2)
    pairs["DistanceMiles"] = 2 * EARTH_RADIUS_MI * np.arcsin(np.sqrt(a))
    pairs["HoursBetween"] = (pairs["ts"] - pairs["Prevts"]).dt.total_seconds() / 3600
    # Same second + same place = 0 mph; same second + different place = infinite
    pairs["ImpliedMPH"] = np.where(
        pairs["HoursBetween"] > 0,
        pairs["DistanceMiles"] / pairs["HoursBetween"].where(pairs["HoursBetween"] > 0),
        np.where(pairs["DistanceMiles"] > 0, np.inf, 0.0))
    pairs["SameDay"] = pairs["ts"].dt.date == pairs["Prevts"].dt.date
    return pairs


def distance_flags(logins, employees):
    """Flag consecutive U.S. logins too far apart to have driven between."""
    pairs = us_login_pairs(logins)
    fast = (pairs["DistanceMiles"] > MIN_MILES)
    flags = pairs[fast & (pairs["ImpliedMPH"] > MAX_MPH)].copy()

    names = employees.set_index("UserName")
    flags["EmployeeName"] = full_name(names.reindex(flags["UserName"])).values
    out = pd.DataFrame({
        "UserName": flags["UserName"],
        "EmployeeName": flags["EmployeeName"],
        "PrevLogEntry": flags["PrevLogEntry"].astype("int64"),
        "PrevDate": flags["Prevts"].dt.strftime("%Y-%m-%d"),
        "PrevTime": flags["Prevts"].dt.strftime("%H:%M:%S"),
        "PrevState": flags["PrevState"],
        "PrevIPAddress": flags["PrevIPAddress"],
        "PrevLatitude": flags["PrevLatitude"],
        "PrevLongitude": flags["PrevLongitude"],
        "LogEntry": flags["LogEntry"],
        "Date": flags["ts"].dt.strftime("%Y-%m-%d"),
        "Time": flags["ts"].dt.strftime("%H:%M:%S"),
        "State": flags["State"],
        "IPAddress": flags["IPAddress"],
        "Latitude": flags["Latitude"],
        "Longitude": flags["Longitude"],
        "LoginSuccess": flags["LoginSuccess"],
        "DistanceMiles": flags["DistanceMiles"].round(1),
        "HoursBetween": flags["HoursBetween"].round(2),
        "ImpliedMPH": flags["ImpliedMPH"].round(1),
        "SameDay": flags["SameDay"],
    }).sort_values(["UserName", "PrevLogEntry"])
    out.to_csv(DISTANCE_PATH, index=False)

    # Sensitivity: what other thresholds would flag (for defending the choice)
    far = pairs[fast]
    sensitivity = {mph: int((far["ImpliedMPH"] > mph).sum()) for mph in (50, 100, 500)}

    us = logins[logins["Country"] == "United States"]
    default_point = int(((us["Latitude"] == 38.0) & (us["Longitude"] == -97.0)).sum())
    return out, len(pairs), sensitivity, default_point


RETRY_CHART = "failure_to_success_seconds.png"
RETRY_WINDOW = 60    # seconds shown on the chart
FAST_SWITCH = 60     # a success from a NEW IP this soon after a failure is suspicious


def retry_check(logins, employees):
    """Part 7: did the attacks ever get in, and do failure->success retries look normal?"""
    df = logins.dropna(subset=["UserName", "Date", "LoginTime"]).copy()
    df["ts"] = pd.to_datetime(df["Date"].dt.strftime("%Y-%m-%d") + " " + df["LoginTime"],
                              format="%Y-%m-%d %H:%M:%S", errors="coerce")
    df = df.dropna(subset=["ts"])
    status = df["LoginSuccess"].str.strip().str.lower()
    df["success"] = status == "success"
    df["failure"] = status == "failure"

    # Attack IPs: used by a non-employee username, or from a country where
    # no login ever succeeded
    non_emp = ~df["UserName"].isin(employees["UserName"])
    country_ok = df.groupby("Country")["success"].any()
    never_ok = df["Country"].map(country_ok).eq(False)
    attack_rows = non_emp | never_ok
    attack_ips = set(df.loc[attack_rows, "IPAddress"].dropna())
    reuse = df[~attack_rows & df["IPAddress"].isin(attack_ips)]

    # Every failure immediately followed by that user's next attempt succeeding
    df = df.sort_values(["UserName", "ts", "LogEntry"])
    g = df.groupby("UserName")
    df["prev_failure"] = g["failure"].shift()
    df["prev_ip"] = g["IPAddress"].shift()
    df["prev_ts"] = g["ts"].shift()
    fs = df[(df["prev_failure"] == True) & df["success"]].copy()  # noqa: E712
    fs["seconds"] = (fs["ts"] - fs["prev_ts"]).dt.total_seconds()
    fs["new_ip"] = fs["IPAddress"] != fs["prev_ip"]

    after_fail = df[df["prev_failure"] == True]  # noqa: E712
    result = {
        "attack_ips": len(attack_ips),
        "attack_ip_other_rows": len(reuse),
        "attack_ip_other_successes": int(reuse["success"].sum()),
        "fail_then_success": len(fs),
        "next_after_failure_success_pct": round(after_fail["success"].mean() * 100, 2),
        "median_seconds": fs["seconds"].median(),
        "p90_seconds": fs["seconds"].quantile(0.9),
        "same_ip_pct": round((~fs["new_ip"]).mean() * 100, 2),
        "new_ip_fast": int((fs["new_ip"] & (fs["seconds"] <= FAST_SWITCH)).sum()),
    }

    # Chart: what a normal failure -> success retry looks like
    secs = fs.loc[fs["seconds"] <= RETRY_WINDOW, "seconds"]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(secs, bins=range(0, RETRY_WINDOW + 5, 5), color="#257de0",
            edgecolor="white", linewidth=2)
    ax.set_ylim(0, ax.get_ylim()[1] * 1.12)
    ax.axvline(result["median_seconds"], color="#191919", linewidth=1, linestyle="--")
    ax.text(result["median_seconds"] + 0.8, ax.get_ylim()[1] * 0.95,
            f"median {result['median_seconds']:.0f} s", fontsize=8, color="#191919")
    ax.set_xticks(range(0, RETRY_WINDOW + 1, 5))
    ax.set_xlabel("Seconds between a failed login and the user's next (successful) attempt",
                  color="#666666")
    ax.set_ylabel("Failure → success pairs", color="#666666")
    ax.set_title("Normal retry behavior: same-IP retries succeed within about 35 seconds",
                 loc="left", fontsize=11)
    ax.yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
    ax.grid(axis="y", color="#e5e5e5")
    ax.set_axisbelow(True)
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    plt.tight_layout()
    plt.savefig(RETRY_CHART, dpi=150, metadata={"Software": None})
    plt.close()
    result["shown_in_chart"] = len(secs)
    return result


def write_facts():
    logins = pd.read_csv(LOGIN_PATH)
    employees = pd.read_csv(EMPLOYEE_PATH)

    # Null is not zero: bad/blank dates become NaT (null), never 0
    logins["Date"] = pd.to_datetime(logins["Date"], format="%Y-%m-%d",
                                    errors="coerce")
    missing_date = logins["Date"].isna().sum()

    # a. Total login attempts
    total = len(logins)

    # b. Percentage of attempts that failed (only attempts with a known outcome)
    status = logins["LoginSuccess"].str.strip().str.lower()
    known = status.dropna()
    pct_failed = round((known == "failure").mean() * 100, 2)
    missing_outcome = status.isna().sum()

    # c. Attempts by day of week, plus chart
    by_dow = (logins["Date"].dt.day_name()
              .value_counts()
              .reindex(DOW_ORDER, fill_value=0))
    ax = by_dow.plot(kind="bar", color="steelblue")
    ax.set_title("Login attempts by day of week")
    ax.set_xlabel("")
    ax.set_ylabel("Login attempts")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(DOW_CHART, dpi=150)
    plt.close()

    # d. Avg attempts per employee per day they were actually active
    emp_logins = logins[logins["UserName"].isin(employees["UserName"])]
    active_days = emp_logins.groupby(["UserName", "Date"]).size()
    avg_per_active_day = round(active_days.mean(), 2)

    # Employee login summary (written to employee_logins.csv)
    employee_rows = build_employee_logins(logins, employees)

    # Top 15 usernames by failure rate (employees and non-employees)
    top_fail = top_failure_rates(logins, employees, n=15)
    fail_cols = ["UserName", "IsEmployee", "TotalAttempts",
                 "FailedLogins", "FailureRate"]
    print("\nTop 15 usernames by failure rate:")
    print(top_fail[fail_cols].to_string(index=False))
    fail_chart_skipped = plot_failure_rates(top_fail)

    # Employee dates are M/D/YYYY; unparseable or blank -> NaT (null), never 0
    emp = employees.copy()
    for col in ["StartDate", "EndDate"]:
        emp[col] = pd.to_datetime(emp[col], format="%m/%d/%Y", errors="coerce")

    post_term = post_termination_logins(logins, emp)
    inactive = inactive_accounts(logins, emp)
    non_emp = non_employee_attempts(logins, emp)
    gaps = missing_log_entries(logins)
    holidays = holiday_summary(logins)
    plot_holidays(holidays)
    dist, n_pairs, sensitivity, default_point = distance_flags(logins, emp)
    retry = retry_check(logins, emp)

    # Data quality on the employee file
    end_before_start = emp[emp["EndDate"] < emp["StartDate"]]
    overlap = sorted(set(end_before_start["UserName"])
                     & set(post_term["UserName"]))
    blank_start = emp[emp["StartDate"].isna()]

    with open(FACTS_PATH, "w") as f:
        f.write(f"# Facts (course {COURSE}, {NETID})\n\n")
        f.write(f"- **a. Total login attempts:** {total:,}\n")
        f.write(f"- **b. Failed logins:** {pct_failed:.2f}%\n")
        f.write("- **c. Login attempts by day of week:**\n\n")
        f.write("| Day | Attempts |\n|---|---|\n")
        for day, n in by_dow.items():
            f.write(f"| {day} | {n:,} |\n")
        f.write(f"\n![Login attempts by day of week]({DOW_CHART})\n\n")
        f.write("- **d. Avg login attempts per employee per active day:** "
                f"{avg_per_active_day:.2f}\n")
        f.write("- **Employee login summary "
                f"({EMPLOYEE_LOGINS_PATH}):** {employee_rows:,} rows\n")
        f.write("- **Top 15 usernames by failure rate** "
                "(failed ÷ attempts with a known outcome; blank = null):\n\n")
        f.write("| UserName | IsEmployee | TotalAttempts | FailedLogins "
                "| FailureRate (%) |\n|---|---|---|---|---|\n")
        for r in top_fail.itertuples(index=False):
            rate = "" if pd.isna(r.FailureRate) else f"{r.FailureRate:.2f}"
            f.write(f"| {r.UserName} | {'Yes' if r.IsEmployee else 'No'} "
                    f"| {r.TotalAttempts:,} | {r.FailedLogins:,} | {rate} |\n")
        caption = "Top 15 usernames by failure rate"
        if fail_chart_skipped:
            caption += (f" ({fail_chart_skipped} with a null rate not shown)")
        f.write(f"\n![{caption}]({FAIL_CHART})\n\n")

        f.write("- **Logins 1+ day after termination "
                f"({POST_TERM_PATH}):** {len(post_term):,} rows from "
                f"{post_term['UserName'].nunique():,} employees\n")
        f.write("- **Not-terminated employees with no login for 30+ days as of "
                f"{AS_OF:%Y-%m-%d} ({INACTIVE_PATH}):** {len(inactive):,} rows\n")
        f.write("- **Attempts from usernames not in the employee file:** "
                f"{non_emp['total']:,} attempts from {non_emp['usernames']:,} "
                f"username(s); {non_emp['succeeded']:,} succeeded, "
                f"{non_emp['failed']:,} failed")
        if non_emp["unknown"]:
            f.write(f", {non_emp['unknown']:,} with no outcome (null)")
        f.write("\n\n| Country | Failed attempts |\n|---|---|\n")
        for country, n in non_emp["failures_by_country"].items():
            f.write(f"| {country} | {n:,} |\n")

        f.write(f"\n- **Missing LogEntry numbers ({MISSING_LOG_PATH}):** "
                f"{gaps['missing']:,} (expected every number from "
                f"{gaps['first']:,} to {gaps['last']:,})\n")

        f.write(f"- **Holiday logins ({HOLIDAY_PATH}):** expectation = the "
                "average for the same weekday across every non-holiday week in "
                "the log (the other holidays are excluded from the baseline)\n\n")
        f.write("| Holiday | Date | Attempts | Successful | Same-weekday avg "
                "attempts | % of avg | Top failing user (failures, country) |\n"
                "|---|---|---|---|---|---|---|\n")
        for r in holidays.itertuples(index=False):
            top = ("" if r.TopFailingUser is None else
                   f"{r.TopFailingUser} ({r.TopFailingUserFailures:,}, "
                   f"{r.TopFailingUserCountry})")
            f.write(f"| {r.Holiday} | {r.Date} ({r.DayOfWeek[:3]}) "
                    f"| {r.LoginAttempts:,} | {r.SuccessfulLogins:,} "
                    f"| {r.SameWeekdayAvgAttempts:,.2f} "
                    f"| {r.PctOfAvgAttempts:.2f}% | {top} |\n")
        f.write(f"\n![Holiday login attempts vs. same-weekday average]"
                f"({HOLIDAY_CHART})\n")

        f.write(f"\n- **Travel distance flags ({DISTANCE_PATH}):** "
                f"{len(dist):,} pairs flagged ({dist['UserName'].nunique():,} "
                f"user(s)); {int(dist['SameDay'].sum()):,} on the same day\n")
        f.write(f"  - Rule: consecutive U.S. logins by the same username are "
                f"flagged when they are more than {MIN_MILES} miles apart and the "
                f"implied speed is over {MAX_MPH} mph (too fast to have driven). "
                f"{n_pairs:,} consecutive pairs checked.\n")
        f.write("  - Other thresholds (same 100-mile minimum): "
                + ", ".join(f"over {m} mph = {n:,} pairs"
                            for m, n in sensitivity.items()) + "\n")

        f.write("\n- **Part 7: did the attacks get in, and do retries look normal?**\n")
        f.write(f"  - Attack IPs (used by a non-employee username, or from a country "
                f"where no login ever succeeded): {retry['attack_ips']:,}. Other "
                f"logins from those IPs: {retry['attack_ip_other_rows']:,} "
                f"({retry['attack_ip_other_successes']:,} successful)\n")
        f.write(f"  - Failures immediately followed by a success for the same user: "
                f"{retry['fail_then_success']:,}. After any failure, the next attempt "
                f"succeeds {retry['next_after_failure_success_pct']:.2f}% of the time\n")
        f.write(f"  - Seconds from failure to that success: median "
                f"{retry['median_seconds']:,.0f}, 90th percentile "
                f"{retry['p90_seconds']:,.0f}; same IP as the failure "
                f"{retry['same_ip_pct']:.2f}% of the time\n")
        f.write(f"  - Successes from a different IP within {FAST_SWITCH} seconds of a "
                f"failure: {retry['new_ip_fast']:,}\n")
        f.write(f"\n![Seconds between a failed login and the next successful attempt "
                f"(first {RETRY_WINDOW} s; {retry['shown_in_chart']:,} pairs)]"
                f"({RETRY_CHART})\n")

        f.write("\n## Data quality\n\n")
        f.write(f"- Blank LogEntry values: {gaps['blank_ids']:,}\n")
        f.write(f"- Duplicate LogEntry values: {gaps['duplicate_ids']:,}\n")
        f.write("- U.S. logins at the round-number point (38.0, -97.0), likely "
                f"an IP-geolocation default rather than a real location: "
                f"{default_point:,}\n")
        f.write("- Attempts with no LoginSuccess value (excluded from b): "
                f"{missing_outcome:,}\n")
        f.write("- Attempts with missing/invalid Date (excluded from c and d): "
                f"{missing_date:,}\n")
        f.write("- Employees whose EndDate is before their StartDate: "
                f"{len(end_before_start):,}")
        if len(end_before_start):
            f.write(f" ({', '.join(sorted(end_before_start['UserName']))})")
        f.write("\n  - Of those, appearing in the post-termination list: "
                f"{len(overlap):,}")
        if overlap:
            f.write(f" ({', '.join(overlap)})")
        f.write("\n- Employees with a blank StartDate (kept null): "
                f"{len(blank_start):,}")
        if len(blank_start):
            f.write(f" ({', '.join(sorted(blank_start['UserName']))})")
        f.write("\n")


def main():
    print(f"Bot starting for course {COURSE}, NetID {NETID}")
    write_facts()
    print(f"Wrote {FACTS_PATH} and {DOW_CHART}")


if __name__ == "__main__":
    main()
