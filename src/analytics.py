from db import connect, run_query

# order to run them in, with a title for the printout
QUERIES = [
    ("Monthly average temperature", "monthly_avg_temp"),
    ("Top 10 rainiest days", "rainiest_days"),
    ("Hourly temperature pattern", "hourly_pattern"),
    ("Hottest vs coldest day", "hottest_coldest"),
    ("Weekend vs weekday", "weekend_vs_weekday"),
]


def main():
    con = connect()
    for title, name in QUERIES:
        df = run_query(con, name)
        print(f"\n=== {title} ===")
        print(df.to_string(index=False))


if __name__ == "__main__":
    main()
