import cv2
import numpy as np
from deepface import DeepFace
import os

from django.utils.crypto import get_random_string

from GenderVerificationApi import settings

STATIC_DIR=settings.STATIC_DIR

def Gender_Verification(image_path):

    image = cv2.imread(image_path)
    face_cascade = cv2.CascadeClassifier(os.path.join(STATIC_DIR,"heer-algoritm/haarcascade_frontalface_default.xml"))
    face,number_of_detaction=face_cascade.detectMultiScale2(image,scaleFactor=1.05,minNeighbors=10)
    font = cv2.FONT_HERSHEY_SIMPLEX
    faces=""

    fontScale = 1
    color = (255, 0, 0)
    thickness = 2

    for x, y, h, w in face:

        cv2.rectangle(image, (x, y), (x + h, y + w), (80, 190, 250), 2)
        test = image[y:y + h, x:x + w]

        image_name = f"test_image-{get_random_string(5)}.png"
        image_path = os.path.join(settings.MEDIA_ROOT, image_name)
        cv2.imwrite(image_path,test)
        faces+=(f"/media/{image_name} ")

        try:

            objs = DeepFace.analyze(test,
                                    actions=['gender'])
        except ValueError:
            continue

        rr = objs[0]
        gens = rr["gender"]

        if gens["Woman"] > gens["Man"]:
            cv2.putText(image, 'zan', (x, y), font,
                        fontScale, color, thickness, cv2.LINE_AA)
        else:
            cv2.putText(image, 'Mard', (x, y), font,
                        fontScale, color, thickness, cv2.LINE_AA)




    return [image,faces]



def Age_Detection(image_path):

    image = cv2.imread(image_path)
    face_cascade = cv2.CascadeClassifier(os.path.join(STATIC_DIR, "heer-algoritm/haarcascade_frontalface_default.xml"))
    face, number_of_detaction = face_cascade.detectMultiScale2(image, scaleFactor=1.05, minNeighbors=10)
    font = cv2.FONT_HERSHEY_SIMPLEX

    fontScale = 1
    color = (255, 255, 140)
    thickness = 2

    for x, y, h, w in face:

        cv2.rectangle(image, (x, y), (x + h, y + w), (80, 190, 250), 2)
        test = image[y:y + h, x:x + w]

        try:

            objs = DeepFace.analyze(test,
                                    actions=['age'])
        except ValueError:
            continue




        rr = objs[0]
        age = rr["age"]


        cv2.putText(image, str(age), (x, y), font,fontScale, color, thickness, cv2.LINE_AA)


    return image






