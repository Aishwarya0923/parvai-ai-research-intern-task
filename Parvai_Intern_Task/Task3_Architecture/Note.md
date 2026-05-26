# Camera & Accelerometer Fall Detection Pipeline

## Overview

This system combines camera-based object detection with accelerometer-based fall detection to improve reliability in real-time emergency monitoring. The camera continuously monitors human movement using YOLOv8n object detection, while the accelerometer detects sudden impacts and abnormal motion patterns. Combining both systems reduces false alarms and improves overall detection accuracy.

---

# 1. Should both run on the same processor or separate chips? Why?

For a low-power embedded system, it is better to use separate processors. Camera-based object detection requires high computational power because video frames must be processed continuously using deep learning inference. Accelerometer processing is lightweight and can run efficiently on a microcontroller such as an ESP32.

Using separate chips improves performance and reliability. The main processor can handle YOLO inference, while the microcontroller continuously reads sensor data with very low power consumption. This also prevents sensor monitoring delays when the vision pipeline becomes overloaded.

---

# 2. How do you synchronise camera frames with sensor timestamps?

Both camera frames and accelerometer readings should include timestamps generated from the same system clock. Each video frame receives a timestamp during capture, while sensor readings are timestamped when received from the accelerometer.

The system compares timestamps within a small time window (for example 1–2 seconds). If a fall-like movement is detected in video and a high accelerometer impact occurs within the same window, both events are considered related.

---

# 3. How do you combine camera detection and accelerometer confirmation?

The system uses sensor fusion logic. First, the camera detects whether a person appears to fall using posture and motion analysis. Next, the accelerometer checks for sudden impact magnitude.

An alert is generated only when:
- the camera predicts a fall event
AND
- the accelerometer detects impact above a threshold.

This reduces false positives caused by sitting down quickly, camera occlusion or accidental sensor movement. Combining both signals increases confidence before sending an emergency alert.

---

# 4. End-to-End Latency

Estimated latency from fall event to WhatsApp alert:

| Stage | Estimated Time |
|---|---|
| Camera frame capture | 50–100 ms |
| YOLO inference | 70–150 ms |
| Accelerometer processing | 10–20 ms |
| Sensor fusion decision | 10 ms |
| Internet/API request | 500–1500 ms |
| WhatsApp message delivery | 1–3 seconds |

Total estimated latency:
Approximately 2–5 seconds depending on hardware performance and network conditions.

---

# Component Diagram

```text
+------------------+
| Camera Stream    |
+------------------+
         |
         v
+------------------+
| YOLOv8n Detection|
+------------------+
         |
         v
+------------------+
| Fall Prediction  |
+------------------+

+------------------+
| Accelerometer    |
+------------------+
         |
         v
+------------------+
| Impact Detection |
+------------------+

         |
         v

+---------------------------+
| Sensor Fusion Logic       |
| (Vision + Accelerometer)  |
+---------------------------+
         |
         v
+------------------+
| Alert System     |
| WhatsApp API     |
+------------------+
