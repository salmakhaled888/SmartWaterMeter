from Adafruit_IO import Client, Feed, RequestError
from mfrc522 import SimpleMFRC522
from RPLCD.i2c import CharLCD
from ipcqueue import sysvmq
import RPi.GPIO as GPIO
import time


#Function called during interrupt
def ISR(channel):
    global PULSE_COUNT # Define pulse count #Pulses Counter 
    global WATER_CAPACITY  # Define variable for water capacity
    global WATER_CONSUMPTION # Define variable for water consumption
    if float(WATER_CAPACITY) < 15 and queue.get(msg_type = 1)[0] == "1" and str(id[0]) == WhiteCardID:
      PULSE_COUNT += 1 # Count water flow meter pulses
      WATER_CAPACITY = (PULSE_COUNT / PULSES_PER_LITER) + 0.1
      WATER_CONSUMPTION = float(WATER_CONSUMPTION) - float(WATER_CAPACITY)
      WATER_CAPACITY = "{:.3f}".format(WATER_CAPACITY) 
      WATER_CONSUMPTION = "{:.3f}".format(WATER_CONSUMPTION) 
      print("PULSES: ",PULSE_COUNT)
      print("WATER CAPACITY: ",WATER_CAPACITY)
      print("CONSUMPTION: ",WATER_CONSUMPTION)
    
    

#Adafruit
ADAFRUIT_IO_KEY = 'aio_HGXO11mZvHqV5MtVDkTcVVLS4w0j' #define adafruint key of an account
ADAFRUIT_IO_USERNAME = 'AndrewEffat' #username

#connect with adafruit
aio = Client(ADAFRUIT_IO_USERNAME, ADAFRUIT_IO_KEY)

# Define feed key
WATER_CAPACITY_FEED_KEY = 'water-capacity'

try:
  data = aio.receive(WATER_CAPACITY_FEED_KEY) # try to receive the feed data
except RequestError:# create feed key in case the previous feed key was not found, and data was not received
  feed = Feed(name=WATER_CAPACITY_FEED_KEY)
  aio.create_feed(feed) #create feed
  aio.send(WATER_CAPACITY_FEED_KEY, 0) #send initial value to feed
       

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
WATER_CONSUMPTION = 15.000 # Initial value for water consumption
GPIO.setup(WATER_FLOW_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP) # Set water flow sensor pin as input and pull up mode
GPIO.add_event_detect(WATER_FLOW_PIN,GPIO.FALLING,callback = ISR)  # Trigger Water Flow Sensor Pin on Falling Edge

#RFID
reader = SimpleMFRC522() # Create an instance of the RFID lirbary
id = 0 # Variable to store UID of the identified tag
BlueKeyID = "382330974302" # Blue key UID
WhiteCardID = "313833992989" # White tag UID

# Create a queue
queue = sysvmq.Queue(4)

while True:
   if id == 0:
      print("Place Card on Reader")
      LCD_init.write_string("Place Card on Reader")
      id = reader.read() #Reads any nearby tag and stores its UID
      print("UID: " ,id[0]) # Print the UID of the detected card
      # Delay to avoid overwhelming the processor
      time.sleep(0.001)
   elif str(id[0]) == WhiteCardID:
      aio.send(WATER_CAPACITY_FEED_KEY,WATER_CAPACITY)
      LCD_init.write_string("Consumption (L): ")
      LCD_init.write_string(str(WATER_CONSUMPTION))
      time.sleep(5)
      LCD_init.clear()
      LCD_init.write_string("Capacity (L): ")
      LCD_init.write_string(str(WATER_CAPACITY))
      time.sleep(5)
      LCD_init.clear()

    