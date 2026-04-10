from mfrc522 import SimpleMFRC522
from RPLCD.gpio import CharLCD
from ipcqueue import sysvmq
import RPi.GPIO as GPIO
import queue as Queue
import time


#Function called during interrupt
def ISR(channel):
    global PULSE_COUNT # Define pulse count #Pulses Counter 
    global WATER_CAPACITY  # Define water capacity
    global FLOW_RATE # Define flow rate
    global LCD_Init 
    PULSE_COUNT += 1 # increment pulse count after each interrupt trigger
    WATER_CAPACITY = (PULSE_COUNT / PULSES_PER_LITER) + 0.1 # Calculate water capacity
    FLOW_RATE = PULSE_COUNT * 7.5 # Calculate flow rate
    LCD_Init.write("Capacity(L): "+str(WATER_CAPACITY),pos_x = 0 ) #Display water capacity on LCD
    LCD_Init.write("Flow Rate(L/min): "+str(FLOW_RATE),pos_x = 1 ) #Display flow rate on LCD
    print("PULSES: ",PULSE_COUNT)
    print("WATER CAPACITY: ",WATER_CAPACITY)


GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering


#Water Flow Sensor
WATER_FLOW_PIN = 16 # GPIO pin for water flow sensor
PULSE_COUNT = 0 # Set initial valuse of pulse counter
PULSES_PER_LITER = 450 # Define conversion factor (pulses per liter)
WATER_CAPACITY = 0 # Initial value for water capacity in Liters
FLOW_RATE = 0 # Initial value for flow rate
GPIO.setup(WATER_FLOW_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP) # Set water flow sensor pin as input and pull up mode
GPIO.add_event_detect(WATER_FLOW_PIN,GPIO.FALLING,callback = ISR) # Set water flow sensor pin as interrupt pin, triggered at falling edge

#RFID
reader = SimpleMFRC522() # Create an instance of the RFID lirbary
id = 0 # Variable to store UID of the identified tag
BlueKeyID = 382330974302 # Blue key UID
WhiteCardID = 313833992989 #White tag UID



#LCD
LCD_DATA_PINS = [35, 37, 40, 38] #Data GPIO PINS
LCD_RS_PIN = 36 # RS GPIO PIN
LCD_E_PIN = 32 # E GPIO PIN
LCD_COLUMNS = 16 # Number of Columns
LCD_ROWS = 2 # Number of Rows
numbering_mode = GPIO.BOARD # Numbering Mode
LCD_Init = CharLCD(pin_rs=LCD_RS_PIN, pin_e=LCD_E_PIN, 
                   pins_data=LCD_DATA_PINS,
                   numbering_mode=numbering_mode,
                   cols= LCD_COLUMNS, rows=LCD_ROWS) # Create LCD object

# Create a queue 
queue = sysvmq.Queue(4)

# Polling the RFID Tag ID variable until it stores non zero value
while id == 0:

            print("Place Card on Reader")
            id = reader.read() #reads any nearby tag and stores its UID
            print("UID: " ,id[0]) #print the UID of the detected card
            # Delay to avoid overwhelming the processor
            time.sleep(0.001)
LCD_Init.clear()
        
queue.put([id,0],msg_type = 0)

if queue.get(msg_type = 4)  != 0:
        id = 0   
