from Menu import run_menu
from flappyBird import run_game
if __name__ == "__main__":
    while True:
        player_name = run_menu()  
        if not player_name:       
            break
        result = run_game(player_name)  
        if result != "menu":          
            break