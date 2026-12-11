from pygame import *
mixer.init()
class GameSprite(sprite.Sprite):
    # constructor de clase
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        # llamamos al constructor de la clase (Sprite):
        sprite.Sprite.__init__(self)

        # cada objeto debe almacenar una propiedad image
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        # cada objeto debe almacenar la propiedad rect en la cual está inscrito
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    # método que dibuja al personaje en la ventana
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))




class player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()

        if keys[K_UP] and self.rect.y > 5 :
            self.rect.y -= 7
        if keys[K_DOWN] and self.rect.y < 400 :
            self.rect.y += 7 

    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5 :
            self.rect.y -= 7
        if keys[K_s] and self.rect.y < win_height - 80 :
            self.rect.y += 7 
Raqueta1 = player("raqueta.png", 0, 100, 30, 200, 3)
Raqueta2 = player("raqueta.png", 650, 100, 30, 200, 3)
ball = GameSprite("pelota.png", 50, 225, 50, 50, 0)

speed_x = 4
speed_y = 4

win_witdh = 700

#alto de la pantalla
win_height = 500

window = display.set_mode((win_witdh,win_height))
background = transform.scale(image.load('fondo.png'), (win_witdh,win_height))
game = True
FPS = 60
clock = time.Clock()
Finish = False
while game:
    #identifica el tipo de evento
    for e in event.get():
        #si el evento es darle click al tache rojo se cierra el ciclo de juego
        if e.type == QUIT:
            game = False
    if e.type == MOUSEBUTTONDOWN and Finish==True:
        Finish = False
    if Finish != True:
        window.blit(background,(0, 0))
        Raqueta1.reset()
        Raqueta2.reset()
        ball.reset()
        Raqueta1.update_r()
        Raqueta2.update_l()
        ball.rect.y += speed_y
        ball.rect.x += speed_x

        if sprite.collide_rect(Raqueta1, ball) or sprite.collide_rect(Raqueta2, ball):
            speed_x *= -1
            speed_y *= 1
        if ball.rect.y > win_height-50 or ball.rect.y < 0:
            speed_y *= -1

        if ball.rect.x > 700 :

            Finish == True
            window.blit(transform.scale(image.load('victoria_izquierda.png'), (700, 500)), (0,0))
        if  ball.rect.x < 0:
            Finish == True
            window.blit(transform.scale(image.load('victoria_derecha.png'), (700, 500)), (0,0))
    #actualizar el fondo de la pantalla
    display.update()

    #los fps por segundo en los que se actualiza los pixeles
    clock.tick(FPS)

