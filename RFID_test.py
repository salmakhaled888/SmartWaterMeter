from mfrc522 import SimpleMFRC522
from ipcqueue import sysvmq
import RPi.GPIO as GPIO
import time

#RFID
reader = SimpleMFRC522() # Create an instance of the RFID lirbary
id = 0 # Variable to store UID of the identified tag
BlueKeyID = 382330974302 # Blue key UID
WhiteCardID = 313833992989 # White tag UID

# Create a queue
queue = sysvmq.Queue(4)

try:
    while True:
        if id == 0:
            print("Place Card on Reader")
            id = reader.read() #Reads any nearby tag and stores its UID
            print("UID: " ,id[0]) # Print the UID of the detected card
            # Delay to avoid overwhelming the processor
            time.sleep(0.001)
    
      
except KeyboardInterrupt:
      print("Exit")
except:
      print("Other Error Occured!")
  
finally:  
    GPIO.cleanup() # this ensures a clean exit  

