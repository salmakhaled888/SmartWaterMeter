import RPi.GPIO as GPIO
import requests
import time
from ipcqueue import sysvmq
import queue as Queue

# BLYNK_AUTH_TOKEN
token = "_nCVchWmyVs9xjB5YEhfoG923aGsLW5O"

#Call BLYNK API using get request and return response
def readVirtualPin(token,pin):
        api_url = "https://blynk.cloud/external/api/get?token="+token+"&"+pin #API link, token, button number
        response = requests.get(api_url) #send request to BLYNK API, and wait for response
        return response.content.decode() #Decode the response, since the data is sent encoded


# Create a queue for Communication and synchronization with Relay
queue = sysvmq.Queue(4)

#configure the GPIO library to use it
GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering


RELAYSIGNALPIN = 8 #GPIO pin  for relay.
GPIO.setup(RELAYSIGNALPIN, GPIO.OUT, initial=GPIO.LOW) #Set relay pin as output and initial status is low or 0, to keep the valve closed
while True:
    
    # Send messages to the queue
    data = readVirtualPin(token,"v1") #Send request to BLYNK API using token and button number in BLYNK

    data = str(data)

    print("Data: ",data) # print the response of the get request

    #Check if button is on or the valid usage message is sent
    if  data == "1":
        print("PIN HIGH")
        GPIO.output(RELAYSIGNALPIN, GPIO.HIGH) #set relay pin to high
    #Check if button is off or the invalid usage message is sent
    elif data == "0":
        print("PIN LOW")
        GPIO.output(RELAYSIGNALPIN, GPIO.LOW) #set relay pin to low
    queue.put([data,0],msg_type = 1)
            
    
