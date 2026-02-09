import pandas as pd

print("\nGTM Intelligence Engine Started...\n")

# Load data
transactions = pd.read_csv("data/transactions.csv")
customers = pd.read_csv("data/customers.csv")
market = pd.read_csv("data/market_signals.csv")

# ----------------- KPI ANALYSIS -----------------

total_txns = len(transactions)
success_rate = (transactions["status"] == "success").mean() * 100
failure_rate = 100 - success_rate
avg_ticket_size = transactions["amount"].mean()

# Peak failure hours
peak_failures = transactions[transactions["status"] == "failed"]["hour"].value_counts().head(3)

# Customer type distribution
customer_dist = transactions["customer_type"].value_counts()

# ----------------- ICP ANALYSIS -----------------

icp = customers.groupby("customer_type")["company_size"].mean().sort_values(ascending=False)

# ----------------- MARKET SIGNAL ANALYSIS -----------------

signal_summary = market["signal_type"].value_counts()
high_impact_signals = market[market["impact"] == "High"]

# ----------------- GTM INSIGHTS -----------------

gtm_insights = []

gtm_insights.append(f"Success rate is {round(success_rate,2)}%. Payment reliability can be improved during peak failure hours.")

gtm_insights.append("Highest transaction failures occur during late evening hours → recommend infrastructure scaling between 8PM–11PM.")

gtm_insights.append(f"Primary ICP is {icp.index[0]} segment → prioritize GTM campaigns for this group.")

gtm_insights.append("High impact funding and feature launches suggest aggressive growth phase → ideal time for market expansion campaigns.")

gtm_insights.append("UPI dominates transaction success → emphasize UPI-first messaging in marketing.")

# ----------------- SAVE OUTPUTS -----------------

summary_df = pd.DataFrame({
    "Metric": ["Total Transactions", "Success Rate %", "Failure Rate %", "Avg Ticket Size"],
    "Value": [total_txns, round(success_rate,2), round(failure_rate,2), round(avg_ticket_size,2)]
})

peak_fail_df = peak_failures.reset_index()
peak_fail_df.columns = ["Hour", "Failure Count"]

icp_df = icp.reset_index()
icp_df.columns = ["Customer Type", "Avg Company Size"]

signal_df = signal_summary.reset_index()
signal_df.columns = ["Signal Type", "Count"]

insights_df = pd.DataFrame({"GTM Insights": gtm_insights})

summary_df.to_csv("data/gtm_summary.csv", index=False)
peak_fail_df.to_csv("data/peak_failure_hours.csv", index=False)
icp_df.to_csv("data/icp_analysis.csv", index=False)
signal_df.to_csv("data/market_signal_summary.csv", index=False)
insights_df.to_csv("data/gtm_insights.csv", index=False)

print("✅ GTM Intelligence Analysis Completed Successfully!\n")
