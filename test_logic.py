from logic import calculate_balances , simplify_debts

def test_basic_equal_split():
    expenses = [
        {
            "description" : "Dinner",
            "payer" : "Aman",
            "amount" : 300.0,
            "participants" : ["Aman","Riya","Kabir"],
        }
    ]
    balances = calculate_balances(expenses)
    assert round(balances["Aman"], 2 ) == 200.0
    assert round(balances["Riya"] , 2) == -100.0
    assert round(balances["Kabir"], 2 ) == -100.0

    settlements = simplify_debts(balances)
    assert len(settlements) == 2 
    assert round(sum(t["amount"] for t in settlements ) , 2) == 200.0

def test_chain_debt_collapse() : 
    #riya owes aman 100 
    expenses = [ 
        {"description": "Ticket 1","payer": "Aman", "amount": 100.0, "participants": ["Riya"]},
        {"description": "Ticket 2","payer": "Riya", "amount": 100.0, "participants": ["Kabir"]},
    ]
    balances = calculate_balances(expenses)
    settlements = simplify_debts(balances)
    assert len(settlements) == 1 
    assert settlements[0]["from"] == "Kabir"
    assert settlements[0]["to"] == "Aman"
    assert round(settlements[0]["amount"] , 2) == 100.0 

def test_floating_point_three_way_split():

    expenses = [
        {
            "description" : "Auto Fare",
            "payer" : "Aman",
            "amount" : 100.0,
            "participants" : ["Aman","Riya","Kabir"],
        }
    ]
    balances = calculate_balances(expenses)
    settlements = simplify_debts(balances)

    assert len (settlements) == 2 
    for t in settlements : 
        assert t["amount"] > 0 
        assert abs (t["amount"] - 33.33 ) <= 0.01 

def test_already_settled_group():
    expenses = [
        {"description": "Chai","payer": "Aman", "amount": 200.0, "participants": ["Aman" ,"Riya"]},
        {"description": "Snacks","payer": "Riya", "amount": 200.0, "participants": ["Aman" ,"Riya"]},
    ]
    balances = calculate_balances(expenses)
    settlements = simplify_debts(balances)

    assert settlements == []

def test_payer_not_in_participants(): 
    expenses = [
        {
            "description" : "Movie Ticket",
            "payer" : "Aman",
            "amount" : 600.0,
            "participants" : ["Riya","Kabir"],
        }
    ]
    balances = calculate_balances(expenses)
    assert round(balances["Aman"], 2) == 600 
    assert round(balances["Riya"], 2) == -300
    assert round (balances["Kabir"], 2) == -300 

def test_single_person_expense():

    expenses = [
        {"description": "Coffee","payer": "Aman", "amount": 150.0, "participants": ["Aman" ]},
    ]
    balances = calculate_balances(expenses)
    settlements = simplify_debts(balances)

    assert round(balances["Aman"]  , 2 ) == 0.0
    assert settlements == []

def test_empty_expenses():
    assert calculate_balances([]) == {}
    assert simplify_debts({}) == []

def test_zero_sum_and_upper_bound_invarient():
    #mathematical guarrantes across a full 5 peron trip 

    demo_expenses = [
        {"description": "Hotel","payer": "Aman", "amount": 4000.0, "participants": ["Aman" ,"Riya","Kabir","Sneha","Dev"]},
        {"description": "Cab","payer": "Riya", "amount": 1500.0, "participants": ["Aman" ,"Riya","Kabir","Sneha","Dev"]},
        {"description": "Lunch","payer": "Kabir", "amount": 900.0, "participants": ["Aman" ,"Riya","Kabir","Sneha","Dev"]},
        {"description": "Snacks","payer": "Sneha", "amount": 500.0, "participants": ["Aman" ,"Riya","Kabir","Sneha","Dev"]},
        {"description": "Ticekts","payer": "Aman", "amount": 600.0, "participants": ["Aman" ,"Riya","Kabir","Sneha","Dev"]},

    ]
    balances = calculate_balances(demo_expenses)
    settlements = simplify_debts(balances)

    assert abs (sum(balances.values())) < 0.01
    assert len(settlements) <= len(balances) - 1

if __name__ == "__main__":
    tests  = [
        test_basic_equal_split,
        test_chain_debt_collapse,
        test_floating_point_three_way_split,
        test_already_settled_group,
        test_payer_not_in_participants,
        test_single_person_expense, 
        test_empty_expenses,
        test_zero_sum_and_upper_bound_invarient,
    ]
    for test_fn in tests: 
        test_fn()
        print(f"PASS : { test_fn.__name__}")

    print (f"\nAll { len(tests)} unit  tests  passsed! ")