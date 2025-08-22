def DA(basic_salary): 
    return basic_salary * 0.10   
def HRA(basic_salary): 
    return basic_salary * 0.20   
def PF(basic_salary): 
    return basic_salary * 0.08   
def TAX(gross_salary): 
    return gross_salary * 0.05  
 
import p32module as emp 
def calculate_salary(basic_salary): 
    da = emp.DA(basic_salary) 
    hra = emp.HRA(basic_salary) 
    pf = emp.PF(basic_salary) 
    gross_salary = basic_salary + da + hra 
    tax = emp.TAX(gross_salary) 
    net_salary = gross_salary - pf - tax 
    print("\nSalary Breakdown:") 
    print("Basic Salary:", basic_salary) 
    print("DA (Dearness Allowance):", da) 
    print("HRA (House Rent Allowance):", hra) 
    print("PF (Provident Fund):", pf) 
    print("Gross Salary:", gross_salary) 
    print("TAX:", tax) 
    print("Net Salary:", net_salary) 
basic = float(input("Enter basic salary: ")) 
calculate_salary(basic)

