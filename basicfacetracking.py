import cv2

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)

history = []
N = 5  # smoothing factor

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    height, width, _ = frame.shape
    center_x, center_y = width // 2, height // 2

    if len(faces) > 0:
        # Use largest face
        x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        face_center_x = x + w // 2
        face_center_y = y + h // 2

        # Add to smoothing buffer
        history.append((face_center_x, face_center_y))
        if len(history) > N:
            history.pop(0)

        # Compute average
        avg_x = int(sum([p[0] for p in history]) / len(history))
        avg_y = int(sum([p[1] for p in history]) / len(history))

        # Compute offset
        offset_x = avg_x - center_x
        offset_y = avg_y - center_y

        # Display offset
        text = f"Offset: X={offset_x}, Y={offset_y}"
        cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow('Face Tracking (Classic)', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
