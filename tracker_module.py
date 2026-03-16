import cv2


def create_tracker():

    version = cv2.__version__.split('.')

    if int(version[0]) >= 4:
        tracker = cv2.legacy.TrackerCSRT_create()
    else:
        tracker = cv2.TrackerCSRT_create()

    return tracker


def initialize_tracker(tracker, frame, bbox):

    tracker.init(frame, bbox)


def update_tracker(tracker, frame):

    success, bbox = tracker.update(frame)

    return success, bbox