from machine import I2C, Pin, PWM, ADC
from DIYables_MicroPython_LCD_I2C import LCD_I2C
import utime
import time

buzzer = PWM(Pin(12))


def start_beep():
    buzzer.freq(400)
    buzzer.duty_u16(12000)
    utime.sleep_ms(100)
    buzzer.freq(500)
    utime.sleep_ms(100)
    buzzer.freq(600)
    utime.sleep_ms(100)
    buzzer.duty_u16(0)


def beep():
    buzzer.freq(400)
    buzzer.duty_u16(12000)
    utime.sleep_ms(100)
    buzzer.freq(500)
    utime.sleep_ms(100)
    buzzer.duty_u16(0)

def end_beep():
    buzzer.freq(600)
    buzzer.duty_u16(12000)
    utime.sleep_ms(100)
    buzzer.freq(500)
    utime.sleep_ms(100)
    buzzer.freq(400)
    utime.sleep_ms(100)
    buzzer.duty_u16(0)

# The I2C address of your LCD (Update if different)
I2C_ADDR = 0x27  # Use the address found using the I2C scanner

# Define the number of rows and columns on your LCD
LCD_ROWS = 2
LCD_COLS = 16

running = True
relayOn = False

int_temp = ADC(4)

relay = Pin(15, Pin.OUT)
relay.low()
button_left = Pin(11, Pin.IN, Pin.PULL_UP)
button_right = Pin(10, Pin.IN, Pin.PULL_UP)
button1 = Pin(14, Pin.IN, Pin.PULL_UP)
button2 = Pin(13, Pin.IN, Pin.PULL_UP)
curr_screen = 0 # 0 = welcome screen 1 = welcome2 2 = time via ntp
# Initialize I2C
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)

# Initialize LCD
lcd = LCD_I2C(i2c, I2C_ADDR, LCD_ROWS, LCD_COLS)

# Setup function
lcd.backlight_on()
lcd.clear()

print(time.localtime)

# Main loop function
while running == True:
    

    if curr_screen == 0:
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("EnvOS")
        lcd.set_cursor(0, 1) 
        lcd.print("V1")
        start_beep()
        utime.sleep(2)
        lcd.clear()
        curr_screen = 1
    elif curr_screen == 1:
        lcd.set_cursor(0, 0)
        lcd.print("Menu")
        lcd.set_cursor(0, 1)
        lcd.print("Temp >")
    elif curr_screen == 2:
        adc_value = int_temp.read_u16()
        voltage = (3.3 / 65535) * adc_value
        temperature_c = 27 - (voltage - 0.706) / 0.001721
        lcd.set_cursor(0, 0)
        lcd.print("Int temp")
        lcd.set_cursor(0, 1)
        lcd.print("{:.2f}C".format(temperature_c))
    elif curr_screen == 3:
        lcd.set_cursor(0, 0)
        lcd.print("Menu")
        lcd.set_cursor(0, 1)
        lcd.print("< Help")
    elif curr_screen == 4:
        lcd.set_cursor(0, 0)
        lcd.print("EnvOS Alpha")
        lcd.set_cursor(0, 1)
        lcd.print("V1")
    elif curr_screen == 6:
        lcd.set_cursor(0, 0)
        lcd.print("Menu")
        lcd.set_cursor(0, 1)
        lcd.print("< Relay >")
    elif curr_screen == 7:
        lcd.set_cursor(0, 0)
        lcd.print("Relay ON >")
    elif curr_screen == 8:
        lcd.set_cursor(0, 0)
        lcd.print("< Relay OFF")

    if button1.value() == 0 and curr_screen == 1:
        beep()
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Loading...")
        utime.sleep(2)
        lcd.clear()
        curr_screen = 2
    elif button1.value() == 0 and curr_screen == 2:
        beep()
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Loading...")
        utime.sleep(2)
        lcd.clear()
        curr_screen = 1
    elif button1.value() == 0 and curr_screen == 4:
        beep()
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Loading...")
        utime.sleep(2)
        lcd.clear()
        curr_screen = 3
    elif button1.value() == 0 and curr_screen == 3:
        beep()
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Loading...")
        utime.sleep(2)
        lcd.clear()
        curr_screen = 4
    elif button1.value() == 0 and curr_screen == 6:
        beep()
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Loading...")
        utime.sleep(2)
        if relayOn == True:
            curr_screen = 7
        else:
            curr_screen = 8
    elif button_right.value() == 0 and curr_screen == 7:
        beep()
        relay.low()
        relayOn = False
        lcd.clear()
        curr_screen = 8
    elif button_left.value() == 0 and curr_screen == 8:
        beep()
        relay.high()
        relayOn = True
        lcd.clear()
        curr_screen = 7
    elif button1.value() == 0 and (curr_screen == 8 or curr_screen == 7):
        beep()
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Loading...")
        utime.sleep(2)
        lcd.clear()
        curr_screen = 6

    if button_right.value() == 0 and curr_screen == 1:
        beep()
        lcd.clear()
        curr_screen = 6
    elif button_right.value() == 0 and curr_screen == 6:
        beep()
        lcd.clear()
        curr_screen = 3
    elif button_left.value() == 0 and curr_screen == 3:
        beep()
        lcd.clear()
        curr_screen = 6
    elif button_left.value() == 0 and curr_screen == 6:
        beep()
        lcd.clear()
        curr_screen = 1
        
    if button2.value() == 0:
        lcd.clear()
        lcd.set_cursor(0, 0)
        lcd.print("Goodbye!")
        end_beep()
        utime.sleep(1)
        lcd.clear()
        lcd.backlight_off()
        running = False

