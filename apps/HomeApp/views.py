import os
import cv2
from PIL import Image
from django.conf import settings
from django.shortcuts import render
from django.utils.crypto import get_random_string
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from . import ML
from .ML import Gender_Verification
from .models import GenderDetectionModels
from .serializers import GenderDetectionSerializers

class GenderVerificationView(APIView):

    def get(self,request):
        queryset=GenderDetectionModels.objects.last()
        ser=GenderDetectionSerializers(instance=queryset)

        if (ser.data["image"] ) and (ser.data["face"]) is not None:
            clean_data=((ser.data.get("face")).split(","))
            del clean_data[-1]
            return Response({
                "item": ser.data.get("image"),
                "faces": clean_data
            })

        else:
            return Response({
                "message":"Error"
            })


    def post(self,request):

        image=request.data["image"]

        if image:
            # if GenderDetectionModels.objects.last():
            #     instance=GenderDetectionModels.objects.last()
            #     face_del=instance.face.split(" ")
            #     for item in face_del:
            #         if item != "":
            #             image_path = os.path.join(settings.MEDIA_ROOT, item[7:])
            #             print(image_path)
            #             if os.path.exists(image_path):
            #                 os.remove(image_path)
            #             else:
            #                 print("The file does not exist")
            #
            #
            #
            #     GenderDetectionModels.objects.last().delete()

            image = Image.open(image).convert('RGB')
            image_name = f"result_image-{get_random_string(5)}.png"
            image_path = os.path.join(settings.MEDIA_ROOT, image_name)
            image.save(image_path)
            image_2,face=Gender_Verification(image_path)
            cv2.imwrite(image_path, image_2)
            GenderDetectionModels.objects.create(image=image_name,face=face)
            queryset = GenderDetectionModels.objects.last()
            ser = GenderDetectionSerializers(instance=queryset)
            clean_data=((ser.data.get("face")).split(","))
            del clean_data[-1]

            return Response({
                "message":"suces",
                "item": ser.data["image"],
                "faces":clean_data
            })
        else:
            return Response({"message": "error"}, status=404)