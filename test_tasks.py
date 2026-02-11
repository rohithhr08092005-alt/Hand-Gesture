import mediapipe as mp
from mediapipe import tasks

# Access vision via attribute
vision = tasks.vision

# Try to create a HandLandmarker with default options
try:
    # Method 1: Try with empty BaseOptions (auto-download)
    base_options = tasks.BaseOptions()
    options = vision.HandLandmarkerOptions(base_options=base_options)
    landmarker = vision.HandLandmarker.create_from_options(options)
    print("HandLandmarker created successfully!")
except Exception as e:
    print(f"Error creating HandLandmarker: {e}")
    print(f"Error type: {type(e).__name__}")

# Try to check the HandLandmarkerOptions signature
print("\n\nHandLandmarkerOptions signature:")
import inspect
try:
    sig = inspect.signature(vision.HandLandmarkerOptions)
    print(sig)
except Exception as e:
    print(f"Could not get signature: {e}")

