
import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            data = []
    except Exception as err:
        print(f"An exception occurred: {err}")

    @classmethod
    def _update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))

    @classmethod
    def __account_generate(cls):
        alpha_numeric = random.choices(string.ascii_letters, k=3)
        number = random.choices(string.digits, k=3)
        spchr = random.choices("@#$%^&*", k=1)
        id = alpha_numeric + number + spchr
        random.shuffle(id)
        return "".join(id)

    def create_account(self, name, age, email, pin):
        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "account_no": Bank.__account_generate(),
            "balance": 0
        }

        if info["age"] < 18 or len(str(info["pin"])) != 5:
            return "Sorry you cannot create your account"
        else:
            Bank.data.append(info)
            Bank._update()
            return info

    def deposit_money(self, accnum, pin, depo):
        userdata = [i for i in Bank.data if i["account_no"] == accnum and i["pin"] == int(pin)]

        if not userdata:
            return "Sorry we cant find your account number"
        else:
            if depo > 10000000 or depo < 500:
                return "Sorry you can only deposit the amount between 1 crore and 500"
            else:
                userdata[0]["balance"] += depo
                Bank._update()
                return "Amount submitted successfully"

    def withdraw_money(self, accnum, pin, depo):
        userdata = [i for i in Bank.data if i["account_no"] == accnum and i["pin"] == int(pin)]

        if not userdata:
            return "Sorry we cant find your account number"
        else:
            if userdata[0]["balance"] < depo or depo <= 0:
                return "Invalid request"
            else:
                userdata[0]["balance"] -= depo
                Bank._update()
                return "Amount withdrawn successfully"

    def get_details(self, accnum, pin):
        userdata = [i for i in Bank.data if i["account_no"] == accnum and i["pin"] == int(pin)]

        if not userdata:
            return None
        else:
            return userdata[0]

    def update_details(self, accnum, pin, name, email, new_pin):
        userdata = [i for i in Bank.data if i["account_no"] == accnum and i["pin"] == int(pin)]
        updated = True

        if not userdata:
            return "Sorry we cant find your account number"

        else:
            data1 = {
                "name": name,
                "email": email,
                "pin": new_pin
            }

            if data1["name"] != "":
                userdata[0]["name"] = data1["name"]

            if data1["email"] != "":
                userdata[0]["email"] = data1["email"]

            if data1["pin"] != "":
                if len(data1["pin"]) == 5 and data1["pin"].isdigit():
                    userdata[0]["pin"] = int(data1["pin"])
                else:
                    return "Invalid PIN. PIN must contain 5 digits."

            if updated:
                Bank._update()
                return "Changes made successfully"

    def delete_account(self, accnum, pin):
        userdata = [i for i in Bank.data if i["account_no"] == accnum and i["pin"] == int(pin)]

        if not userdata:
            return "Sorry we cant find your account number"
        else:
            Bank.data.remove(userdata[0])
            Bank._update()
            return "Account removed successfully"

    def loan_section(self, userdata, choice, loan_type=None, amount=0, duration=0, repay=0):

        match choice:
            case 1:
                return self.apply_loan(userdata, loan_type, amount, duration)
            case 2:
                return self.check_eligibility(userdata)
            case 3:
                return self.loan_status(userdata)
            case 4:
                return self.loan_details(userdata)
            case 5:
                return self.monthly_emi(userdata)
            case 6:
                return Loan.interest_rates()
            case 7:
                return self.repay_loan(userdata, repay)
            case _:
                return "Invalid choice"


class Loan(Bank):

    def apply_loan(self, userdata, loan_type, amount, duration):

        Loan.interest_rates()

        rates = {
            1: 0.12,
            2: 0.08,
            3: 0.085,
            4: 0.095,
            5: 0.11,
            6: 0.1,
            7: 0.07
        }

        if loan_type not in rates:
            return "Invalid request"

        interest = rates[loan_type]

        if amount < 10000 or amount > 10000000:
            return "You cant apply for loan above 1 crore or below ten thousand"

        else:
            if userdata[0]["balance"] < 10000:
                return "Insufficient balance eligibility"
            else:
                userdata[0].update({
                    "interest": interest,
                    "loan amount": amount,
                    "loan balance": amount,
                    "status": "approved",
                    "duration": duration
                })

                Bank._update()
                return "Loan application submitted successfully"

    def check_eligibility(self, userdata):
        if userdata[0]["balance"] < 10000:
            return "Insufficient balance eligibility - not eligible"
        else:
            return "Eligible"

    def loan_status(self, userdata):
        b = userdata[0].get("status", None)

        if b is None:
            return "Not applied for loan"
        else:
            return b

    def loan_details(self, userdata):
        if "loan amount" not in userdata[0]:
            return "No loan details available"
        else:
            return {
                "INTEREST": userdata[0]["interest"],
                "LOAN AMOUNT": userdata[0]["loan amount"],
                "LOAN BALANCE": userdata[0]["loan balance"],
                "STATUS": userdata[0]["status"]
            }

    def monthly_emi(self, userdata):
        if "loan amount" not in userdata[0]:
            return "No loan details available"

        else:
            P = userdata[0]["loan amount"]
            R = userdata[0]["interest"] / 12
            N = userdata[0]["duration"] * 12

            emi = (P * R * (1 + R)**N) / ((1 + R)**N - 1)

            userdata[0]["emi"] = round(emi, 2)
            Bank._update()

            return round(emi, 2)

    def repay_loan(self, userdata, a):
        if "loan amount" not in userdata[0]:
            return "No loan details available"

        else:
            if (a > 0 and a <= userdata[0]["loan amount"]
                    and a <= userdata[0]["loan balance"]
                    and a <= userdata[0]["balance"]):
                userdata[0]["balance"] -= a
                userdata[0]["loan balance"] -= a
                Bank._update()
                return "Successful"
            else:
                return "Invalid entry"

    @staticmethod
    def interest_rates():
        return {
            "Personal Loan": "12%",
            "Education Loan": "8%",
            "Home Loan": "8.5%",
            "Car Loan": "9.5%",
            "Business Loan": "11%",
            "Gold Loan": "10%",
            "Agricultural Loan": "7%"
        }


user = Loan()
