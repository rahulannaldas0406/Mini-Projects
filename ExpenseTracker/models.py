class User:
    def __init__(self,name):
        self.name=name 

class Category:
    def __init__(self,name,budget_limit):
        self.name=name 
        self.budget_limit=budget_limit

class Transaction:
    def __init__(self,date,category,amount,note):
        self.date=date
        self.category=category
        self.amount=amount
        self.note=note

# u1=User("Ravi")
# c1=Category("Food",3000)
# t1=Transaction("2026-12-26","Food",150,"Lunch")
# amt = t1.amount
# bug = c1.budget_limit
# rem = bug - amt


# print(u1.name,"spent",t1.amount,"on",t1.category,"-",t1.note)
# print("Monthly limit for",c1.name,"is",c1.budget_limit)
# if rem < 0:
#     print("ALERT: You crossed your", c1.name, "budget!")
# else:
#     print("Your remaining amount:", rem)