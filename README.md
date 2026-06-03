# ESP32-S3 Light Sensing and Automatic Control System with IoT Web Monitoring

This project implements a smart lighting control system using **ESP32-S3**, **LDR light sensors**, **PIR motion sensor**, **LCD 1602 I2C**, and a **Flask-based Web dashboard**.
The system automatically controls indoor and outdoor lighting based on ambient light intensity and human presence, while sending real-time sensor data to a Web interface for monitoring.

---

## 1. System Overview

The system is designed to simulate and test a smart lighting model with two separate lighting zones:

1. **Outdoor Light Control**

   * Uses an outdoor LDR sensor to measure ambient light intensity.
   * Automatically turns on the outdoor lamp when the environment is dark.
   * Turns off the lamp when the light intensity is sufficient.

2. **Indoor Light Control**

   * Uses an indoor LDR sensor to measure indoor brightness.
   * Uses a PIR motion sensor to detect human presence.
   * Turns on the indoor lamp only when the room is dark and motion is detected.
   * Prevents unnecessary power consumption when no person is present.

3. **IoT Web Monitoring**

   * ESP32-S3 sends sensor data to a Flask server via WiFi.
   * The Web dashboard displays real-time light intensity, PIR status, lamp states, and system power status.

---

## 2. System Architecture

The system consists of the following main layers:

1. **Sensor Layer**

   * Indoor LDR sensor
   * Outdoor LDR sensor
   * PIR motion sensor

2. **Controller Layer**

   * ESP32-S3 reads sensor values.
   * Processes brightness thresholds.
   * Controls indoor and outdoor LED outputs.
   * Updates LCD 1602 I2C.
   * Sends JSON data to the Web server.

3. **Display and Monitoring Layer**

   * LCD 1602 I2C displays local system status.
   * Flask Web server receives data from ESP32-S3.
   * Web dashboard shows real-time monitoring information.

---

## 3. Hardware Components

| Component                      | Function                                               |
| ------------------------------ | ------------------------------------------------------ |
| ESP32-S3-DevKitC-1             | Main controller, WiFi communication, sensor processing |
| LDR Sensor Module x2           | Measures indoor and outdoor light intensity            |
| PIR Motion Sensor              | Detects human presence                                 |
| LCD 1602 I2C                   | Displays local sensor and system status                |
| LED x2                         | Simulates indoor and outdoor lamps                     |
| Resistors / Breadboard / Wires | Circuit connection and testing                         |
| PCB Design                     | Improved hardware layout using Altium Designer         |

---

## 4. Pin Configuration

| Signal         | ESP32-S3 Pin | Description                         |
| -------------- | ------------ | ----------------------------------- |
| PIR_PIN        | GPIO15       | Reads PIR motion sensor state       |
| LDR_INDOOR_AO  | GPIO4        | Reads analog value from indoor LDR  |
| LDR_OUTDOOR_AO | GPIO5        | Reads analog value from outdoor LDR |
| LED_INDOOR     | GPIO6        | Controls indoor lamp LED            |
| LED_OUTDOOR    | GPIO7        | Controls outdoor lamp LED           |
| I2C_SDA        | GPIO8        | LCD I2C data line                   |
| I2C_SCL        | GPIO9        | LCD I2C clock line                  |

---

## 5. Control Logic

The lighting control algorithm is based on brightness threshold and PIR detection.

* If the outdoor light intensity is below the dark threshold, the outdoor lamp turns on.
* If the indoor light intensity is below the dark threshold and PIR detects motion, the indoor lamp turns on.
* If no motion is detected, the indoor lamp remains off or turns off after a delay.
* If the environment is bright, both lamps remain off.

Default dark threshold:

```cpp
LIGHT_THRESHOLD = 30%
```

---

## 6. Web Monitoring Features

The Web dashboard displays:

* Indoor light intensity
* Outdoor light intensity
* Indoor lamp status
* Outdoor lamp status
* PIR motion status
* Overall system power status

The ESP32-S3 sends data to the Flask server using **HTTP POST** in **JSON format**.

Example JSON data:

```json
{
  "indoor_light": "13%",
  "outdoor_light": "13%",
  "indoor_intensity": "LOW",
  "outdoor_intensity": "LOW",
  "motion": "NO MOTION",
  "status": "POWER SAVING"
}
```

---

## 7. Software Structure

The project includes:

* **ESP32 firmware** for reading sensors, controlling lamps, updating LCD, and sending data to Web server.
* **Flask server.py** for receiving JSON data from ESP32-S3.
* **HTML/CSS Web interface** for displaying real-time monitoring data.
* **Simulation files** for testing the circuit model.
* **PCB design files** for improving the hardware implementation.

---

## 8. Simulation and Testing

The system was tested in three main scenarios:

### Case 1: Bright Environment

* Indoor and outdoor light intensity are high.
* PIR status is not important.
* Indoor lamp: OFF
* Outdoor lamp: OFF

### Case 2: Dark Environment without Human Presence

* Indoor and outdoor light intensity are low.
* PIR does not detect motion.
* Indoor lamp: OFF
* Outdoor lamp: ON

### Case 3: Dark Environment with Human Presence

* Indoor and outdoor light intensity are low.
* PIR detects motion.
* Indoor lamp: ON
* Outdoor lamp: ON

---

## 9. PCB Design Improvement

In addition to breadboard testing, the circuit was improved through PCB design using **Altium Designer**.
The PCB design helps make the system more compact, stable, and suitable for future hardware implementation.

Main improvements:

* Cleaner wiring layout
* More stable sensor and power connections
* Easier hardware assembly
* Better organization of ESP32-S3, sensors, LCD, and LED outputs

---

## 10. Technologies Used

* ESP32-S3
* C/C++ Arduino Framework
* LDR Sensor
* PIR Motion Sensor
* LCD 1602 I2C
* WiFi Communication
* HTTP POST
* JSON
* Python Flask
* HTML/CSS
* Cirkit Designer
* Altium Designer

---

## 11. Project Results

The project successfully demonstrates a smart lighting system capable of:

* Reading indoor and outdoor light intensity
* Detecting human presence using PIR sensor
* Automatically controlling indoor and outdoor lighting
* Displaying system status on LCD
* Sending real-time data to a Web dashboard
* Simulating system behavior before real hardware deployment
* Improving circuit design through PCB layout

---

## 12. Future Development

Possible future improvements include:

* PWM-based brightness control instead of simple ON/OFF control
* Energy consumption logging
* Mobile app integration
* MQTT communication
* Cloud database storage
* Real-time chart visualization
* Relay module integration for controlling real lamps
* Complete enclosure and 3D housing design

---

## 13. Author

**Pham Thao Nguyen**
Electronics and Telecommunications Engineering
Ho Chi Minh City University of Technology – VNU-HCM
