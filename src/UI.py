import pygame as pg
pg.init()

class Button:
    
    
   

    def __init__(self, surface: pg.Surface,  center: tuple[int, int],size_button:tuple[int,int], text: str,font_size:int,Color: str = "#A1E727", click_sound=None):
        self.surface = surface
        self.x = center[0] - size_button[0] // 2
        self.y = center[1] - size_button[1] // 2
        self.COLOR = Color
        self.hover_active = False

        self.rect = pg.Rect(self.x, self.y, size_button[0], size_button[1])
        self.hover_rect = pg.Rect(self.x - 5, self.y - 5, size_button[0] + 10, size_button[1] + 10)

        if click_sound:
            self.click_sound = pg.mixer.Sound(click_sound)
        else:
            self.click_sound = None

        if len(text) < 10:
            font_sizeHover=font_size+5
        else:
            font_size-=10
            font_sizeHover=font_size+5
        FONT = [
        pg.font.Font("Assets/Fonts/FlappyBirdRegular-9Pq0.ttf", font_size),
        pg.font.Font("Assets/Fonts/FlappyBirdRegular-9Pq0.ttf", font_sizeHover),
    ]
        self.text_surf = FONT[0].render(text, True, self.COLOR)
        self.text_rect = self.text_surf.get_rect()
        self.text_rect.center = center

        self.hover_text_surf = FONT[1].render(text, True, self.COLOR)
        self.hover_text_rect = self.hover_text_surf.get_rect()
        self.hover_text_rect.center = center


    def update(self):
        x, y = pg.mouse.get_pos()

        if self.rect.collidepoint(x, y):
            self.hover_active = True
        else:
            self.hover_active = False

    def draw(self):
        if self.hover_active:
            pg.draw.rect(self.surface, self.COLOR, self.hover_rect, 2, 20)
            self.surface.blit(self.hover_text_surf, self.hover_text_rect)
        else:
            pg.draw.rect(self.surface, self.COLOR, self.rect, 2, 20)
            self.surface.blit(self.text_surf, self.text_rect)
    def is_clicked(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:  
            if self.rect.collidepoint(event.pos):
                if self.click_sound:
                    self.click_sound.play()

class InputBox:
    
    FONT = pg.font.Font("Assets/Fonts/FlappyBirdRegular-9Pq0.ttf", 50)
    COLOR_ACTIVE = pg.Color("#A44A26")
    COLOR_INACTIVE = pg.Color("#6666664E")
    TEXT_COLOR = pg.Color("white")
    click_sound_box = pg.mixer.Sound("Assets/Sounds/button-click(chosic.com).mp3")
    def __init__(self,surface,center:tuple[int ,int],placeholder="Enter your name..."):
        self.surface=surface
        self.w=350
        self.h=80
        self.x=center[0]-self.w//2
        self.y=center[1]-self.h//2

        self.rect = pg.Rect(self.x, self.y,self.w, self.h)

        
        self.active = False
        self.text_namePlayer = ""
        self.placeholder = placeholder
    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.click_sound_box.play()
                self.active = True
            else:
                self.active = False
        if event.type == pg.KEYDOWN:
            if self.active:      
                print(self.text_namePlayer)
                if event.key == pg.K_BACKSPACE:
                    self.text_namePlayer = self.text_namePlayer[:-1]
                else:
                    self.text_namePlayer += event.unicode
    def draw(self):
        if self.active:
            color = self.COLOR_ACTIVE
        else:
            color = self.COLOR_INACTIVE

        pg.draw.rect(self.surface, color, self.rect, 5, 20)

        if self.text_namePlayer != "":
            text_surf = self.FONT.render(self.text_namePlayer, True, self.TEXT_COLOR)
        else:
            text_surf = self.FONT.render(self.placeholder, True, self.TEXT_COLOR)

        text_rect = text_surf.get_rect()
        text_rect.center = self.rect.center

        self.surface.blit(text_surf, text_rect)
