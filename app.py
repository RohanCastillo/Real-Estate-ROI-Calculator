import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st


#------------------------------------
# CUSTOM CSS STYLING
#------------------------------------
with open('styles/styles.css') as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


#------------------------------------
# APP TITLE
#------------------------------------
st.title('Real Estate ROI Calculator')


#------------------------------------
# SELECT RENTAL TYPE (LONG-TERM vs AIRBNB)
#------------------------------------
rental_type = st.radio('Rental Type', ['Long-Term Rental', 'Airbnb (Short-Term)'])



#------------------------------------
# USER INPUTS
#------------------------------------
with st.expander("Property & Loan Details"):
    col1, col2 = st.columns(2)
    purchase_price = col1.number_input('Purchase Price ($)', min_value=0)
    down_payment = col1.number_input('Down Payment ($)', min_value=0)
    interest_rate = col2.number_input('Annual Interest Rate (%)', min_value=0.0)
    loan_term = col2.number_input('Loan Term (yrs)', min_value=0)

with st.expander("Rental Income & Expenses"):
    col1, col2 = st.columns(2)
    monthly_rent = col1.number_input('Monthly Rent ($)', min_value=0)
    monthly_expenses = col2.number_input('Monthly Expenses ($)', min_value=0)

#------------------------------------
# VACANCY RATE (LONG-TERM ONLY)
#------------------------------------
if rental_type == 'Long-Term Rental':
    vacancy_rate = col1.number_input('Vacancy Rate (% per year)', min_value=0, max_value=100)
else: 
    vacancy_rate = 0

    

#------------------------------------
# PROPERTY MANAGEMENT FEE
#------------------------------------
management_fee = col2.number_input('Management_fee', min_value=0, max_value=100)



#------------------------------------
# AIRBNB INCOME CALCULATIONS
#------------------------------------
if rental_type == 'Airbnb (Short-Term)':
    occupancy_rate = col1.number_input('Average Monthly Occupancy Rate (%)', min_value=0, max_value=100)
    airbnb_fee_percent = col2.number_input('Airbnb Fee (%)', min_value=0, max_value=100)
    nightly_rate = col1.number_input('Nightly Rate ($)', min_value=0)
    cleaning_fee = col2.number_input('Cleaning fee ($)', min_value=0)
    stays_per_month = col1.number_input('Stays Per Month', min_value=0, value=10)
    
    monthly_income = nightly_rate * (occupancy_rate / 100) * 30
    monthly_platform_fees = (monthly_income * airbnb_fee_percent) / 100
    total_cleaning_cost = cleaning_fee * stays_per_month
    monthly_income -= (monthly_platform_fees + total_cleaning_cost)
    vacancy_rate = 100 - occupancy_rate
else:
    monthly_income = monthly_rent
    

#------------------------------------
# VACANCY AND MANAGEMENT FEE ADJUSTMENTS
#------------------------------------
effective_income = monthly_income * (1 - vacancy_rate/ 100)
management_cost = effective_income * (management_fee / 100)
net_income = effective_income - management_cost
    
    
    
#------------------------------------
# LOAN AND MORTGAGE + ROI CALCULATIONS 
#------------------------------------
mortgage_payment = 0
cash_flow = 0
annual_cash_flow = 0
roi = 0
payback_year = None

if purchase_price > 0 and down_payment > 0 and loan_term > 0:
    loan_amount = purchase_price - down_payment
    monthly_interest = interest_rate / 12 / 100
    n_payments = loan_term * 12

    if monthly_interest > 0:
        mortgage_payment = loan_amount * (
            monthly_interest * ((1 + monthly_interest)**n_payments) /
            ((1 + monthly_interest)**n_payments - 1)
        )
    else:
        mortgage_payment = loan_amount / n_payments if n_payments > 0 else 0

    cash_flow = net_income - (mortgage_payment + monthly_expenses)
    annual_cash_flow = cash_flow * 12
    roi = (annual_cash_flow / down_payment) * 100 if down_payment > 0 else 0

    if annual_cash_flow > 0:
        payback_year = round(down_payment / annual_cash_flow, 1)


#------------------------------------
# RESULTS 
#------------------------------------
spacer1, col1, col2, col3, spacer2= st.columns([2, 2, 2, 2, 1])
col1.metric(label='Monthly Cash Flow', value=f'${cash_flow:,.2f}')
col2.metric(label='Annual Cash Flow', value=f'${annual_cash_flow:,.2f}')
col3.metric(label='Annual ROI', value=f'{roi:,.2f}%')
    




#------------------------------------
# CASH FLOW GRAPH OVER YEARS GRAPH
#------------------------------------
years = np.arange(1, 50)
cumulative_cashflow = annual_cash_flow * years
df_graph = pd.DataFrame({'Years': years, 'Cumulative Cashflow': cumulative_cashflow})

fig = px.line(
    df_graph,
    x="Years",
    y="Cumulative Cashflow",
    title= "Projected Cumulative Cashflow Over Time",
    markers=True,
    labels={'Years': 'Years', 'Cumulative Cashflow ($)':'Cumulative Cashflow ($)'}
    )

st.plotly_chart(fig, use_container_width= True)



