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

        return Response({
            "item":ser.data["image"],
            "faces":(ser.data["face"]).split(" ")
        })

    def post(self,request):

        image=request.data["image"]

        if image:
            image = Image.open(image).convert('RGB')
            image_name = f"webcam_image-{get_random_string(5)}.png"
            image_path = os.path.join(settings.MEDIA_ROOT, image_name)
            image.save(image_path)
            image_2,face=Gender_Verification(image_path)
            image_name = f"gens_image-{get_random_string(5)}.png"
            image_path = os.path.join(settings.MEDIA_ROOT, image_name)
            cv2.imwrite(image_path, image_2)
            GenderDetectionModels.objects.create(image=image_name,face=face)

            return Response({"message":"sucsess"},status=200)
        else:
            return Response({"message": "error"}, status=404)