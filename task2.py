def func2():
    name = input("Enter your name: ")
    last_name = input("Enter your last name: ")
    bio = input("Enter your bio: ")
    username = f"{name[0]}{last_name}"
    new_bio = bio.rstrip()
    full_name = f"{name.title()} {last_name.title()}"
    length = len(new_bio)
    if "I am " in new_bio:
        new_bio1 = new_bio.replace("I am ", "I'm ")
    else: pass
    output_all = f"""
    Full names: {full_name}
    username: {username}
    bio : {new_bio1}
    length of characters in bio : {length}
    """
    print(output_all)
if __name__ == "__main__":
    func2()