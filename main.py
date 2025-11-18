"""
Project 2: Hand Distance Detection using MediaPipe Hands
Measures hand distance from camera and controls Arduino LED

Requirements:
- opencv-python
- mediapipe
- pyserial
"""

import cv2
import mediapipe as mp
import serial
import time
import numpy as np

# Configuration
ARDUINO_PORT = 'COM8'  # Change this to your Arduino COM port
BAUD_RATE = 9600
CAMERA_INDEX = 0

# Distance threshold (adjust based on your setup)
# Hand size increases when closer, decreases when farther
DISTANCE_THRESHOLD = 0.15  # Normalized hand size threshold

# Initialize serial connection to Arduino
try:
    arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print(f"Connected to Arduino on {ARDUINO_PORT}")
except serial.SerialException as e:
    print(f"Error connecting to Arduino: {e}")
    exit(1)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

# Initialize webcam
cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print("Error: Could not open webcam")
    exit(1)

print("Hand Distance Detection started! Press 'q' to quit.")
print(f"Distance threshold: {DISTANCE_THRESHOLD}")

# Variables for state management
last_state = None

def calculate_hand_size(landmarks):
    """
    Calculate hand size based on wrist to middle finger tip distance
    Larger distance = hand is closer to camera
    """
    # Get wrist (landmark 0) and middle finger tip (landmark 12)
    wrist = landmarks[0]
    middle_tip = landmarks[12]
    
    # Calculate Euclidean distance
    distance = np.sqrt(
        (wrist.x - middle_tip.x)**2 + 
        (wrist.y - middle_tip.y)**2
    )
    
    return distance

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Flip frame horizontally for mirror effect
    frame = cv2.flip(frame, 1)
    
    # Convert BGR to RGB for MediaPipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process frame with MediaPipe
    results = hands.process(rgb_frame)
    
    hand_close = False
    hand_size = 0
    
    # Draw hand landmarks and check distance
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Draw hand landmarks
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2)
            )
            
            # Calculate hand size (distance indicator)
            landmarks = hand_landmarks.landmark
            hand_size = calculate_hand_size(landmarks)
            
            # Determine if hand is close or far
            if hand_size > DISTANCE_THRESHOLD:
                hand_close = True
    
    # Send command to Arduino
    if hand_close:
        if last_state != '1':
            arduino.write(b'1')
            last_state = '1'
            print(f"Hand CLOSE - Size: {hand_size:.3f} - LED ON")
    else:
        if last_state != '0':
            arduino.write(b'0')
            last_state = '0'
            if hand_size > 0:
                print(f"Hand FAR - Size: {hand_size:.3f} - LED OFF")
            else:
                print("No hand detected - LED OFF")
    
    # Display status on frame
    if hand_size > 0:
        status_text = f"Hand CLOSE (Size: {hand_size:.3f})" if hand_close else f"Hand FAR (Size: {hand_size:.3f})"
        status_color = (0, 255, 0) if hand_close else (0, 0, 255)
    else:
        status_text = "No hand detected"
        status_color = (0, 0, 255)
    
    cv2.putText(frame, status_text, (10, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
    cv2.putText(frame, f"Threshold: {DISTANCE_THRESHOLD}", (10, 60),
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Show the frame
    cv2.imshow('Hand Distance Detection', frame)
    
    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
hands.close()
arduino.close()
print("Program terminated")

