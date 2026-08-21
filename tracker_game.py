def tracker_game():
    while True:
        game_score = input("Enter the game score: ").strip().lower()
        if game_score == "stop":
            print("Game session ended")
            break
        else:
            game_score = int(game_score)
            if game_score >= 100:
                print("WOW! That's a new  high score!")
                break
            else:
                print("good try, keep playing!")

if __name__ == "__main__":
    tracker_game()