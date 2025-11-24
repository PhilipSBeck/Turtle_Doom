import cydoomgeneric as cdg
import turtle
import time

resx = 640
resy = 400
start_time = time.time()

pixel_size = 15

#Turtle stuff
screen = turtle.Screen()
screen.setup(resx, resy)
turtle.speed(0)
turtle.hideturtle()
turtle.pensize(pixel_size)
turtle.tracer(False)
screen = turtle.Screen()
screen.listen()
screen.delay(0)

keys = []

def up_pressed():
    keys.append((1,cdg.Keys.UPARROW))
def up_released():
    keys.append((0,cdg.Keys.UPARROW))
def down_pressed():
    keys.append((1,cdg.Keys.DOWNARROW))
def down_released():
    keys.append((0,cdg.Keys.DOWNARROW))
def left_pressed():
    keys.append((1,cdg.Keys.LEFTARROW))
def left_released():
    keys.append((0,cdg.Keys.LEFTARROW))
def right_pressed():
    keys.append((1,cdg.Keys.RIGHTARROW))
def right_released():
    keys.append((0,cdg.Keys.RIGHTARROW))
def strafe_L_pressed():
    keys.append((1,cdg.Keys.STRAFE_L))
def strafe_L_released():
    keys.append((0,cdg.Keys.STRAFE_L))
def strafe_R_pressed():
    keys.append((1,cdg.Keys.STRAFE_R))
def strafe_R_released():
    keys.append((0,cdg.Keys.STRAFE_R))
def Fire_pressed():
    keys.append((1,cdg.Keys.FIRE))
def Fire_released():
    keys.append((0,cdg.Keys.FIRE))
def Use_pressed():
    keys.append((1,cdg.Keys.USE))
def Use_released():
    keys.append((0,cdg.Keys.USE))
def RShift_pressed():
    keys.append((1,cdg.Keys.RSHIFT))
def RShift_released():
    keys.append((0,cdg.Keys.RSHIFT))
def Enter_pressed():
    keys.append((1,cdg.Keys.ENTER))
def Enter_released():
    keys.append((0,cdg.Keys.ENTER))
def Escape_pressed():
    keys.append((1,cdg.Keys.ESCAPE))
def Escape_released():
    keys.append((0,cdg.Keys.ESCAPE))
    

screen.onkeypress(up_pressed, "Up")
screen.onkeyrelease(up_released, "Up")
screen.onkeypress(down_pressed, "Down")
screen.onkeyrelease(down_released, "Down")
screen.onkeypress(left_pressed, "Left")
screen.onkeyrelease(left_released, "Left")
screen.onkeypress(right_pressed, "Right")
screen.onkeyrelease(right_released, "Right")
screen.onkeypress(strafe_L_pressed, ",")
screen.onkeyrelease(strafe_L_released, ",")
screen.onkeypress(strafe_R_pressed, ".")
screen.onkeyrelease(strafe_R_released, ".")
screen.onkeypress(Fire_pressed, "Control_L")
screen.onkeyrelease(Fire_released, "Control_L")
screen.onkeypress(Use_pressed, "space")
screen.onkeyrelease(Use_released, "space")
screen.onkeypress(RShift_pressed, "Shift_R")
screen.onkeyrelease(RShift_released, "Shift_R")
screen.onkeypress(Enter_pressed, "Return")
screen.onkeyrelease(Enter_released, "Return")
screen.onkeypress(Escape_pressed, "Escape")
screen.onkeyrelease(Escape_released, "Escape")

# Required functions
def draw_frame(pixels: np.ndarray) -> None:
    row = int(resy/2)
    for i in range(0, len(pixels), pixel_size):
        pixel_row = pixels[i]
        column = int(-resx/2)
        turtle.penup()
        turtle.goto(column,row)
        turtle.pendown()
        for j in range(0,len(pixel_row), pixel_size):
            pixel = pixel_row[j]
            turtle.goto(column,row)
            turtle.pencolor(float(pixel[2])/255.0,float(pixel[1])/255.0,float(pixel[0])/255.0)
            column += pixel_size
        row -= pixel_size
        #turtle.update()
    turtle.update()

def get_key() -> Optional[tuple[int, int]]:
    global keys
    if len(keys) == 0:
        return None
    else:
        return keys.pop(0)

# Optional functions
def sleep_ms(ms: int) -> None:
    time.sleep(float(ms)/1000.0)

def set_window_title(t: str) -> None:
    return "Turtle Doom"

def get_ticks_ms() -> int:
    return int((time.time()- start_time)*1000)

print("calling init")
cdg.init(resx,
    resy,
    draw_frame,
    get_key,
    sleep_ms,
    get_ticks_ms)

print("init called")
cdg.main(argv=["doom1.wad"])  # Optional parameter argv=[...]
print("running")
