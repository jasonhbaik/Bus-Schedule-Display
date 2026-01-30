from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import serial
import time

def getTimes():
    bus_times = []
    sending = []
    driver = webdriver.Chrome()
    driver.get("https://www.ichangedthisbecauseithadmyaddressonit.com")
    bus_times = driver.find_elements(By.CLASS_NAME, "tdu-total-time")
    for i in range(2):
        sending.append(bus_times[i].text)

    driver.quit()
    return sending

def send(x): #this function will send the data to the serial monitor and fromm there the arduino will read it 
    
    sending = "0"+ str(x[0]) + "|" + str(x[1]) + "\n"

    print(sending)
    arduino.write(sending.encode())
    print("Data Sent")
    time.sleep(0.05)


def timeProcessing(delta):

    for i in range(2):
        delta[i] = delta[i][0:5]
        delta[i] = delta[i].split(":")

    hours = []
    minutes = []
    send = [hours,minutes]

    for i in range(2):
        send[0].append(int(delta[i][0]))
        send[1].append(int(delta[i][1]))

    return send #this sends a lsit of lists in the format of [hour, minute]

def timeCalculation(times):

    output = []

    for i in range(2):
        currentTime = time.localtime()

        m1 = times[0][i]*60
        m1 += times[1][i]

        m2 = currentTime.tm_hour*60
        m2 += currentTime.tm_min

        output.append((m1 -m2)%60)

    return output #outputs a list of the two upcoming bus times

         
arduino = serial.Serial()
arduino.port = 'COM3'
arduino.baudrate = 9600
arduino.open()

while True:

    data = timeProcessing(getTimes())

    timeDifference = timeCalculation(data)

    send(timeDifference)

    time.sleep(30)


