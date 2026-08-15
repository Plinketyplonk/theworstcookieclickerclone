import pygame as p

p.init()

screen = p.display.set_mode((1000, 1000))

p.display.set_caption("Reptillion Slave Simulator")

clock = p.time.Clock()

running = True

lose = False

total_time = 0
eggs = 0

egg_pos = (50, 100)
egg_size = (200, 200)

music_vol = 0.01
mus_pos = (0, 900)
mus_size = (100, 100)

dino_size = (200,100)

font = p.font.SysFont("arial", 20)



import os, sys

def resource_path(relative_path): # used so program can be built
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)



textures = {
    "bg" : p.transform.scale(p.image.load(resource_path("textures/background.jpg")), (1000, 1000)),
    "egg" : p.transform.scale(p.image.load(resource_path("textures/eggv.jpg")), egg_size),
    "icon" : p.transform.scale(p.image.load(resource_path("textures/eggv.jpg")), (32, 32)),
    "music" : p.transform.scale(p.image.load(resource_path("textures/music.png")), (80, 80)),
    "doom" : p.transform.scale(p.image.load(resource_path("textures/doom.jpg")), (300, 300)),
    "loser" : p.transform.scale(p.image.load(resource_path("textures/dead.jpg")), (1000, 1000))
}

sounds = {
    "egg" : p.mixer.Sound(resource_path("sounds/crack.mp3")),
    "buy" : p.mixer.Sound(resource_path("sounds/kaching.mp3")),
    "NO" : p.mixer.Sound(resource_path("sounds/NO.mp3"))
}

p.display.set_icon(textures["icon"])



class dinosaur:
    def __init__(self, name, pos, texture, cost, eggyield):
        self.name = name
        self.pos = pos
        self.txt = p.transform.scale(texture, dino_size)
        self.cost = cost
        self.ey = eggyield
        self.owned = 0

    def buy(self):
        global eggs
        if p.Rect(self.pos, dino_size).collidepoint(p.mouse.get_pos()):
            if eggs >= self.cost:
                eggs -= self.cost
                self.cost = round(self.cost * 1.1)
                self.owned += 1
                sounds["buy"].play()
            else: # u poor af lmao
                sounds["NO"].play()

def dino_make_egg(eggs, total_time, time):
    global lose, running
    total_time += time
    new_eggs = eggs

    if total_time >= 1000 and eggs < 20000:
        for dino in dinosaurs:
            new_eggs += dino.ey * dino.owned
        total_time = 0
    elif total_time >= 5000 and total_time < 10000:
        lose = True
        p.mixer.music.stop()
    elif total_time >= 10000:
        running = False

    return new_eggs, total_time


dinosaurs = [
    dinosaur("chicken", (500, 50), p.image.load(resource_path("textures/chicken.jpg")), 10, 1000),
    dinosaur("raptor", (500, 180), p.image.load(resource_path("textures/raptor.jpg")), 250, 2),
    dinosaur("Pbird!", (500, 310), p.image.load(resource_path("textures/bird.jpg")), 1000, 6),
    dinosaur("Trike", (500, 460), p.image.load(resource_path("textures/trike.jpg")), 2500, 20),
    dinosaur("RexT", (500, 600), p.image.load(resource_path("textures/rex.jpg")), 5000, 64),
    dinosaur("diplo", (500, 740), p.image.load(resource_path("textures/diplo.jpg")), 7500, 80),
    dinosaur("bronto", (500, 880), p.image.load(resource_path("textures/bronto.jpg")), 15000, 120)
    ]

def render():
    screen.blit(textures["bg"], (0,0))

    #screen.fill((150,20,5))

    screen.blit(textures["egg"], egg_pos)

    screen.blit(font.render(str(eggs), True, (0,0,0)), (egg_pos[0], egg_pos[1] - 24))

    for dino in dinosaurs:
        screen.blit(dino.txt, dino.pos)
        screen.blit(font.render(("Cost: " + str(dino.cost)), True, (0,0,0)), (dino.pos[0] + 210, dino.pos[1] + 5))
        screen.blit(font.render(("Owned: " + str(dino.owned)), True, (0,0,0)), (dino.pos[0] + 210, dino.pos[1] + 35))
        screen.blit(font.render(str(dino.name), True, (0,0,0)), (dino.pos[0], dino.pos[1] - 25))

    screen.blit(textures["music"], mus_pos)

    if eggs >= 20000:
        screen.blit(textures["doom"], (100,450))
    if lose:
        screen.blit(textures["loser"], (0,0))

    p.display.flip()



def egg_click():
    global eggs
    if p.Rect(egg_pos, egg_size).collidepoint(p.mouse.get_pos()):
        eggs += 1
        sounds["egg"].play()



def music_click():
    global music_vol, mus_pos, textures, mus_size
    if p.Rect(mus_pos, mus_size).collidepoint(p.mouse.get_pos()):
        music_vol += 0.05
        p.mixer.music.set_volume(music_vol)

        newsize = (textures["music"].get_size()[0] * 1.1, textures["music"].get_size()[1] * 1.1)
        mus_size = newsize
        textures["music"] = p.transform.scale(textures["music"], newsize)

        mus_pos = (mus_pos[0], 1000 - newsize[1])




p.mixer.music.load(resource_path("sounds/torture.mp3"))
p.mixer.music.set_volume(music_vol)
p.mixer.music.play(999999999)

while running:
    time = clock.tick(60)
    for ev in p.event.get():
        if ev.type == p.QUIT:
            running = False
        
        elif ev.type == p.MOUSEBUTTONDOWN:
            egg_click()
            music_click()
            for dino in dinosaurs:
                dino.buy()

    render()
    eggs, total_time = dino_make_egg(eggs, total_time, time)

p.quit()