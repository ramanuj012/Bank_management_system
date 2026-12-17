import json
import random
import string
from pathlib import Path

class Bank:
    database='data.json'
    data =[]                                       # this is dummy data
    try:
        if Path(database).exists():
           with open (database) as fs:
               data = json.loads(fs.read())
        else:
            print("no such file exists")
    except Exception as err:
        print(f"an exception occured as {err}")
        
    @classmethod
    def _update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data))                # loads all the data in dummy data in json file
            
    @classmethod
    def __account_generate(cls):
        alpha_numeric= random.choices(string.ascii_letters,k=3)
        number = random.choices(string.digits,k=3)
        spchr= random.choices("@#$%^&*",k=1)
        id= alpha_numeric+number+spchr
        random.shuffle(id)
        return "".join(id)
        
        
        
    
    
    def create_account(self):
        info ={                                            #this data is different
            "name" : input("Tell your name :-"),
            "age" : int(input("Enter the age :-")),
            "email" : input("enter the email :-"),
            "pin": int(input("tell your 5 digit pin :-")),
            "account_no" : Bank.__account_generate() ,
            "balance" : 0
        
        }
        
        if(info["age"]<18 or len(str(info["pin"])) != 5):
            print("sorry you cannot create your account")
        else:
            print("account created successfully")
            for i in info:
                print(f"{i}:{info[i]}")
            print("please note down your account number")
            
            Bank.data.append(info);                     # updataing the data to dummy data
            
            Bank._update()                          # calling the update function to load all data to dummy data
    
    def deposit_money(self):
        accnum =input("enter your account number :")
        pin =int(input("enter the pin :"))
        userdata =[i for i in Bank.data if i["account_no"] == accnum and i["pin"] == pin]
        if not userdata :
            print("Sorry we cant find your account number")
        else :
            depo=int(input("Enter how much money you want to deposit :"))
            if (depo >10000000 or depo <500):
                print("Sorry you can only deposit the amount between 1 crore and 500")
            else:
                userdata[0]["balance"]+=depo
                Bank._update()
                print("amount submitted successfully")
                
    def withdraw_money(self):
            accnum =input("enter your account number :")
            pin =int(input("enter the pin :"))
            userdata =[i for i in Bank.data if i["account_no"] == accnum and i["pin"] == pin]
            if not userdata :
                print("Sorry we cant find your account number")
            else :
                depo=int(input("Enter how much money you want to withdraw :"))
                if (userdata[0]["balance"] <depo or depo <=0):
                    print("invalid request")
                else:
                    userdata[0]["balance"]-=depo
                    Bank._update()
                    print("amount withdrawn successfully")
        
    def get_details(self):
        accnum =input("enter your account number :")
        pin =int(input("enter the pin :"))
        userdata =[i for i in Bank.data if i["account_no"] == accnum and i["pin"] == pin]
        if not userdata :
            print("Sorry we cant find your account number")
        else:
            print ("user details : --")
            print(f"NAME :{userdata[0]["name"]}\nAGE :{userdata[0]["age"]}\nEMAIL :{userdata[0]["email"]}\nPIN :{userdata[0]["pin"]}\nACCOUNT_NO :{userdata[0]["account_no"]}\nBALANCE :{userdata[0]["balance"]}  ")
        
    def update_details(self):
        accnum =input("enter your account number :")
        pin =int(input("enter the pin :"))
        userdata =[i for i in Bank.data if i["account_no"] == accnum and i["pin"] == pin]
        updated =True
        if not userdata :
            print("Sorry we cant find your account number")
        else:
            data1 ={
                "name" : input("enter your name :"),
                "email" : input("enter your email :"),
                "pin": input("enter the new pin :")
                }
            
            if data1["name"] != "":
               userdata[0]["name"] = data1["name"]

            if data1["email"] != "":
               userdata[0]["email"] = data1["email"]

            if data1["pin"] != "":
              if len(data1["pin"]) == 5 and data1["pin"].isdigit():
                    userdata[0]["pin"] = int(data1["pin"])
            else:
                    print("Invalid PIN. PIN must contain 5 digits.")
                    updated = False
            if updated :
                Bank._update()
                print("Changes made successfully")
            
            
    def delete_account(self):
         accnum =input("enter your account number :")
         pin =int(input("enter the pin :"))
         userdata =[i for i in Bank.data if i["account_no"] == accnum and i["pin"] == pin]
         
         
         if not userdata :
            print("Sorry we cant find your account number")
         else :
            Bank.data.remove(userdata[0])
            Bank._update()
            print("Account removed successfully")
             
             
    def loan_section(self):
        accnum =input("enter your account number :")
        pin =int(input("enter the pin :"))
        userdata =[i for i in Bank.data if i["account_no"] == accnum and i["pin"] == pin]
        if not userdata :
            print("Sorry we cant find your account number")
        else:
            while(True):
                print("--Choose from the following--")
                print("1. Apply for a loan")
                print("2. Check loan eligibility")
                print("3. Check loan status")
                print("4. View loan details")
                print("5. Calculate monthly EMI")
                print("6. Check interest rate")
                print("7. Repay loan")
                print("8. Exit loan services")
                choice =int(input("enter the section you want to enter :"))
                match choice:
                    case 1:
                        self.apply_loan(userdata)
                    case 2:
                        self.check_eligibility(userdata)
                    case 3:
                        self.loan_status(userdata)
                    case 4:
                        self.loan_details(userdata)
                    case 5:
                        self.monthly_emi(userdata)
                    case 6:
                        Loan.interest_rates()
                    case 7:
                        self.repay_loan(userdata)
                    case 8:
                        print("exiting loan menu")
                        return
                    case _:
                        print("invalid choice")
                
                    
                
