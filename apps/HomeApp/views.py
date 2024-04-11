from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

@api_view()
def home_view(request):

    return  Response(data={
"message":"Hi im restFramework"
    })


class HomeCBV(APIView):

    def get(self,request):

        return Response(data={"1":"mahdi","2":"tannaz","3":"reza","4":"ali","5":"abbas"})