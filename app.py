
import streamlit as st
from bank import user

st.set_page_config(page_title="Bank Management System", page_icon="🏦")

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Get Details",
        "Update Details",
        "Delete Account",
        "Loan Section"
    ]
)

st.subheader(menu)


# CREATE ACCOUNT
if menu == "Create Account":

    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", min_value=0, step=1)
    email = st.text_input("Enter your email")
    pin = st.text_input("Enter your 5 digit PIN", type="password")

    if st.button("Create Account"):

        if not name or not email or not pin.isdigit() or len(pin) != 5:
            st.error("Please enter valid details")
        else:
            result = user.create_account(name, age, email, pin)

            if isinstance(result, dict):
                st.success("Account created successfully")
                st.write("Account Details")
                st.write(result)
            else:
                st.error(result)


# ACCOUNT AUTHENTICATION
else:

    accnum = st.text_input("Enter your account number")
    pin = st.text_input("Enter your PIN", type="password")

    if menu == "Deposit Money":

        amount = st.number_input("Enter deposit amount", min_value=0, step=500)

        if st.button("Deposit"):
            if pin.isdigit() and accnum:
                result = user.deposit_money(accnum, pin, amount)
                st.success(result) if "successfully" in result else st.error(result)
            else:
                st.error("Enter valid account details")


    elif menu == "Withdraw Money":

        amount = st.number_input("Enter withdrawal amount", min_value=0)

        if st.button("Withdraw"):
            if pin.isdigit() and accnum:
                result = user.withdraw_money(accnum, pin, amount)
                st.success(result) if "successfully" in result else st.error(result)
            else:
                st.error("Enter valid account details")


    elif menu == "Get Details":

        if st.button("Get Details"):
            if pin.isdigit() and accnum:
                result = user.get_details(accnum, pin)

                if result:
                    st.success("Account found")
                    details = result.copy()
                    details.pop("pin", None)
                    st.json(details)
                else:
                    st.error("Account not found")
            else:
                st.error("Enter valid account details")


    elif menu == "Update Details":

        name = st.text_input("Enter new name")
        email = st.text_input("Enter new email")
        new_pin = st.text_input("Enter new PIN", type="password")

        if st.button("Update Details"):
            if pin.isdigit() and accnum:
                result = user.update_details(accnum, pin, name, email, new_pin)

                if "successfully" in result:
                    st.success(result)
                else:
                    st.error(result)
            else:
                st.error("Enter valid account details")


    elif menu == "Delete Account":

        st.warning("Are you sure you want to delete your account?")

        if st.button("Delete Account"):
            if pin.isdigit() and accnum:
                result = user.delete_account(accnum, pin)

                if "successfully" in result:
                    st.success(result)
                else:
                    st.error(result)
            else:
                st.error("Enter valid account details")


    # LOAN SECTION
    elif menu == "Loan Section":

        st.subheader("Loan Services")

        choice = st.selectbox(
            "Choose loan service",
            [
                "Apply for a loan",
                "Check loan eligibility",
                "Check loan status",
                "View loan details",
                "Calculate monthly EMI",
                "Check interest rate",
                "Repay loan"
            ]
        )

        if choice == "Apply for a loan":

            loan_type = st.selectbox(
                "Select loan type",
                [
                    "Personal Loan",
                    "Education Loan",
                    "Home Loan",
                    "Car Loan",
                    "Business Loan",
                    "Gold Loan",
                    "Agricultural Loan"
                ]
            )

            loan_types = {
                "Personal Loan": 1,
                "Education Loan": 2,
                "Home Loan": 3,
                "Car Loan": 4,
                "Business Loan": 5,
                "Gold Loan": 6,
                "Agricultural Loan": 7
            }

            amount = st.number_input("Enter loan amount", min_value=0)
            duration = st.number_input("Enter duration in years", min_value=1, step=1)

        elif choice == "Repay loan":

            repay = st.number_input("Enter repayment amount", min_value=0)

        if st.button("Submit"):

            if not accnum or not pin.isdigit():
                st.error("Enter valid account details")

            else:
                userdata = user.authenticate(accnum, pin)

                if not userdata:
                    st.error("Account not found")

                else:

                    if choice == "Apply for a loan":
                        result = user.apply_loan(
                            userdata,
                            loan_types[loan_type],
                            amount,
                            duration
                        )

                    elif choice == "Check loan eligibility":
                        result = user.check_eligibility(userdata)

                    elif choice == "Check loan status":
                        result = user.loan_status(userdata)

                    elif choice == "View loan details":
                        result = user.loan_details(userdata)

                    elif choice == "Calculate monthly EMI":
                        result = user.monthly_emi(userdata)

                    elif choice == "Check interest rate":
                        result = user.interest_rates()

                    elif choice == "Repay loan":
                        result = user.repay_loan(userdata, repay)

                    if isinstance(result, dict):
                        st.json(result)
                    elif isinstance(result, (int, float)):
                        st.success(f"Monthly EMI: ₹{result}")
                    elif result == "Eligible" or result == "Successful":
                        st.success(result)
                    elif result == "approved":
                        st.success(result)
                    else:
                        st.info(result)
