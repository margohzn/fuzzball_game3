import os 
os.environ["SDL_VIDEO_WINDOW_POS"] = f"{100},{100}"

import pgzrun 
import random 

#setting screen width and height 
WIDTH = 900
HEIGHT = 600

platform_speed = 3
platform_gap = 0
platform_timer = 0 
startx = WIDTH + 300


#creating game characters 
fuzzball = Actor("character")
fuzzball.pos = (100,300)

obstical = Actor("obstical")
reward = Actor("reward")

image_plt = ["plt1", "plt2", "plt3", "plt5"]
platforms = []
timer = []

def create_platform():
    plt1 = Actor(random.choice(image_plt))
    plt1.pos = (startx, random.randint(200,500))
    platforms.append(plt1)

#fonction draw  
def draw():
    screen.clear()
    #setting background image 
    screen.blit("background", (0,0))
    
    #displaying character 
    fuzzball.draw()

    for platform in platforms:
        platform.draw()


def update():
    global platform_gap, platform_speed, platform_timer

    platform_timer += 1 
    if platform_timer > 150:
        create_platform()
        platform_timer = 0
    
    #moving platform from right to left
    for platfrom in platforms:
        platfrom.x -= platform_speed

    #removing off out of screen 
    platforms[:] = [platform for platform in platforms if platform.x > -platform.width]

pgzrun.go()