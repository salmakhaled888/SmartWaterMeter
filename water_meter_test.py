import RPi.GPIO as GPIO

#Function called during interrupt
def ISR(channel):
    global PULSE_COUNT # Define pulse count #Pulses Counter 
    global WATER_CAPACITY  
    PULSE_COUNT += 1
    WATER_CAPACITY = (PULSE_COUNT / PULSES_PER_LITER) + 0.1
    WATER_CAPACITY = str(WATER_CAPACITY)
    print("PULSES: ",PULSE_COUNT)
    print("WATER CAPACITY: ",WATER_CAPACITY)



GPIO.setwarnings(False) # Ignore warning for now
GPIO.setmode(GPIO.BOARD) # Use physical pin numbering


#Water Flow Sensor
WATER_FLOW_PIN = 16 # GPIO pin for water flow sensor
PULSE_COUNT = 0 # Set initial valuse of pulse counter
PULSES_PER_LITER = 450 # Define conversion factor (pulses per liter)
WATER_CAPACITY = 0 # Initial value for water capacity in Liters
GPIO.setup(WATER_FLOW_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP) #Set water flow sensor pin as input and pull up mode
GPIO.add_event_detect(WATER_FLOW_PIN,GPIO.FALLING,callback = ISR) # Set water flow sensor pin as interrupt pin, triggered at falling edge


while True:
    pass
