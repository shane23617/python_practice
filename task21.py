def func1():
    password = input("Enter your password: ").strip()
    first_letter = password[0].upper()
    last_letter = password[-1].upper()
    output = f"Your password starts with {first_letter} and ends with {last_letter}"
    print(output)

if __name__ == "__main__":
    func1()