import cv2
from config import VIDEO_SOURCE
import tracker_module
import mouse_handler
import visualization

# NEW: detection imports
from ultralytics import YOLO


def main():

    cap = cv2.VideoCapture(VIDEO_SOURCE)

    if not cap.isOpened():
        print("ERROR: Camera could not be opened")
        return


    # -------------------------
    # FULLSCREEN WINDOW SETUP
    # -------------------------
    window_name = "DRONE SURVEILLANCE SYSTEM"

    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.setWindowProperty(window_name,
                          cv2.WND_PROP_FULLSCREEN,
                          cv2.WINDOW_FULLSCREEN)

    cv2.setMouseCallback(window_name,
                         mouse_handler.mouse_callback)


    tracker = None
    tracking = False

    # NEW: load detection model
    model = YOLO("yolov8n.pt")

    # NEW: detection flag
    detection_active = True

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_center_x, frame_center_y = \
            visualization.draw_frame_center(frame)

        # -----------------------------
        # DETECTION MODE
        # -----------------------------
        if detection_active and not tracking:

            results = model(frame)

            for r in results:
                for box, cls in zip(r.boxes.xyxy, r.boxes.cls):

                    x1, y1, x2, y2 = map(int, box)

                    label = model.names[int(cls)]

                    # Detect only person and vehicles
                    if label in ["person", "car", "bus", "truck", "motorcycle"]:

                        cv2.rectangle(frame,
                                      (x1, y1),
                                      (x2, y2),
                                      (0,255,0),
                                      2)

                        cv2.putText(frame,
                                    label,
                                    (x1, y1-10),
                                    cv2.FONT_HERSHEY_SIMPLEX,
                                    0.6,
                                    (0,255,0),
                                    2)

        # -----------------------------
        # CLICK EVENT → START TRACKING
        # -----------------------------
        if mouse_handler.is_clicked():

            bbox = mouse_handler.get_bbox()

            tracker = tracker_module.create_tracker()

            tracker_module.initialize_tracker(
                tracker, frame, bbox)

            tracking = True

            # NEW: stop detection
            detection_active = False

            mouse_handler.reset_click()

        # -----------------------------
        # TRACKING MODE
        # -----------------------------
        if tracking:

            success, bbox = tracker_module.update_tracker(
                tracker, frame)

            if success:

                visualization.draw_bbox(frame, bbox)

                obj_x, obj_y = \
                    visualization.draw_centers(frame, bbox)

                error_x = obj_x - frame_center_x
                error_y = obj_y - frame_center_y

                visualization.draw_error(frame,
                                         error_x,
                                         error_y)

                visualization.draw_status(
                    frame,
                    "Tracking Active")

            else:

                visualization.draw_status(
                    frame,
                    "Tracking Lost — Click again")

                tracking = False

                # NEW: restart detection
                detection_active = True

        else:

            if detection_active:
                visualization.draw_status(
                    frame,
                    "Detection Active - Click Object")

            else:
                visualization.draw_status(
                    frame,
                    "Click Object To Start Tracking")

        cv2.imshow(window_name, frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()