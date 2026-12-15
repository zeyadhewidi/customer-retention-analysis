"""Olist customer retention analysis.

Downloads the public Olist CSVs if they are missing, loads them into DuckDB,
runs queries.sql, computes the metrics in pandas and writes the four charts and
a summary table into outputs/.

    python analysis.py

The question: why do only 3 in 100 customers place a second delivered order?

Two definitions do most of the work here.

Repeat timing is measured from the day the first order was DELIVERED to the day
the second order was PLACED, not from the order date. Measured from the order
date the median is 29 days; from delivery it is 18. Delivery is the only
anchor a message can be planned around, and it is also what shows that 38.8% of
customers who come back had already ordered again before the first parcel
arrived.

The 90-day rate is measured only on customers whose first delivery is at least
90 days before the end of the data, so every customer in the denominator had
the same chance to return. The raw rate cannot be compared month to month: a
customer who first ordered last week has had no time to come back.
"""
import csv
import re
import urllib.request
from pathlib import Path

import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).parent
DATA = ROOT / "data"
RAW = DATA / "raw"
OUT = ROOT / "outputs"
CHARTS = ROOT / "charts"
BASE = "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets"

# name -> number of data rows in the published dataset. Checked after download,
# because a half-finished download is silent otherwise.
FILES = {
    "olist_orders_dataset.csv": 99441,
    "olist_customers_dataset.csv": 99441,
    "olist_order_items_dataset.csv": 112650,
    "olist_order_reviews_dataset.csv": 99224,
    "olist_products_dataset.csv": 32951,
    "product_category_name_translation.csv": 71,
}

BLUE = "#1f6feb"
RED = "#cf222e"


def count_rows(path):
    # csv.reader, not a line count: review comments contain line breaks inside
    # quoted fields, so counting lines reports 104,719 rows for a 99,224-row
    # file and the check would fail on a file that is actually complete.
    with path.open("r", encoding="utf-8", newline="") as fh:
        return sum(1 for _ in csv.reader(fh)) - 1


def download():
    RAW.mkdir(parents=True, exist_ok=True)
    for name, expected in FILES.items():
        path = RAW / name
        if not path.exists():
            print(f"downloading {name}")
            urllib.request.urlretrieve(f"{BASE}/{name}", path)
        got = count_rows(path)
        if got != expected:
            raise SystemExit(f"{name}: {got} rows, expected {expected}")


# table -> (file, {column: type}). Explicit types instead of letting read_csv
# guess: a guessed type turns a timestamp into a string and fails two steps
# later with an error that points at the wrong line.
TABLES = {
    "raw_orders": ("olist_orders_dataset.csv", {
        "order_id": "VARCHAR", "customer_id": "VARCHAR", "order_status": "VARCHAR",
        "order_purchase_timestamp": "TIMESTAMP", "order_approved_at": "TIMESTAMP",
        "order_delivered_carrier_date": "TIMESTAMP",
        "order_delivered_customer_date": "TIMESTAMP",
        "order_estimated_delivery_date": "TIMESTAMP"}),
    "raw_customers": ("olist_customers_dataset.csv", {
        "customer_id": "VARCHAR", "customer_unique_id": "VARCHAR",
        "customer_zip_code_prefix": "VARCHAR", "customer_city": "VARCHAR",
        "customer_state": "VARCHAR"}),
    "raw_items": ("olist_order_items_dataset.csv", {
        "order_id": "VARCHAR", "order_item_id": "INTEGER", "product_id": "VARCHAR",
        "seller_id": "VARCHAR", "shipping_limit_date": "TIMESTAMP",
        "price": "DOUBLE", "freight_value": "DOUBLE"}),
    "raw_reviews": ("olist_order_reviews_dataset.csv", {
        "review_id": "VARCHAR", "order_id": "VARCHAR", "review_score": "INTEGER",
        "review_comment_title": "VARCHAR", "review_comment_message": "VARCHAR",
        "review_creation_date": "TIMESTAMP", "review_answer_timestamp": "TIMESTAMP"}),
    "raw_products": ("olist_products_dataset.csv", {
        "product_id": "VARCHAR", "product_category_name": "VARCHAR",
        "product_name_lenght": "INTEGER", "product_description_lenght": "INTEGER",
        "product_photos_qty": "INTEGER", "product_weight_g": "DOUBLE",
        "product_length_cm": "DOUBLE", "product_height_cm": "DOUBLE",
        "product_width_cm": "DOUBLE"}),
    "raw_category_translation": ("product_category_name_translation.csv", {
        "product_category_name": "VARCHAR",
        "product_category_name_english": "VARCHAR"}),
}

