import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import numpy as np
import time

# Disable PyAutoGUI fail-safe
pyautogui.FAILSAFE = False

# Get screen size
screen_width, screen_height = pyautogui.size()

# Initialize Hand Detector
detector = HandDetector(detectionCon=0.7, maxHands=1)

# Initialize webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Use DirectShow backend on Windows
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)

# Give camera time to initialize
time.sleep(1)

# Smoothing variables
smooth_factor = 2  # Even more responsive
prev_x, prev_y = 0, 0
prev_initialized = False

# Click detection variables
click_threshold = 50
prev_click_state = False
click_cooldown = 0

# Frame counter for console output
frame_count = 0
last_gesture = "none"

# Movement sensitivity
movement_scale = 1.5  # Amplify movement for better control

def get_distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return np.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)

def detect_gesture(lmList, frame_width, frame_height):
    """Detect hand gestures and return gesture type and position."""
    # lmList contains landmark positions: [id, x, y]
    # Finger tip IDs: Thumb=4, Index=8, Middle=12, Ring=16, Pinky=20
    # Finger PIP IDs: Thumb=3, Index=6, Middle=10, Ring=14, Pinky=18
    
    # Get all finger tips and their base joints
    thumb_tip = lmList[4]
    index_tip = lmList[8]
    index_pip = lmList[6]
    middle_tip = lmList[12]
    middle_pip = lmList[10]
    ring_tip = lmList[16]
    ring_pip = lmList[14]
    pinky_tip = lmList[20]
    pinky_pip = lmList[18]
    wrist = lmList[0]
    
    # Extract coordinates
    index_x, index_y = index_tip[1], index_tip[2]
    thumb_x, thumb_y = thumb_tip[1], thumb_tip[2]
    
    # Calculate if fingers are extended (tip is higher/further than pip joint)
    # Y decreases upward in image coordinates
    # Very lenient detection - only need 5 pixel difference
    index_extended = (index_tip[2] < index_pip[2] - 5)
    middle_extended = (middle_tip[2] < middle_pip[2] - 5)
    ring_extended = (ring_tip[2] < ring_pip[2] - 5)
    pinky_extended = (pinky_tip[2] < pinky_pip[2] - 5)
    
    # Calculate actual distances for debugging
    index_dist = index_pip[2] - index_tip[2]
    middle_dist = middle_pip[2] - middle_tip[2]
    
    # Calculate distance between thumb and index finger
    thumb_index_distance = get_distance([thumb_x, thumb_y], [index_x, index_y])
    
    gesture = "none"
    debug_info = ""
    
    # Count extended fingers
    fingers_up = sum([index_extended, middle_extended, ring_extended, pinky_extended])
    
    # Gesture: Only index finger extended - Move mouse
    # More forgiving - just check index is up and others are not clearly up
    if index_extended and not (middle_extended and ring_extended):
        if thumb_index_distance < click_threshold:
            gesture = "click"
            debug_info = f"Click dist:{int(thumb_index_distance)}"
        else:
            gesture = "move"
            debug_info = f"Move | Fingers up: {fingers_up} | Dist:{int(thumb_index_distance)}"
    
    # Gesture: Index and middle finger extended - Right click
    elif index_extended and middle_extended and fingers_up >= 2:
        gesture = "right_click"
        debug_info = "Right click ready"
    
    # If no clear gesture, show finger count with distances
    if gesture == "none":
        debug_info = f"I:{int(index_dist)}px M:{int(middle_dist)}px | Ext: I={index_extended} M={middle_extended}"
    
    return gesture, index_x, index_y, debug_info

print("Hand Gesture Mouse Control")
print("==========================")
print("Gestures:")
print("- Index finger up: Move mouse")
print("- Index finger + pinch (touch thumb): Left click")
print("- Index + Middle finger up: Right click")
print("- Press 'q' to quit")
print()

# Check if webcam is available
if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

