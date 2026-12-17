import cv2
import pygame

def open_cam():
    cam = cv2.VideoCapture(0)
    return cam

def get_frame(cam):
    cam.read()

    ok, frame = cam.read()

    if ok == False:
        return None
    else:
        return frame