# The build, in order. Each entry is one table the queries depend on.
BUILD = [
    # delivered orders only: an order that never arrived cannot be a repeat
    # purchase, and a cancelled one was never a purchase at all
    ("orders_clean", """
        SELECT o.order_id, o.customer_id, c.customer_unique_id,
               o.order_purchase_timestamp AS purchased_at,
               o.order_delivered_customer_date AS delivered_at,
               o.order_estimated_delivery_date AS promised_at,
               date_diff('day', o.order_estimated_delivery_date::DATE,
                         o.order_delivered_customer_date::DATE) > 0 AS late,
               date_diff('day', o.order_purchase_timestamp,
                         o.order_delivered_customer_date) AS delivery_days
        FROM raw_orders o
        JOIN raw_customers c USING (customer_id)
        WHERE o.order_status = 'delivered'
          AND o.order_delivered_customer_date IS NOT NULL
    """),
    # one category per order: the most expensive item decides, because an
    # order of one laptop and one cable is an electronics order
    ("items_cat", """
        SELECT order_id, category, goods_value FROM (
            SELECT i.order_id,
                   coalesce(t.product_category_name_english, p.product_category_name, 'unknown') AS category,
                   sum(i.price) OVER (PARTITION BY i.order_id) AS goods_value,
                   row_number() OVER (PARTITION BY i.order_id
                                      ORDER BY i.price DESC, i.product_id) AS rn
            FROM raw_items i
            LEFT JOIN raw_products p USING (product_id)
            LEFT JOIN raw_category_translation t USING (product_category_name)
        ) WHERE rn = 1
    """),
    # 547 orders carry more than one review row. Keep the customer's last word
    # (latest answer timestamp) rather than the first, so a customer who
    # changed their score is counted by what they ended up saying.
    ("reviews_clean", """
        SELECT order_id, review_score FROM (
            SELECT order_id, review_score,
                   row_number() OVER (PARTITION BY order_id
                                      ORDER BY review_answer_timestamp DESC) rn
            FROM raw_reviews
        ) WHERE rn = 1
    """),
    # one row per customer: first order, its delivery, the second order, and
    # the gap between first delivery and second order
    ("customers_seq", """
        WITH base AS (
            SELECT customer_unique_id, order_id, purchased_at, delivered_at, late,
                   row_number() OVER (PARTITION BY customer_unique_id
                                      ORDER BY purchased_at, order_id) AS rn,
                   count(*) OVER (PARTITION BY customer_unique_id) AS n_orders
            FROM orders_clean
        ),
        seq AS (
            SELECT customer_unique_id,
                   max(n_orders) AS n_orders,
                   max(CASE WHEN rn = 1 THEN order_id END) AS first_order_id,
                   max(CASE WHEN rn = 1 THEN purchased_at END) AS first_order_at,
                   max(CASE WHEN rn = 1 THEN delivered_at END) AS first_delivered_at,
                   max(CASE WHEN rn = 1 THEN late END) AS first_late,
                   max(CASE WHEN rn = 2 THEN order_id END) AS second_order_id,
                   max(CASE WHEN rn = 2 THEN purchased_at END) AS second_order_at,
                   CASE WHEN max(CASE WHEN rn = 2 THEN purchased_at END) IS NULL THEN NULL
                        ELSE date_diff('day', max(CASE WHEN rn = 1 THEN delivered_at END),
                                       max(CASE WHEN rn = 2 THEN purchased_at END)) END AS gap_days
            FROM base GROUP BY 1
        ),
        value AS (
            SELECT customer_unique_id,
                   sum(goods_value) AS goods_value,
                   max(CASE WHEN rn = 1 THEN goods_value END) AS first_order_value,
                   avg(CASE WHEN rn >= 2 THEN goods_value END) AS later_order_value
            FROM (SELECT o.customer_unique_id, o.order_id, i.goods_value,
                         row_number() OVER (PARTITION BY o.customer_unique_id
                                            ORDER BY o.purchased_at, o.order_id) AS rn
                  FROM orders_clean o JOIN items_cat i USING (order_id)) t
            GROUP BY 1
        )
        SELECT s.customer_unique_id, s.n_orders,
               s.first_order_id, s.first_order_at, s.first_delivered_at, s.first_late,
               s.second_order_id, s.second_order_at, s.gap_days,
               r.review_score AS first_review,
               c1.category AS first_category,
               c2.category AS second_category,
               v.goods_value, v.first_order_value, v.later_order_value
        FROM seq s
        LEFT JOIN reviews_clean r ON r.order_id = s.first_order_id
        LEFT JOIN items_cat c1 ON c1.order_id = s.first_order_id
        LEFT JOIN items_cat c2 ON c2.order_id = s.second_order_id
        LEFT JOIN value v USING (customer_unique_id)
    """),
]


