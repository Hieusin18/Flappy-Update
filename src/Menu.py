import sys
import pygame as pg
from UI import Button, InputBox
from dataFlappyBird import get_top_scores,save_player

WIDTH_MENU, HEIGHT_MENU = 400, 600

pg.init()
surface = pg.display.set_mode((WIDTH_MENU, HEIGHT_MENU))
pg.display.set_caption("Flappy Bird Menu")
background_image=pg.image.load("Assets/Images/background-night.png")
background_image=pg.transform.scale(background_image,(WIDTH_MENU, HEIGHT_MENU))
FONT = pg.font.Font("Assets/Fonts/FlappyBirdRegular-9Pq0.ttf", 40)
cup_img = pg.image.load("Assets/Images/cup.png").convert_alpha()
cup_img = pg.transform.scale(cup_img, (40, 40))

buttons = [
    Button(surface, (WIDTH_MENU // 2, 200),(300,80), "START",65,"#A1E727","Assets/Sounds/button-click(chosic.com).mp3"),
    Button(surface, (WIDTH_MENU // 2, 350),(300,80), "LEADERBOARD",65,"#A1E727","Assets/Sounds/button-click(chosic.com).mp3"),
    Button(surface, (WIDTH_MENU // 2, 500), (300,80),"QUIT",65,"#A1E727","Assets/Sounds/button-click(chosic.com).mp3"),
]
input_box = InputBox(surface, (WIDTH_MENU // 2, 100))

def update():
    for button in buttons:
        button.update()

def draw_main_menu():
    surface.blit(background_image,(0,0))
    input_box.draw()
    for button in buttons:
        button.draw()

def draw_leaderboard():
        surface.blit(background_image, (0, 0))
        
    
        overlay = pg.Surface((WIDTH_MENU - 80, HEIGHT_MENU - 110), pg.SRCALPHA)
        overlay.fill((0, 0, 0, 160)) 
        surface.blit(overlay, (40, 60))

       
        title = FONT.render("LEADERBOARD", True, "#27DDE7")
        title_x = WIDTH_MENU // 2 - title.get_width() // 2
        title_y = 70
        surface.blit(title, (title_x, title_y))

       
        surface.blit(cup_img, (title_x - 50, title_y - 5))
        surface.blit(cup_img, (title_x + title.get_width() + 10, title_y - 5))
        
        top_scores = get_top_scores(10)
        y = 180

        if not top_scores:
            no_data = FONT.render("No data available", True, (200, 200, 200))
            surface.blit(no_data, (WIDTH_MENU // 2 - no_data.get_width() // 2, y))
        else:
            rank_text = FONT.render("RANK", True, (135, 206, 235))
            user_text = FONT.render("USER", True, (135, 206, 235))
            score_text =FONT.render("SCORE", True, (135, 206, 235))
            
            surface.blit(rank_text, (70, 120))
            surface.blit(user_text, (150, 120))
            surface.blit(score_text, (290, 120))
               
            y = 150

            for rank, (name, score) in enumerate(top_scores, start=1):
                if rank == 1:
                    color = (255, 215, 0)
                elif rank == 2:
                    color = (192, 192, 192)
                elif rank == 3:
                    color = (205, 127, 50)
                else:
                    color = (255, 255, 255)

                rank_render = FONT.render(str(rank), True, color)
                name_render = FONT.render(name, True, color)
                score_render = FONT.render(str(score), True, color)

                surface.blit(rank_render, (80, y))
                surface.blit(name_render, (150, y))
                surface.blit(score_render, (320, y))
                y += 40

        back_text = FONT.render("Press ESC to return", True, (255, 255, 0))
        surface.blit(back_text, (WIDTH_MENU // 2 - back_text.get_width() // 2, HEIGHT_MENU - 57))
def run_menu():
    
    player_name = ""
    menu_state = "main"
    running = True

    while running:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if menu_state == "main":
                input_box.handle_event(e)
                # if e.type == pg.KEYDOWN and e.key == pg.K_RETURN and input_box.active:
                #     player_name = input_box.text_namePlayer
                #     save_player(player_name)
                if e.type == pg.MOUSEBUTTONDOWN:
                    x, y = e.pos
                    if buttons[0].rect.collidepoint(x, y):  
                        buttons[0].click_sound.play()
                        if input_box.text_namePlayer.strip():
                            save_player(input_box.text_namePlayer)
                            return input_box.text_namePlayer
                    elif buttons[1].rect.collidepoint(x, y):  
                        buttons[1].click_sound.play()
                        menu_state = "LEADERBOARD"
                    elif buttons[2].rect.collidepoint(x, y):  
                        buttons[2].click_sound.play()
                        pg.quit()
                        sys.exit()
            elif menu_state == "LEADERBOARD":
                if e.type == pg.KEYDOWN and e.key == pg.K_ESCAPE:
                    menu_state = "main"

        update()
        draw_main_menu() if menu_state == "main" else draw_leaderboard()
        pg.display.flip()

    