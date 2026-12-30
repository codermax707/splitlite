import json 
DEFAULT_FILE  = "expenses.json"

def  save_expenses(expenses , filename= DEFAULT_FILE): 
    with open (filename , "w", encoding = "utf-8") as file :
        json.dump(expenses, file, indent = 2 )

def load_expenses(filename=DEFAULT_FILE) : 
    try: 
        with open (filename,"r", encoding = "utf-8") as file :
            data = json.load(file)
            return data 
    except FileNotFoundError : 
        return []
    except json.JSONDecodeError:
        print (f"Warning:  '{filename}' is corrupted . Starting fresh .")
        return[]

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
    ] 
    save_expenses(sample_expenses)
    print ("Saved eppenses to expenses to expenses.json!")

    loaded = load_expenses()
    print("Loaded back from  file: ", loaded )
