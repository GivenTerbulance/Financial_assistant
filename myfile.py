from datetime import date
today = date.today()

name1 = str(input("Enter full names:"))
branch_code = "632005"
User1 = {
      "user_name1" : str(name1),
      "Branch_code" : str(branch_code),
      "today_date" : str(today)
      
      
      
}
class Financial_assistor:
      def __init__(self, income, expense):
            self.income = income
            self.expense = expense
            
      
      def income_input(self):
            #Take income input 
            
            return f"Income: {income}"
      
      def expense_input(self):
            
            
            print("#########################################################################")
            return f"Expenses: {expense}"
      
                        
            
            
            
print("#########################################################################")
print( f"Name: {name1}")
print(f"Branch Code:", User1["Branch_code"])
print(f"Date:", User1["today_date"])
print("#########################################################################\n")
print("Income Satement:")


income = str(input("Enter your income:"))
expense1 = str(input("Enter the Expense1:"))
expense2 = str(input("Enter the Expense2:"))
expense3 = str(input("Enter the Expense3:"))
expense = dict(expense1 = expense1, expense2 = expense2, expense3 = expense3)
res = Financial_assistor(income,expense)
print(res.expense_input())