def build(con):
    for table, (file, columns) in TABLES.items():
        cols = ", ".join(f"'{k}': '{v}'" for k, v in columns.items())
        con.execute(f"CREATE OR REPLACE TABLE {table} AS "
                    f"SELECT * FROM read_csv('{RAW / file}', header=true, columns={{{cols}}})")
    for name, sql in BUILD:
        con.execute(f"CREATE OR REPLACE TABLE {name} AS {sql}")


def run_queries(con):
    """Split queries.sql on the -- name: lines and run each block."""
    text = (ROOT / "queries.sql").read_text(encoding="utf-8")
    blocks = re.split(r"^-- name: (\w+)", text, flags=re.MULTILINE)
    results = {}
    for name, body in zip(blocks[1::2], blocks[2::2]):
        sql = "\n".join(line for line in body.splitlines() if not line.strip().startswith("--"))
        results[name] = con.sql(sql).df()
    return results


def styled(ax):
    ax.set_facecolor("white")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(color="#eaeef2", axis="y", zorder=0)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.set_size_inches(6.4, 2.9)
    fig.savefig(CHARTS / f"{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def charts(con, results):
    CHARTS.mkdir(exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11, "text.color": "#24292f",
        "axes.edgecolor": "#d0d7de", "axes.labelcolor": "#57606a",
        "xtick.color": "#57606a", "ytick.color": "#57606a",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": "#eaeef2", "axes.axisbelow": True,
    })

    # 1. where the second order lands
    bands = results["gap_bands"]
    fig, ax = plt.subplots()
    styled(ax)
    ax.bar(range(len(bands)), bands.repeat_customers,
           color=[RED] + [BLUE] * (len(bands) - 1), width=0.66)
    for i, row in enumerate(bands.itertuples()):
        ax.text(i, row.repeat_customers + 18, f"{row.pct_of_repeat_customers:.1f}%",
                ha="center", fontsize=9)
    ax.set_xticks(range(len(bands)))
    ax.set_xticklabels([b.split(". ", 1)[1].replace(" after", "") for b in bands.band],
                       fontsize=8.6)
    ax.set_ylabel("repeat customers")
    ax.set_ylim(0, bands.repeat_customers.max() * 1.18)
    ax.set_title("Days from first delivery to the second order", loc="left",
                 fontsize=11.5, fontweight="bold")
    save(fig, "gap-distribution")

    # 2. cumulative share of eligible customers who ordered again, by day
    elig = results["eligible"].iloc[0]
    gaps = con.sql("""
        SELECT gap_days FROM customers_seq
        WHERE first_delivered_at IS NOT NULL
          AND first_delivered_at::DATE <= DATE '2018-06-03'
          AND gap_days IS NOT NULL
    """).df().gap_days.values
    days = list(range(0, 181))
    cum = [100.0 * (gaps <= d).sum() / elig.eligible_customers for d in days]
    fig, ax = plt.subplots()
    styled(ax)
    ax.plot(days, cum, color=BLUE, lw=2)
    for d, label in ((7, "day 7"), (30, "day 30"), (90, "day 90")):
        ax.plot([d], [cum[d]], "o", color=BLUE, ms=4)
        ax.annotate(f"{cum[d]:.2f}% at {label}", (d, cum[d]), textcoords="offset points",
                    xytext=(6, 7), fontsize=8.5)
    ax.set_xlabel("days after the first delivery")
    ax.set_ylabel("% of eligible customers")
    ax.set_ylim(0, 3.2)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.1f}%"))
    ax.set_title("Share who have placed a second order, by day", loc="left",
                 fontsize=11.5, fontweight="bold")
    save(fig, "cumulative-repeat")

    # 3. cohort trend
    cohorts = results["cohorts_90d"]
    fig, ax = plt.subplots()
    styled(ax)
    ax.plot(range(len(cohorts)), cohorts.rate_pct, color=BLUE, lw=2, marker="o", ms=3.5)
    ax.set_xticks(range(0, len(cohorts), 3))
    ax.set_xticklabels([str(c)[2:7] for c in cohorts.cohort[::3]], fontsize=9)
    ax.set_ylabel("90-day repeat rate")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.0f}%"))
    ax.set_ylim(0, 4)
    ax.set_title("90-day repeat rate by first-delivery cohort", loc="left",
                 fontsize=11.5, fontweight="bold")
    save(fig, "cohort-trend")

    # 4. category of the first order
    cats = results["by_first_category"].sort_values("repeat_rate_pct").tail(10)
    fig, ax = plt.subplots()
    styled(ax)
    ax.barh(cats.category, cats.repeat_rate_pct,
            color=[RED if v == cats.repeat_rate_pct.max() else BLUE for v in cats.repeat_rate_pct],
            height=0.66)
    for i, v in enumerate(cats.repeat_rate_pct):
        ax.text(v + 0.08, i, f"{v:.2f}%", va="center", fontsize=9)
    ax.set_xlim(0, cats.repeat_rate_pct.max() * 1.22)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", labelsize=8.6)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.0f}%"))
    ax.set_title("Repeat rate by category of the first order", loc="left",
                 fontsize=11.5, fontweight="bold")
    save(fig, "category-repeat")


