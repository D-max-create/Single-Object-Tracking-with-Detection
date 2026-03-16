import cv2
import config


def draw_bbox(frame, bbox):
    x, y, w, h = [int(v) for v in bbox]

    cv2.rectangle(
        frame,
        (x, y),
        (x + w, y + h),
        config.COLOR_BOX,
        2
    )


def draw_centers(frame, bbox):
    x, y, w, h = [int(v) for v in bbox]

    obj_x = int(x + w / 2)
    obj_y = int(y + h / 2)

    cv2.circle(
        frame,
        (obj_x, obj_y),
        5,
        config.COLOR_OBJECT_CENTER,
        -1
    )

    return obj_x, obj_y


def draw_frame_center(frame):

    height, width = frame.shape[:2]

    center_x = int(width / 2)
    center_y = int(height / 2)

    cv2.drawMarker(
        frame,
        (center_x, center_y),
        config.COLOR_FRAME_CENTER,
        markerType=cv2.MARKER_CROSS,
        markerSize=20,
        thickness=2
    )

    return center_x, center_y


def draw_error(frame, error_x, error_y):

    text = f"Error X: {int(error_x)}   Error Y: {int(error_y)}"

    cv2.putText(
        frame,
        text,
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        config.COLOR_TEXT,
        2
    )


def draw_status(frame, status):

    cv2.putText(
        frame,
        status,
        (20, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        config.COLOR_TEXT,
        2
    )