# Live Bus Arrival Display System

A real-time embedded display system that retrieves upcoming bus arrival times from the web and presents them on a physical 16×2 LCD using an Arduino. The system combines web automation, serial communication, and embedded display control to bridge online data with real-world hardware output.

<img src="demo.gif" width = 100%>

---

## 🧠 Design

The system is designed as a two-part pipeline consisting of a host-side data collection script and an embedded display controller. A Python application runs on a PC to retrieve live bus timing data, while an Arduino is responsible for parsing incoming data and rendering it on an LCD screen.

This separation allows computationally heavy tasks such as web scraping and time processing to be handled externally, keeping the embedded side lightweight and focused solely on real-time display updates.

---

## 🧭 Approach

1. **Web Data Retrieval**  
   A Python script uses Selenium to access a transit website and extract the next two bus travel times directly from the page.

2. **Time Processing**  
   The scraped times are converted into hours and minutes, then compared against the current system time to calculate the remaining wait time until each bus arrives.

3. **Serial Communication**  
   The processed data is formatted into a simple, delimiter-based string and transmitted to the Arduino over a serial connection at a fixed update interval.

4. **Embedded Parsing & Display**  
   The Arduino reads the incoming serial data, separates the two arrival times, and displays them on a 16×2 LCD, updating the values in real time and appending time units for clarity.

---

## 📊 Results

The system successfully displays the next two bus arrival times in minutes on a physical LCD and updates automatically at regular intervals. The display remains responsive and readable, providing a practical real-world interface for live transit data.

By offloading data collection and processing to the host computer, the Arduino maintains stable performance while reliably handling display updates. The final system demonstrates a functional end-to-end integration of web data scraping, serial communication, and embedded hardware control.

