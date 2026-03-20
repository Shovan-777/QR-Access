import cv2

detector = cv2.QRCodeDetector()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    if not ret:
        break

    data, bbox, _ = detector.detectAndDecode(frame)

    
    cv2.imshow("QR Scanner", frame)

    if data:
        print("Scanned:", data)
        break

    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()