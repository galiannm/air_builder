import cv2

class Webcam:
    def __init__(self, index=0):
        self.cap = cv2.VideoCapture(index)

        if not self.cap.isOpened():
            raise RuntimeError("Cannot open webcam")

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame

    # def show(self, frame):
    #     cv2.imshow("Webcam Feed", frame)
    #     cv2.waitKey(1)

    def release(self):
        self.cap.release()
        # cv2.destroyAllWindows()
