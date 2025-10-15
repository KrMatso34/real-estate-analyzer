import streamlit as st

st.set_page_config(page_title="Real Estate Analyzer", page_icon="🏠", layout="centered")

st.title("🏠 Real Estate Analyzer")
st.caption("Quickly calculate NOI, Cap Rate, Debt Service, and DSCR")

col1, col2 = st.columns(2)
with col1:
    gross_rent = st.number_input("Gross Rent (annual)", 0.0, step=100.0, value=48000.0)
    vacancy = st.slider("Vacancy Rate", 0.0, 0.5, 0.05, 0.01)
    expenses = st.number_input("Operating Expenses (annual)", 0.0, step=100.0, value=18000.0)
    price = st.number_input("Purchase Price", 0.0, step=1000.0, value=600000.0)
with col2:
    loan_amount = st.number_input("Loan Amount", 0.0, step=1000.0, value=450000.0)
    interest_rate = st.number_input("Interest Rate (annual)", 0.0, 1.0, 0.065, 0.001)
    amort_years = st.number_input("Amortization (years)", 1, 40, 30, 1)

def annual_debt_service(loan_amount, annual_interest_rate, amort_years):
    r = annual_interest_rate / 12
    n = amort_years * 12
    if r == 0:
        return loan_amount / n * 12
    m = (r * loan_amount) / (1 - (1 + r) ** (-n))
    return m * 12

def noi(gross_rent, vacancy, expenses):
    egi = gross_rent * (1 - vacancy)
    return egi - expenses

def cap_rate(noi_value, price):
    return noi_value / price if price else 0.0

def dscr(noi_value, debt_service):
    return noi_value / debt_service if debt_service else 0.0

noi_val = noi(gross_rent, vacancy, expenses)
debt_service = annual_debt_service(loan_amount, interest_rate, amort_years)
cap_rate_val = cap_rate(noi_val, price)
dscr_val = dscr(noi_val, debt_service)

st.subheader("Results")
st.write({
    "NOI ($)": round(noi_val, 2),
    "Cap Rate (%)": round(cap_rate_val * 100, 2),
    "Annual Debt Service ($)": round(debt_service, 2),
    "DSCR": round(dscr_val, 3)
})

st.subheader("Sensitivity (Vacancy ±5%, Rent ±10%)")
for vac in [max(0.0, vacancy - 0.05), vacancy, min(0.5, vacancy + 0.05)]:
    row = []
    for rent in [gross_rent * 0.9, gross_rent, gross_rent * 1.1]:
        n = noi(rent, vac, expenses)
        ds = annual_debt_service(loan_amount, interest_rate, amort_years)
        row.append(round(dscr(n, ds), 2))
    st.write(f"Vacancy={vac:.2%} → DSCRs: {', '.join(str(x) for x in row)}")
