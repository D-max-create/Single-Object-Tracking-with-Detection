import cv2
import config

# Global variables
click_bbox = None
clicked = False


def mouse_callback(event, x, y, flags, param):
    global click_bbox, clicked

    if event == cv2.EVENT_LBUTTONDOWN:

        width = config.BBOX_WIDTH
        height = config.BBOX_HEIGHT

        bbox_x = int(x - width / 2)
        bbox_y = int(y - height / 2)

        click_bbox = (bbox_x, bbox_y, width, height)

        clicked = True


def get_bbox():
    global click_bbox
    return click_bbox


def reset_click():
    global clicked
    clicked = False


def is_clicked():
    return clicked