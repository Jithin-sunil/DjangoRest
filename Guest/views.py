from django.shortcuts import render
from Guest.models import *
from Guest.serializer import *
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
# Create your views here.

@api_view(['POST'])
def user(request):
    if request.method == "POST":
        data= User(data=request.data)
        if data.is_valid():
            data.save()
            return Response({"msg":"Registred.."})
        else:
            return Response(data.error)

@api_view(['POST'])
def login(request):
    if request.method == "POST":
        data = Login(data=request.data)
        if data.is_valid():
            email = data.validated_data['email']
            password = data.validated_data['password']

            usercount=tbl_user.objects.filter(user_email=email ,user_password=password).count()
            admincount=tbl_admin.objects.filter(admin_email=email ,admin_password=password).count()

            if usercount > 0:
                user=tbl_user.objects.get(user_email=email ,user_password=password)
                token = {"userid":user.id}
                return Response({"msg":"Logined Successfully..","token":token},status=200)
            elif admincount > 0:
                admin= tbl_admin.objects.get(admin_email=email,admin_password=password)
                token ={"adminid":admin.id}
                return Response({"msg":"Logined Successfully..","token":token},status=200)
            else:
                return Response({"msg":"Invalid Cred"},status=400)
        else:
            return Response(data.errors,status=400)




