
def atm_simulator():
    fixed_amount = 1000
    withdrawal_amount = float(input("Enter the amount you want to withdraw: "))
    if withdrawal_amount <= fixed_amount:
        balance = fixed_amount - withdrawal_amount
        print(f"Withdrawal  successful! Remaining balance: R {balance}")
    elif withdrawal_amount <= 0:
        print(f"Invalid amount! you must withdraw more than R 0.")
    else:
        print("Declined. insufficient funds!")

if __name__ == "__main__":
    atm_simulator()

