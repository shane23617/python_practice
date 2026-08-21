def quiz1():
    name = input("Enter your name: ")
    artist = input("Enter the name of the artist you want to see: ")
    band = input("Enter the name of the band you want to see: ")
    print(f"Hey {name.title()}! Your tickets to see {artist.title()} / {band.title()} are booked successfully")

if __name__ == "__main__":
    quiz1()