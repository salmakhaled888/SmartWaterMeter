import time
import serial
lora = serial.Serial(port='/dev/ttyS0', baudrate=9600, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS)
time.sleep(0.001)
data1 = ""

while True:
    if lora.in_waiting > 0:
        data1 += str(lora.read()) #receive
    else:
        if data1 != "":
            print(data1) #print received data
        
    # lora.write_(b"1") #send
    
       
                    