print("Webcam opened successfully. Starting hand tracking...")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to read frame from webcam")
            break
        
        frame_count += 1
        
        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        frame_height, frame_width, _ = frame.shape
        
        # Detect hands
        hands, frame = detector.findHands(frame, draw=True)
        
        if hands:
            # Get the first hand
            hand = hands[0]
            lmList = hand['lmList']  # List of 21 landmarks
            
            # Detect gesture
            gesture, x, y, debug_info = detect_gesture(lmList, frame_width, frame_height)
            
            # Print to console every 30 frames or when gesture changes
            if frame_count % 30 == 0 or gesture != last_gesture:
                print(f"Gesture: {gesture} | Hand pos: ({x}, {y}) | {debug_info}")
                last_gesture = gesture
            
            # Display gesture and coordinates - Larger, clearer text
            cv2.putText(frame, f"Gesture: {gesture}", (10, 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
            cv2.putText(frame, debug_info, (10, 80), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            
            if gesture == "move" or gesture == "click":
                # Initialize previous position on first detection
                if not prev_initialized:
                    prev_x, prev_y = x, y
                    prev_initialized = True
                    print(f"Initialized tracking at hand position: ({x}, {y})")
                
                # Calculate delta movement
                delta_x = (x - prev_x) * movement_scale
                delta_y = (y - prev_y) * movement_scale
                
                # Apply smoothing to delta
                curr_x = prev_x + delta_x / smooth_factor
                curr_y = prev_y + delta_y / smooth_factor
                
                # Map to screen coordinates with better scaling
                # Camera frame: 0-640 (width) x 0-480 (height)
                # Screen: 0-1920 (width) x 0-1080 (height)
                screen_x = int(np.interp(curr_x, [0, frame_width], [0, screen_width]))
                screen_y = int(np.interp(curr_y, [0, frame_height], [0, screen_height]))
                
                # Clamp to screen boundaries
                screen_x = max(0, min(screen_width - 1, screen_x))
                screen_y = max(0, min(screen_height - 1, screen_y))
                
                # Move mouse
                try:
                    pyautogui.moveTo(screen_x, screen_y, duration=0)
                    
                    # Show movement info
                    movement_text = f"Hand:({int(x)},{int(y)}) -> Screen:({screen_x},{screen_y})"
                    cv2.putText(frame, movement_text, (10, 120), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                    
                    # Show delta movement
                    delta_text = f"Delta: X={int(delta_x)} Y={int(delta_y)}"
                    cv2.putText(frame, delta_text, (10, 150), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 128, 0), 2)
                    
                    # Draw large circle showing tracking point
                    cv2.circle(frame, (int(x), int(y)), 15, (0, 255, 255), 3)
                    # Draw crosshair
                    cv2.line(frame, (int(x)-25, int(y)), (int(x)+25, int(y)), (0, 255, 255), 3)
                    cv2.line(frame, (int(x), int(y)-25), (int(x), int(y)+25), (0, 255, 255), 3)
                    
                    # Draw arrow showing movement direction
                    if abs(delta_x) > 2 or abs(delta_y) > 2:
                        arrow_end = (int(x + delta_x*2), int(y + delta_y*2))
                        cv2.arrowedLine(frame, (int(x), int(y)), arrow_end, (255, 0, 255), 3, tipLength=0.3)
                    
                except Exception as e:
                    print(f"Mouse move error: {e}")
                
                # Update previous position
                prev_x, prev_y = curr_x, curr_y
                
                # Click if gesture is "click"
                if gesture == "click" and not prev_click_state and click_cooldown == 0:
                    try:
                        pyautogui.click()
                        prev_click_state = True
                        click_cooldown = 10  # Cooldown frames
                        cv2.putText(frame, "LEFT CLICK!", (10, 150), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                        print("LEFT CLICK performed")
                    except Exception as e:
                        print(f"Click error: {e}")
                elif gesture != "click":
                    prev_click_state = False
                
                # Decrease cooldown
                if click_cooldown > 0:
                    click_cooldown -= 1
            
            elif gesture == "right_click" and not prev_click_state and click_cooldown == 0:
                try:
                    pyautogui.rightClick()
                    prev_click_state = True
                    click_cooldown = 10
                    cv2.putText(frame, "RIGHT CLICK!", (10, 150), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                    print("RIGHT CLICK performed")
                except Exception as e:
                    print(f"Right click error: {e}")
            elif gesture == "none":
                prev_click_state = False
                prev_initialized = False
            
            # Decrease cooldown
            if click_cooldown > 0:
                click_cooldown -= 1
        
        # Display frame
        cv2.imshow('Hand Gesture Mouse Control', frame)
        
        # Exit on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("\nProgram interrupted by user")

finally:
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Application closed successfully")
