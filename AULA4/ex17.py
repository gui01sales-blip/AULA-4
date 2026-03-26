import time 
import winsound

cont = 20
while cont >= 0:
    print(cont)
    cont -= 1 
    time.sleep(1)
    winsound.Beep(3000, 3000)
print('boomm')
winsound.Beep(3000, 3000)