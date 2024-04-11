from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import GenderDetectionModels
from .serializers import GenderDetectionSerializers
@api_view()
def home_view(request):

    return  Response(data={
"message":"Hi im restFramework"
    })


class HomeCBV(APIView):

    def get(self,request):

        return Response(data={"1":"mahdi","2":"tannaz","3":"reza","4":"ali","5":"abbas"})

    def post(self,request):

        data=request.data
        print(data)

        return Response({
            "message":f"{data.get('name')} {data.get('image')}"
        })


class GenderVerificationView(APIView):

    def get(self,request):
        queryset=GenderDetectionModels.objects.last()
        ser=GenderDetectionSerializers(instance=queryset)

        return Response({
            "item":ser.data
        })

    def post(self,request):

        data=request.data["image"]
        GenderDetectionModels.objects.create(image=data)
        return Response({"message":"sucsess"},status=200)