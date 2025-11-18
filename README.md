# Project 2: Hand Distance Detection

## Description
Tracks hand position using MediaPipe Hands and measures distance from camera based on hand size. Controls LED based on proximity.

## Hardware Setup
- Arduino Uno/Nano
- LED connected to pin 13 (with 220Ω resistor)
- USB cable for Arduino
- Webcam

## Software Setup
1. Install dependencies: `pip install opencv-python mediapipe pyserial numpy`
2. Upload `arduino_code.ino` to your Arduino
3. Update `ARDUINO_PORT` in `main.py`
4. Run: `python main.py`

## How It Works
- MediaPipe tracks hand landmarks
- Calculates hand size (wrist to middle finger distance)
- Large hand size = hand is close → LED ON
- Small hand size = hand is far → LED OFF

## Adjusting Sensitivity
Modify `DISTANCE_THRESHOLD` in `main.py` to adjust sensitivity:
- Lower value = more sensitive (LED turns on when hand is farther)
- Higher value = less sensitive (hand must be very close)

