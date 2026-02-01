import pygame
import time
import serial

# --------------------------------------------------------------------------
# This script connects to an arduino and sends motor speed commands
# based on input from an Xbox controller.
# to run this, use the terminal and type: python -u xbox_to_arduino.py
# Connect to Arduino (update COM port! The COM port is based on your system)
# --------------------------------------------------------------------------

arduino = serial.Serial('COM5', 115200, timeout=1)
time.sleep(2)

pygame.init()
joystick = pygame.joystick.Joystick(0)
joystick.init()


print("before the loop")

while True:
    pygame.event.pump()

    forward = -joystick.get_axis(1)   # Left stick Y (invert so up = forward)
    turn = joystick.get_axis(0)       # Left stick X
    buttonA = joystick.get_button(0)  # A button
    left_speed = int((forward - turn) * 255)
    right_speed = int((forward + turn) * 255)


    # Also print right-stick X/Y (common axes are 2=X, 3=Y). Keep existing output above.
    rx = joystick.get_axis(2) 
    ry = -joystick.get_axis(3) 
    xedit = int((ry - rx)*255 )
    yedit = int((ry + rx)*255 )

    message = f"{left_speed},{right_speed},{buttonA}\n"
  
    arduino.write(message.encode())
    print(message.strip() + " rx and ry", xedit, yedit)
    

    time.sleep(0.02)



