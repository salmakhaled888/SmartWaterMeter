from RPLCD.i2c import CharLCD
from ipcqueue import sysvmq
import RPi.GPIO as GPIO
import time


#Function called during interrupt
def ISR(channel):
    global PULSE_COUNT # Define pulse count #Pulses Counter 
    global WATER_CAPACITY  # Define variable for water capacity
    if queue.get(msg_type = 1)[0] == "1":
      PULSE_COUNT += 1 # Count water flow meter pulses
      WATER_CAPACITY = (PULSE_COUNT / PULSES_PER_LITER) + 0.1
      print("PULSES: ",PULSE_COUNT)
      print("WATER CAPACITY: ",WATER_CAPACITY)
       

GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering

# LCD
LCD_ADDRESS = 0X27 # LCD Address
I2C_EXPANDER = 'PCF8574' # I2C Expander of Raspberry Pi
LCD_COLUMNS = 16 # Number of Columns
LCD_ROWS = 2 # Number of Rows


LCD_init = CharLCD(I2C_EXPANDER, LCD_ADDRESS, cols = LCD_COLUMNS, rows = LCD_ROWS) # Initialize LCD


#Water Flow Sensor
WATER_FLOW_PIN = 16 # GPIO pin for water flow sensor
PULSE_COUNT = 0 # Set initial valuse of pulse counter
PULSES_PER_LITER = 450 # Define conversion factor (pulses per liter)
WATER_CAPACITY = 0 # Initial value for water capacity in Liters
FLOW_RATE = 0 # Initial value for flow rate
GPIO.setup(WATER_FLOW_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP) # Set water flow sensor pin as input and pull up mode
GPIO.add_event_detect(WATER_FLOW_PIN,GPIO.FALLING,callback = ISR)  # Trigger Water Flow Sensor Pin on Falling Edge

queue = sysvmq.Queue(4)

while True:
  LCD_init.write_string("Capacity (L): "+str(WATER_CAPACITY))
  time.sleep(1)
  LCD_init.clear()

    