def md_table(df):
    """A markdown table without pulling in a tabulate dependency."""
    cols = [str(c) for c in df.columns]
    rows = [[("" if pd.isna(v) else str(v)) for v in row] for row in df.itertuples(index=False)]
    out = ["| " + " | ".join(cols) + " |",
           "|" + "|".join("---" for _ in cols) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def summary(results):
    OUT.mkdir(exist_ok=True)
    lines = ["# Retention metrics", "",
             "Generated by `python analysis.py`. Every table below is one named query in",
             "`queries.sql`.", ""]
    for name, df in results.items():
        lines += [f"## {name}", "", md_table(df), ""]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")

    # the two numbers quoted most often, in a file that is easy to diff
    headline = pd.DataFrame([
        {"metric": "customers", "value": int(results["overall"].customers[0])},
        {"metric": "repeat customers", "value": int(results["overall"].repeat_customers[0])},
        {"metric": "repeat rate %", "value": float(results["overall"].repeat_rate_pct[0])},
        {"metric": "median days delivery to second order",
         "value": float(results["repeat_timing"].median_days[0])},
        {"metric": "share ordering again before or on delivery day %",
         "value": float(results["repeat_timing"].before_or_on_pct[0])},
        {"metric": "90-day rate, eligible cohort %",
         "value": float(results["eligible"].rate_pct[0])},
    ])
    headline.to_csv(OUT / "headline.csv", index=False)
    return headline


def main():
    download()
    con = duckdb.connect(str(DATA / "olist.duckdb"))
    build(con)
    results = run_queries(con)
    for name, df in results.items():
        print(f"\n-- {name}\n{df.to_string(index=False)}")
    charts(con, results)
    headline = summary(results)
    print("\n-- headline\n" + headline.to_string(index=False))
    print(f"\nwrote {CHARTS}/*.png and {OUT}/summary.md")


if __name__ == "__main__":
    main()
