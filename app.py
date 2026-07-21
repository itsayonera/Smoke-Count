import streamlit as st
import plotly.express as px

from tracker import (
    add_cigarette,
    get_total_smoked,
    get_total_spent,
    get_today_count,
    get_today_spent,
    get_recent_history,
    delete_entry,
)

from analytics import (
    daily_counts,
    monthly_counts,
    monthly_spending,
    brand_statistics,
    weekday_statistics,
)

from utils import (
    format_currency,
    format_datetime,
    calculate_average_cost,
    calculate_savings,
    get_greeting,
)

st.set_page_config(
    page_title="SmokeLess",
    page_icon="🚭",
    layout="wide",
)

st.title("🚭 SmokeLess")
st.caption("Track your smoking habit. Understand your spending. Improve one day at a time.")

st.divider()

# ==========================
# Dashboard Statistics
# ==========================

total_smoked = get_total_smoked()
total_spent = get_total_spent()

today_count = get_today_count()
today_spent = get_today_spent()

average_price = calculate_average_cost(
    total_spent,
    total_smoked,
)

st.subheader(f"{get_greeting()} 👋")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Today's Cigarettes",
        today_count,
    )

with col2:
    st.metric(
        "Today's Spending",
        format_currency(today_spent),
    )

with col3:
    st.metric(
        "Total Cigarettes",
        total_smoked,
    )

with col4:
    st.metric(
        "Total Spent",
        format_currency(total_spent),
    )

st.divider()

# ==========================
# Add Cigarette
# ==========================

st.subheader("🚬 Log a Cigarette")

with st.form("smoke_form", clear_on_submit=True):

    col1, col2 = st.columns(2)

    with col1:
        brand = st.text_input(
            "Brand",
            placeholder="e.g. Gold Leaf"
        )

    with col2:
        price = st.number_input(
            "Price (BDT)",
            min_value=0.0,
            value=15.0,
            step=0.5
        )

    submitted = st.form_submit_button(
        "🚬 I Smoked",
        use_container_width=True
    )

    if submitted:

        if not brand.strip():
            st.error("Please enter a cigarette brand.")
        else:
            add_cigarette(price, brand)

            st.success("Cigarette logged successfully!")

            st.rerun()

# ==========================
# Recent History
# ==========================

st.divider()

st.subheader("🕒 Recent History")

history = get_recent_history()

if not history:

    st.info("No smoking records yet.")

else:

    for item in history:

        col1, col2, col3, col4 = st.columns([3, 2, 3, 1])

        with col1:
            st.write(f"**{item['brand']}**")

        with col2:
            st.write(format_currency(item["price"]))

        with col3:
            st.write(format_datetime(item["timestamp"]))

        with col4:
            if st.button(
                "❌",
                key=item["timestamp"]
            ):
                delete_entry(item["timestamp"])
                st.rerun()

# ==========================
# Analytics
# ==========================

st.divider()
st.header("📈 Analytics")

# --------------------------
# Daily Smoking Trend
# --------------------------

daily_df = daily_counts()

if not daily_df.empty:

    fig = px.line(
        daily_df,
        x="date",
        y="count",
        markers=True,
        title="Daily Smoking Trend"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Cigarettes"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------
# Monthly Spending
# --------------------------

monthly_spending_df = monthly_spending()

if not monthly_spending_df.empty:

    fig = px.bar(
        monthly_spending_df,
        x="month",
        y="spent",
        title="Monthly Spending"
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="BDT"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------
# Monthly Cigarettes
# --------------------------

monthly_count_df = monthly_counts()

if not monthly_count_df.empty:

    fig = px.bar(
        monthly_count_df,
        x="month",
        y="count",
        title="Monthly Cigarettes"
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Cigarettes"
    )

    st.plotly_chart(fig, use_container_width=True)
# ==========================
# Brand Statistics
# ==========================

st.divider()
st.header("🚬 Brand Statistics")

brand_df = brand_statistics()

if brand_df.empty:

    st.info("No brand statistics available.")

else:

    brand_df["spent"] = brand_df["spent"].apply(format_currency)

    st.dataframe(
        brand_df,
        use_container_width=True,
        hide_index=True
    )

# ==========================
# Weekly Pattern
# ==========================

weekday_df = weekday_statistics()

if not weekday_df.empty:

    fig = px.bar(
        weekday_df,
        x="weekday",
        y="count",
        title="Smoking by Weekday"
    )

    fig.update_layout(
        xaxis_title="Day",
        yaxis_title="Cigarettes"
    )

    st.plotly_chart(fig, use_container_width=True)

