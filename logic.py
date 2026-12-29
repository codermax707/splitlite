def calculate_balances(expenses) :
    balances = {}

    for expense in expenses : 
        payer = expense["payer"].strip().title()
        amount = expense["amount"]
        participants = [ p.strip().title() for p in  expense["participants"]]
        if amount <= 0 or len(participants) == 0 : 
            continue 
        #credit part 
        balances[payer] =balances.get(payer,0) + amount 

        #split and deduction part 
        share = amount / len (participants)
        for person in participants :
            balances[person] = balances.get(person , 0) - share 
    
    #adding part 
    for person in balances: 
        balances[person] = round (balances[person], 2 )

    return balances 

if __name__ == "__main__" : 
     sample_expenses = [
         {
            "desrciption" : " Maggie & Chai ",
            "payer" : "Aman",
            "amount": 300,
            "participants" : ["Aman", "Riya", " kabir"],
         },
         {
            "desrciption" : " Cold Cofee ",
            "payer" : "Riya",
            "amount": 210,
             "participants" : ["Aman", "Riya", " kabir"],
        },
        {
            "desrciption" : " Softiee  ",
            "payer" : "kabir",
            "amount": 150,
            "participants" : ["Aman", " kabir"],
         },
     ]
     result = calculate_balances(sample_expenses)
     print("Net Balances : " , result )


