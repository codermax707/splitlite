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

def get_amount (item ) : 
     return item[1]

def simplify_debts(balances):
    debtors = []
    creditors = [] 
    #separating both 
    for person , balance in balances.items(): 
        if balance < - 0.01 : 
            debtors.append([person,-balance]) 
        elif balance > 0.01 :
            creditors.append([person,balance])

    debtors.sort(key = get_amount, reverse = True )
    creditors.sort(key = get_amount, reverse = True )

    #matching until the balance is settled 
    settlements = []
    i = 0 
    j = 0 
    while i < len(debtors) and j < len(creditors) : 
        debtor_name , debt = debtors[i]
        creditor_name , credit = creditors[j]

        amount = round(min (debt , credit ), 2)
        settlements.append ({ 
            "from" : debtor_name ,
            "to" : creditor_name,
            "amount": amount , 
        })

        #update the pay/ recieve
        debtors[i][1]  = round(debt - amount , 2 )
        creditors[j][1] = round(credit - amount , 2 )
        #movce to next when balance is zero 
        if debtors[i][1] == 0 :
            i += 1 
        if creditors[j][1] == 0 : 
            j +=1
    return settlements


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

     plan = simplify_debts(result)
     print ("\nMinimum Transcation : ")
     for t  in plan : 
         print (f" {t['from']} pays {t['to']} ₹{t['amount']}")


