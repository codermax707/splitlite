import streamlit as st 
from logic import calculate_balances , simplify_debts
from storage import load_expenses , save_expenses 
st.title("Splitlite")
st.caption("Smart Group Expense Splitter with Greedy Debt Simplification")
#load from expenses 
expenses = load_expenses() 

#to add a  new expenses 
st.subheader("Add an Expense")
with st.form ("expense_form", clear_on_submit = True ): 
    description = st.text_input("What was it for ? " , placeholder = "e.g , Maggie & Chai ") 
    payer = st.text_input("Who paid ?" , placeholder = " e.g Aman ")
    amount = st.number_input ("Amount(₹)", min_value=0.0,step = 10.0)
    participants_raw = st.text_input (
        "Split between (comma-separated names )",
        placeholder =" e.g., Aman, Riya, Kabir",
    )
    submitted = st.form_submit_button("Add Expense")
    if submitted :
        participants = [p.strip() for p in participants_raw.split(",") if p.strip()]
        if  not description.strip() or not payer.strip() or amount <= 0 or not participants:
            st.error("Please fill in all fields with an amount greater than 0 ")
        else: 
            expenses.append({
                "description" : description.strip(),
                "payer" : payer.strip(),
                "amount" : amount ,
                "participants": participants, 
            })
            save_expenses(expenses)
            st.success("Expense added !")
            st.rerun()

#show result if one exists 
if not expenses : 
    st.info("No expenses yet . Add your first bill above ")
else:
    balances = calculate_balances(expenses)
    settlements = simplify_debts(balances)

    st.subheader("Who pays Whom (Minimum Transfers)")
    if not settlements :
        st.success ("Everone is all settled up !")
    else : 
        for t in settlements : 
            st.write (f"**{t['from']}** pays **{t['to']}** - **₹{t['amount']}**")

    st.subheader("Net Balance ")
    for person , bal in balances.items(): 
        if bal> 0 : 
            st.write (f"**{person}:** gets back ₹{bal}")
        elif bal <0 : 
            st.write(f"**{person}:** owes ₹{-bal}")
        else : 
            st.write(f"**{person}:** settled (₹0)")

    st.subheader("All Recorded Expenses")
    st.table(expenses)

    if st.button("Clear All Exepnses"):
        save_expenses([])
        st.rerun()