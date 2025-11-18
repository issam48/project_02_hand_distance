/*
 * Project 2: Hand Distance Detection LED Control
 * 
 * This Arduino code receives serial commands from Python:
 * - '1' = Turn ON LED (hand is close)
 * - '0' = Turn OFF LED (hand is far)
 */

const int LED_PIN = 13;  // LED connected to pin 13

void setup() {
  // Initialize serial communication at 9600 baud
  Serial.begin(9600);
  
  // Set LED pin as output
  pinMode(LED_PIN, OUTPUT);
  
  // Initialize LED as OFF
  digitalWrite(LED_PIN, LOW);
  
  // Wait for serial connection
  while (!Serial) {
    ; // Wait for serial port to connect
  }
  
  Serial.println("Arduino ready for hand distance detection!");
}

void loop() {
  // Check if data is available from Python
  if (Serial.available() > 0) {
    char command = Serial.read();
    
    if (command == '1') {
      // Turn ON LED when hand is close
      digitalWrite(LED_PIN, HIGH);
      Serial.println("LED ON - Hand is close!");
    }
    else if (command == '0') {
      // Turn OFF LED when hand is far
      digitalWrite(LED_PIN, LOW);
      Serial.println("LED OFF - Hand is far");
    }
    
    // Clear any remaining bytes in buffer
    while (Serial.available() > 0) {
      Serial.read();
    }
  }
  
  // Small delay
  delay(10);
}

