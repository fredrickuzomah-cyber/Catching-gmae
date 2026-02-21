import pgzrun,random,pyautogui
game_over = False
score=0
WIDTH,HEIGHT=pyautogui.size()
print(pyautogui.size())
captain=Actor('captain')
captain.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
spiderman=Actor("spiderman")
spiderman.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
venom=Actor("venom")
venom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
print("spiderman")
message=("Catch venom and dont run in to captain america!")
def draw():

    screen.blit("spidermanbg.jpg",(0,0))
    spiderman.draw()
    venom.draw()
    captain.draw()
    screen.draw.text(message,(50,50))
    screen.draw.text("score="+str(score),(55,80))
def update():
    global message,score
    if game_over== False:
        if keyboard.left:
            spiderman.x-=10
        if keyboard.right:
            spiderman.x+=10
        if keyboard.up:
            spiderman.y-=10
        if keyboard.down:
            spiderman.y+=10

        if spiderman.colliderect(venom):
            message=("You caught venom!")
            venom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            swing_image()
            spiderman.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            captain.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            score=score+10
    
        elif spiderman.colliderect(captain):
            message=("You have been caught captain america!")
            captain.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            venom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
          
            swing_image()
            spiderman.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            score=score-10
        else:
            message="Try catching venom and avoid catching captain"
def original_image():
      spiderman.image="spiderman"
def swing_image():
    spiderman.image="swinging_spiderman"
    clock.schedule(original_image,2)
def game_end():
    global message,game_over
    game_over=True
    print('Game over')
    if score >= 100:
        message='You have done a great job!'
    elif score >= 50:
        message='It was a good game!'
    else:
        message='Try again'
clock.schedule(game_end,45.0)
pgzrun.go()