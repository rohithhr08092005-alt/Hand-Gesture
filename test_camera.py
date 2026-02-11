import cv2

print("Testing webcam...")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("ERROR: Cannot open webcam!")
    exit()

print("Webcam opened successfully!")
print("Reading a test frame...")

ret, frame = cap.read()
if not ret:
    print("ERROR: Cannot read frame from webcam!")
    cap.release()
    exit()

print(f"Frame shape: {frame.shape}")
print("Creating window...")

cv2.imshow('Test Window', frame)
print("Window created! Press any key to close...")
cv2.waitKey(0)

cap.release()
cv2.destroyAllWindows()
print("Test completed successfully!")
