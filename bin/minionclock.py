#!/usr/bin/python3

import time 
from PIL import Image, ImageDraw, ImageFont 
from datetime import datetime 
import math

import digitalio
import board

from adafruit_rgb_display.rgb import color565
from adafruit_rgb_display import st7789

# Configuration for CS and DC pins for Raspberry Pi
cs_pin = digitalio.DigitalInOut(board.CE0)
dc_pin = digitalio.DigitalInOut(board.D25)
reset_pin = None
BAUDRATE = 64000000  # The pi can be very fast!
# Create the ST7789 display:
display = st7789.ST7789(
    board.SPI(),
    cs=cs_pin,
    dc=dc_pin,
    rst=reset_pin,
    baudrate=BAUDRATE,
    width=240,
    height=240,
    x_offset=0,
    y_offset=80,
    rotation=270
)

backlight = digitalio.DigitalInOut(board.D22)
backlight.switch_to_output()
backlight.value = True
buttonA = digitalio.DigitalInOut(board.D23)
buttonB = digitalio.DigitalInOut(board.D24)
buttonA.switch_to_input()
buttonB.switch_to_input()


width = display.width
height = display.height
#width = 250
#height = 250
image = Image.new("RGB", (width, height))
draw = ImageDraw.Draw(image)
draw.rectangle((0, 0, width, height), outline=0, fill=0)

# Define some constants to allow easy resizing of shapes.
padding = +10
top = padding
bottom = height - padding
# Move left to right keeping track of the current x position for drawing shapes.
x = 0


# Load default font.
font = ImageFont.load_default()

def update_clock(i: Image):
    padding = +20
    h=image.height
    w=image.width
    top = padding
    bottom = h - padding
    draw = ImageDraw.Draw(image)
   
    draw.rectangle((0, 0, w, h), outline=0, fill=0)
    t=datetime.now()
    center=((bottom-top)/2)+padding
    linefill=(255, 0, 0, 255)
    eyefill=(255, 255, 255, 255)
    ballfill=(20, 120, 255, 255)
    h=t.hour
    m=t.minute
    ml = 35 #fix later
    hl = 25
    a = 90.0 - (m / 60.0) * 360.0
    r = a * math.pi / 180.0
    mx = int(math.cos(r) * ml)
    my = -int(math.sin(r) * ml)
    
    a = 90.0 - ((h + (m/60) )/ 12.0) * 360.0
    r = a * math.pi / 180.0
    hx = int(math.cos(r) * hl)
    hy = -int(math.sin(r) * hl)
 
    print(h, ":" ,m)
    draw.ellipse((top, top+center*.6, bottom, bottom-center*.6), fill = eyefill, outline =0, width=1)
    #draw.ellipse((top, top+center/2, bottom, bottom-center/2), fill = eyefill, outline =0, width=1)
    draw.ellipse((top+center*.6, top+center*.6, bottom-center*.6, bottom-center*.6), fill = ballfill, outline=0, width=1)
    draw.line([center,center,center+mx,center+my], fill=linefill, width=3)
    draw.line([center,center,center+hx,center+hy], fill=linefill, width=5)
    draw.ellipse((top+center*.75, top+center*.75, bottom-center*.75, bottom-center*.75), fill=(0,0,0,125), outline=ballfill, width=1)

def draw_clock(t: datetime):
    center=((bottom-top)/2)+padding
    linefill=(100, 75, 0, 128)
    h=t.hour
    m=t.minute
    ml = (center - padding) * 0.9 #fix later
    hl = (center - padding) * 0.6
    a = 90.0 - (m / 60.0) * 360.0
    r = a * math.pi / 180.0
    mx = int(math.cos(r) * ml)
    my = -int(math.sin(r) * ml)
    
    a = 90.0 - ((h + (m/60) )/ 12.0) * 360.0
    r = a * math.pi / 180.0
    hx = int(math.cos(r) * hl)
    hy = -int(math.sin(r) * hl)
 
    print(h, ":" ,m)
    draw.ellipse((top, top, bottom, bottom), fill = 0, outline =linefill, width=2)
    draw.line([center,center,center+mx,center+my], fill=linefill, width=3)
    draw.line([center,center,center+hx,center+hy], fill=linefill, width=4)


while True:
    try:
        update_clock(image)
        display.image(image)
        #display.show()
        time.sleep(1.0)


    
    except Exception as e:
        print(e)