class Loan(Bank) :
    def apply_loan(self,userdata):
        
            Loan.interest_rates()
            a = int(input("enter the choice you want :"))
            match a:
                case 1:
                    interest = 0.12
                case 2:
                    interest = 0.08
                case 3:
                    interest = 0.085
                case 4:
                    interest = 0.095
                case 5:
                    interest = 0.11
                case 6:
                    interest = 0.1
                case 7:
                    interest = 0.07
                case _:
                    print("invalid request")
                    return
            
            amount = int(input("enter the amount :"))
            if(amount < 10000 or amount > 10000000):
                print("you cant apply for loan above 1 crore or below ten thousand")
            else:
                
                if  userdata[0]["balance"] < 10000:
                    print("Insufficient balance eligibility")
                else:
                    duration = int(input("enter the no of years for which you want to take loan :"))
                    userdata[0].update({"interest" : interest , "loan amount" : amount ,"loan balance" : amount , "status" : "approved" , "duration" : duration})
                    
                
                    print("Loan application submitted successfully")
                    Bank._update()
                    
    def check_eligibility(self,userdata):
         if  userdata[0]["balance"] < 10000:
            print("Insufficient balance eligibility")
            print("not eligible")
         else:
            print("eligible")
            
    def loan_status(self,userdata):
        b =userdata[0].get("status" ,None)
        if b== None :
            print("Not applied for loan")
        else:
            print(b)
            
    def loan_details(self,userdata):
       if "loan amount" not in userdata[0]:
        print("No loan details available")
        return
       else:
         print(f"INTEREST :{userdata[0]['interest']} \nLOAN AMOUNT :{userdata[0]['loan amount']} \nLOAN BALANCE :{userdata[0]['loan balance']} \nSTATUS :{userdata[0]['status']} ")
        
        
    def monthly_emi(self,userdata):
        if "loan amount" not in userdata[0]:
                print("No loan details available")
                return
        else:
            P = userdata[0]["loan amount"]
            R = userdata[0]["interest"] / 12
            N = userdata[0]["duration"] * 12
            emi = (P * R * (1 + R)**N) / ((1 + R)**N - 1)
            
            userdata[0]["emi"] = round(emi,2)

            print("Monthly EMI:", round(emi, 2))
            Bank._update()
                
            
    def repay_loan(self,userdata):
        if "loan amount" not in userdata[0]:
                        print("No loan details available")
                        return
        
        else:
            a= int(input("enter the amount of money you want to repay")) 
            if ( a>0 and a <= userdata[0]["loan amount"] and a <= userdata[0]["loan balance"]):
                userdata[0]["balance"]-=a
                userdata[0]["loan balance"]-=a
                Bank._update()
                print("successfull")
                
            else:
                print("invalid entry")
                    
            
            
    @staticmethod       
    def interest_rates():
        
        print("\n----- LOAN INTEREST RATES -----")
        print("1. Personal Loan    : 12%")
        print("2. Education Loan   : 8%")
        print("3. Home Loan        : 8.5%")
        print("4. Car Loan         : 9.5%")
        print("5. Business Loan    : 11%")
        print("6. Gold Loan        : 10%")
        print("7. Agricultural Loan: 7%")
            
    
                  
                
user = Bank()
user =Loan()
        



while(True) :

    print("press 1 for creating an account :")
    print("press 2 for depositing money in the bank")
    print("press 3 for withdrawing the money from the bank")
    print("press 4 for getting your details")
    print("press 5 for udating your details")
    print("press 6 for deletion of account")
    print("press 7 for loan section")

    a=int(input("tell your response :"))

    match a:
        case 1:
            user.create_account()
        case 2:
            user.deposit_money()
        case 3:
            user.withdraw_money()
        case 4:
            user.get_details()
        case 5:
            user.update_details()
        case 6:
            user.delete_account()
        case 7:
            user.loan_section()
        case 8:
            print("Thank you")
            break
        case _:
            print("Invalid entry")
        
        