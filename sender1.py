from RPLCD.gpio import CharLCD
import RPi.GPIO as GPIO
import time
from ipcqueue import sysvmq
import queue as Queue
from mfrc522 import SimpleMFRC522
from Adafruit_IO import Client, Feed, RequestError

#Function called during interrupt
def ISR(channel):
    global PULSE_COUNT # Define pulse count #Pulses Counter 
    global WATER_CAPACITY  # Define water capacity
    global FLOW_RATE # Define flow rate
    global aio # Define variable for Adafruit client
    global id # Define variable for RFID TAG ID
    global queue # Define a variable to create queue
    if queue.get(msg_type = 0) != None:
      if queue.get(msg_type = 0)[0] == GPIO.HIGH and id == 313833992989 and WATER_CAPACITY < 2:
          PULSE_COUNT += 1 # Increment pulse count after each interrupt trigger
          WATER_CAPACITY = (PULSE_COUNT / PULSES_PER_LITER) + 0.1 # Calculate water capacity
          FLOW_RATE = PULSE_COUNT * 7.5 # Calculate flow 
          # Update Adafruit IO feed
          aio.send(WATER_CAPACITY_FEED_KEY, WATER_CAPACITY)
          LCD_init.clear()
          LCD_init.write("Capacity (L): "+str(WATER_CAPACITY),pos_x = 0 ) #Display water capacity on LCD
          LCD_init.write("Flow Rate (L/min): "+str(FLOW_RATE),pos_x = 1 ) #Display flow rate on LCD
          print("PULSES: ",PULSE_COUNT)
          print("WATER CAPACITY: ",WATER_CAPACITY)
      else:
          pass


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

# Create a queue 
queue = sysvmq.Queue(5)

#configure the GPIO library to use it
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering


#LCD
LCD_ADDRESS = 0X27 # LCD Address
I2C_EXPANDER = 'PCF8574' # I2C Expander of Raspberry Pi
LCD_COLUMNS = 16 # Number of Columns
LCD_ROWS = 2 # Number of Rows

LCD_init = CharLCD(I2C_EXPANDER, LCD_ADDRESS, cols = LCD_COLUMNS, rows = LCD_ROWS) # Initialize LCD

LCD_init.write_string('Water Flow Sensor Reading')
time.sleep(1)
LCD_init.clear()

#RFID
reader = SimpleMFRC522() # create an instance of the RFID lirbary
id = 0 #variable to store UID of the identified tag
BlueKeyID = 382330974302 # Blue key UID
WhiteCardID = 313833992989 #White tag UID

# wait for the RFID reader to identify any card
while id == 0:
  print("Place Card on Reader")
  LCD_init.write_string("Place Card on Reader")
  id = reader.read() #reads any nearby tag and stores its UID
  print("UID: " ,id[0]) #print the UID of the detected card

#Water Flow Sensor
WATER_FLOW_PIN = 16 # GPIO pin for water flow sensor
PULSE_COUNT = 0 # Set initial valuse of pulse counter
PULSES_PER_LITER = 450 # Define conversion factor (pulses per liter)
WATER_CAPACITY = 0 # Initial value for water capacity in Liters
FLOW_RATE = 0 # Initial value for flow rate
GPIO.setup(WATER_FLOW_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP) # Set water flow sensor pin as input and pull up mode
GPIO.add_event_detect(WATER_FLOW_PIN,GPIO.FALLING,callback = ISR)  # Trigger Water Flow Sensor Pin on Falling Edge


while True:
    pass
  # # check if the water capacity consumption hasn't reached the limit and the white card is identified
  # if WATER_CAPACITY < 15.0 and id[0] == WhiteCardID:
        
  #   pin_level = GPIO.input(WATER_FLOW_PIN) # check water flow sensor GPIO pin status (0 or 1)
    
  #   # Check if pin level is low / 0, indicating a pulse
  #   if pin_level == False:
  #     PULSE_COUNT += 1 #increment water pulse count

  #     time_diff = time.time() - START_TIME  # Calculate time difference in seconds since last pulse
  #     START_TIME = time.time()  # Reset start time for next pulse

  #     # Calculate flow rate in liters per minute based on pulse count and time
  #     flow_rate = (PULSE_COUNT / PULSE_PER_LITER) / time_diff

  #     # Update water capacity based on flow rate and time difference
  #     WATER_CAPACITY += flow_rate * time_diff
   
    
  #   queue.put(queue.put([ValidUsageMessage,1],msg_type=1))# Send valid usage message
    
  # else:
  #   queue.put(queue.put([InvalidUsageMessage,0],msg_type=2))  #send invalid usage message

  
  # print("Capacity: ",str(WATER_CAPACITY)) #print water capacity

  # LCD_Init.write_string(str(WATER_CAPACITY)) #Display water capacity on LCD
  # LCD_Init.clear()

  # # Update Adafruit IO feed
  # aio.send(WATER_CAPACITY_FEED_KEY, WATER_CAPACITY)
  
  # # Delay to avoid overwhelming the processor
  # time.sleep(0.001)


