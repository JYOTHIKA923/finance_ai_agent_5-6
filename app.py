import streamlit as st
import pandas as pd
from PIL import Image
import matplotlib.pyplot as plt

from ocr import extract_text
from categorizer import categorize_expense
from utils import extract_amount
from storage import save_expense, load_data
from advisor import get_advice
from predictor import predict_next_month
from goals import calculate_savings_goal

st.set_page_config(page_title="Finance AI Agent", layout="centered")

# ---------- UI DESIGN ----------
st.markdown("""
<style>
.big-title {
    font-size: 32px;
    font-weight: bold;
    color: #4CAF50;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown('<div class="big-title">💰 Automated Expense Manager</div>', unsafe_allow_html=True)

# ---------- UPLOAD ----------
uploaded_file = st.file_uploader("Upload Payment Screenshot", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width="stretch")

    text = extract_text(image)
    st.text_area("Extracted Text (DEBUG)", text, height=300)
    import re
    st.write("🔍 All Numbers Found:", re.findall(r'\d+\.?\d*', text))
    lines = text.split("\n")
    st.write(" Lines:", lines)

    #  NEW: Detect UPI / Invoice
    if "upi" in text.lower():
        st.info("📱 Detected: UPI Transaction")
    elif "invoice" in text.lower():
        st.info(" Detected: Receipt/Invoice")

    # ---------- AMOUNT ----------
    amount = extract_amount(text)
    st.write(f" Amount: ₹{amount}")

    # ---------- CATEGORY ----------
    category = categorize_expense(text)
    st.success(f"Category: {category}")

    # ---------- SAVE ----------
    if st.button("Save Expense"):
        if amount > 0:
            save_expense(amount, category)
            st.success(" Expense Saved!")
        else:
            st.error(" Could not detect amount")

# ---------- MANUAL ENTRY ----------
st.subheader("➕ Add Expense Manually")

manual_amount = st.number_input("Enter Amount", min_value=0.0)
manual_category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Entertainment", "Others"])

if st.button("Add Expense"):
    if manual_amount > 0:
        save_expense(manual_amount, manual_category)
        st.success("Expense Added!")
    else:
        st.error("Enter valid amount")

# ---------- LOAD DATA ----------
df = load_data()

if not df.empty:
    st.subheader(" All Expenses")
    st.dataframe(df)
    st.subheader(" Top Expenses")
    st.success(" These are your highest expenses!")
    top_expenses = df.sort_values(by="Amount", ascending=False).head(3)
    st.dataframe(top_expenses)

    category_sum = df.groupby("Category")["Amount"].sum()

    st.subheader(" Category-wise Spending")
    st.write(category_sum)

    # ---------- SMART INSIGHTS ----------
    st.subheader(" Smart Insights")

    top_category = category_sum.idxmax()
    top_amount = category_sum.max()

    st.success(f" You spend most on: {top_category} (₹{top_amount})")

    if top_amount > (df["Amount"].sum() * 0.5):
        st.error(" More than 50% of your spending is in one category!")

    # ---------- CHARTS ----------
    st.subheader(" Visual Reports")

    fig1, ax1 = plt.subplots()
    category_sum.plot(kind='bar', ax=ax1)
    st.pyplot(fig1)

    fig2, ax2 = plt.subplots()
    category_sum.plot(kind='pie', autopct='%1.1f%%', ax=ax2)
    st.pyplot(fig2)

    # ---------- EXPENSE TREND ----------
    st.subheader(" Expense Trend")

    df['Index'] = range(1, len(df) + 1)

    fig3, ax3 = plt.subplots()
    ax3.plot(df['Index'], df['Amount'])
    st.pyplot(fig3)

    # ---------- TOTAL ----------
    total = df["Amount"].sum()

    col1, col2 = st.columns(2)
    col1.metric(" Total Spending", f"₹{total}")
    col2.metric(" Categories", len(category_sum))

    # ---------- BUDGET RECOMMENDATION ----------
    st.subheader(" Budget Recommendation")

    recommended_budget = total * 1.2
    st.info(f" Suggested monthly budget: ₹{round(recommended_budget, 2)}")

    # ---------- PREDICTION ----------
    st.subheader(" Expense Prediction")
    prediction = predict_next_month(df)
    st.info(prediction)

    # ---------- GOALS ----------
    st.subheader(" Savings Goal")

    goal = st.number_input("Enter your savings goal", min_value=0.0)

    if st.button("Check Goal"):
        remaining = goal - total

        if remaining > 0:
            st.success(f" You can still save ₹{round(remaining, 2)}")
        else:
            st.error(f" You exceeded goal by ₹{round(abs(remaining), 2)}")

    # ---------- AI ADVICE ----------
    st.subheader(" AI Financial Advice")

    if st.button("Get Advice"):
        with st.spinner(" Analyzing your spending..."):
            advice = get_advice(total, category_sum.to_string())

        st.success(" Advice Generated")
        st.write(advice)

else:
    st.warning("No expense data available yet.")
st.subheader(" Download Report")

csv = df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download Expenses CSV",
    data=csv,
    file_name='expenses_report.csv',
    mime='text/csv',
)    