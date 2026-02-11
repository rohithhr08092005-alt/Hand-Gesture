# Hand Gesture Mouse Control

A Python application that allows you to control your mouse cursor using hand gestures detected through your webcam. Built with OpenCV, MediaPipe, and PyAutoGUI.

## Features

- **Move Mouse**: Point with your index finger to move the cursor
- **Left Click**: Pinch your index finger and thumb together while pointing
- **Right Click**: Extend both index and middle fingers
- **Real-time Hand Tracking**: Uses MediaPipe for accurate hand landmark detection
- **Smooth Cursor Movement**: Implements smoothing algorithm for better control

## Requirements

- Python 3.8 or higher
- Webcam
- Windows/MacOS/Linux

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install opencv-python mediapipe pyautogui numpy
```

## Usage

1. Run the application:
```bash
python hand_gesture_mouse.py
```

2. Position your hand in front of the webcam

3. Use the following gestures:
   - **Index finger up**: Move the mouse cursor
   - **Index finger + pinch**: Left click (bring thumb and index finger close)
   - **Index + Middle fingers up**: Right click
   - **Fist/Other gestures**: No action

4. Press 'q' to quit the application

## Gestures Guide

### Move Cursor
- Extend only your index finger
- Point in the direction you want to move
- The cursor will follow your finger movement

### Left Click
- While pointing with index finger, bring your thumb close to touch it
- A "LEFT CLICK!" message will appear on screen

### Right Click
- Extend both index and middle fingers
- Keep other fingers folded
- A "RIGHT CLICK!" message will appear on screen

## Troubleshooting

**Camera not detected:**
- Make sure your webcam is connected and not being used by another application
- Try changing the camera index in the code: `cap = cv2.VideoCapture(1)`

**Hand not detected:**
- Ensure good lighting conditions
- Keep your hand within the camera frame
- Adjust `min_detection_confidence` in the code if needed

**Cursor movement too fast/slow:**
- Adjust the `smooth_factor` variable in the code (higher = slower, lower = faster)

**Gestures not recognized:**
- Adjust the `click_threshold` variable for click sensitivity
- Make sure gestures are clear and distinct

## Customization

You can customize the behavior by modifying these variables in `hand_gesture_mouse.py`:

- `smooth_factor`: Controls cursor smoothing (default: 5)
- `click_threshold`: Distance threshold for click detection (default: 30)
- `min_detection_confidence`: Hand detection confidence (default: 0.7)
- `min_tracking_confidence`: Hand tracking confidence (default: 0.7)

## Safety

The application disables PyAutoGUI's fail-safe feature for smooth operation. To emergency stop the program:
- Press 'q' while the video window is active
- Or use Ctrl+C in the terminal

## Notes

- The video feed is flipped horizontally for a mirror effect
- Works best with one hand at a time
- Ensure adequate lighting for better hand detection
- Keep your hand at a reasonable distance from the camera

## License

This project is open source and available for educational purposes.

## Acknowledgments

- MediaPipe by Google for hand tracking
- OpenCV for computer vision
- PyAutoGUI for mouse control
