import streamlit as st 
from logic import calculate_balances , simplify_debts
from storage import load_expenses , save_expenses 

st.set_page_config(page_title="SplitLite", layout="wide")

DEMO_EXPENSES = [
    {
        "description" : "Hotel Booking",
        "payer" : "Aman",                                        
        "amount" : 4000.0,
        "participants" : ["Aman","Riya","Kabir","Sneha","Dev"],
    },
    {
        "description" : "Cab & Fuel",
        "payer" : "Riya",
        "amount" : 1500.0,
        "participants" : ["Aman","Riya","Kabir","Sneha","Dev"],
    },
    {
        "description" : "Cafe Lunch",
        "payer" : "Kabir",
        "amount" : 900.0,
        "participants" : ["Aman","Riya","Kabir","Sneha","Dev"],
    },
    {
        "description" : "Snacks & Chai",
        "payer" : "Sneha",
        "amount" : 500.0,
        "participants" : ["Aman","Riya","Kabir","Sneha","Dev"],
    },
    {
         "description" : "Entry Tickets",
        "payer" : "Aman",
        "amount" : 600.0,
        "participants" : ["Aman","Riya","Kabir","Sneha","Dev"],
    },
]

#load saved one 
expenses = load_expenses()

#side bnars 
with st.sidebar:
    st.header("Quick Controls")
    if st.button("Load Demo Trip" , use_container_width=True) :
        save_expenses(DEMO_EXPENSES)
        st.rerun()
    if st.button("Clear All Expenses", use_container_width=True):
        save_expenses([])
        st.rerun()
    st.divider()
    st.caption ("Splitlite uses an O(Nlog N) greedy two pointer  algorithm to minimize  group transfers .")

st.title("Splitlite")
st.caption("Smart Group Expense Splitter with Greedy Debt Simplidfiaction") 

#add expenses 
with st.expander("Add a New Expansion", expanded = not expenses):
    with st.form("expense_form", clear_on_submit=True):
        form_col1, form_col2 = st.columns(2)
        with form_col1:
            description = st.text_input("What was it for ?" , placeholder="e.g Maggie& Chai_")
            payer  = st.text_input("Who paid ?", placeholder="e.g Aman")
        with form_col2:
            amount = st.number_input("Amount(₹)", min_value=0.0, step = 10.0)
            participants_raw = st.text_input(
                "Split between (comma-separated)",
                placeholder="e.g. , Aman , Riya , Kabir",
            )
        submitted = st.form_submit_button("Add Expense")
        if submitted :
            participants = [p.strip() for p in participants_raw.split(",") if p.strip()]
            if not description.strip() or not payer.strip() or amount <= 0 or not participants:
                st.error("Please fill in all fields with an amount greater than 0.")
            else:
                expenses.append({
                    "description": description.strip(),
                    "payer": payer.strip(),
                    "amount": amount,
                    "participants": participants,
                })
                save_expenses(expenses)
                st.success("Expense added !")
                st.rerun()


#results
if not  expenses : 
    st.info("No expenses yet. Add a bill above or click **Load Demno Trip ** in the sidebar !")
else : 
    balances = calculate_balances(expenses)
    settlements = simplify_debts(balances)
    total_spend = sum(e["amount"] for e in expenses)

    #kpi cards 
    kpi1,kpi2,kpi3 = st.columns(3)
    kpi1.metric("Total Group Spend " ,  f"₹{total_spend:,.2f}")
    kpi2.metric("Bills Logged" , len(expenses))
    kpi3.metric("Minimum Transfers" , len(settlements))

    st.divider()

    #Side by SIDE 
    left_col, right_col = st.columns(2)

    with left_col:
        st.subheader("Who pays Whom")
        if not settlements : 
            st.success("Everyone is all settled up !")
        else:
            for t in settlements:
                st.success(f"**{t['from']}** pays **{t['to']}** - **₹{t['amount']}**")
    with right_col:
        st.subheader("Net Balance (₹)")
        st.bar_chart(balances)
        st.caption("Above 0 = gets money back | Below 0 = owes money")

    st.divider()
    #all recorded 
    st.subheader("All Recorded Expenses")
    for idx,exp in enumerate(expenses):
        row_col1,row_col2 = st.columns([5,1])
        with row_col1 :
            people =", ".join(exp["participants"])
            st.write(
                f"**{exp['description']}** - ₹{exp['amount']}"
                f"(Paid by **{exp['payer']}**, split between  {people})"
            )
        with row_col2:
            if st.button("Delete", key = f"del_{idx}"):
                expenses.pop(idx)
                save_expenses(expenses)
                st.rerun()