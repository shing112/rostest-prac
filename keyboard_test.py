import keyboard
from time import sleep
try:
    while True:
        if keyboard.is_pressed('q'):
            print('quit')
            sleep(0.05) 
            break
        elif keyboard.is_pressed('w'):
            print('up')
            sleep(0.1)
        elif keyboard.is_pressed('a'):
            print('left')
            sleep(0.1)
        elif keyboard.is_pressed('s'):
            print('down')
            sleep(0.1)
        elif keyboard.is_pressed('d'):
            print('right')
            sleep(0.1)
except KeyboardInterrupt:
    pass