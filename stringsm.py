def func1():
    name = input("Enter your name: ").strip()
    surname = input("Enter your surname: ").strip()
    username = f"{name[0]}{surname}"
    print(f"here is your email address {username.lower()}@myturf.ul.ac.za")
if __name__ == "__main__":
    func1()
