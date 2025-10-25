from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from Admin.serializer import *




# Create your views here.
@api_view(['GET'])
def home(request):
    return Response({"msg":"Welcome"})

@api_view(['POST','GET'])
def district(request):
    if request.method == "GET":
        data=District(tbl_district.objects.all(),many=True)
        return Response(data.data,status=200)
    if request.method == "POST":
        data = District(data=request.data)
        if data.is_valid():
            data.save()
            return Response({"msg":"Inserted.."},status=200)
        else:
            return Response(data.error,status=400)

@api_view(['DELETE'])
def deldistrict(request,id):
    if request.method == "DELETE":
        tbl_district.objects.get(id=id).delete()
        return Response({"msg":"Data Deleted.."},status=200)

@api_view(['PUT'])
def editdistrict(request,id):
    if request.method == "PUT":
        data=District(tbl_district.objects.get(id=id),data=request.data)
        if data.is_valid():
            data.save()
            return Response({"msg":"Data Updated.."})
        else:
            return Response(data.error)

@api_view(['POST','GET'])
def adminreg(request):
    if request.method == "GET":
        data=Admin(tbl_admin.objects.all(),many=True)
        return Response(data.data)
    if request.method == "POST":
        data=Admin(data=request.data)
        if data.is_valid():
            data.save()
            return Response({"msg":"Data Inserted.."},status=200)
        else:
            return Response(data.error,status=400)


@api_view(['POST','GET'])
def place(request):
    if request.method == "GET":
        data=Place(tbl_place.objects.all(),many=True)
        return Response(data.data)
    if request.method == "POST":
        data=Place(data=request.data)
        if data.is_valid():
            data.save()
            return Response({"msg":"Data Added"})
        else:
            return Response(data.error)
        
@api_view(['DELETE'])
def delplace(request,id):
    if request.method == "DELETE":
        data=tbl_place.objects.get(id=id).delete()
        return Response({"msg":"Data Deleted.."})
        

@api_view(['PUT'])
def editplace(request, id):
    if request.method == "PUT":
        data = Place(tbl_place.objects.get(id=id), data=request.data)
        if data.is_valid():
            data.save()
            return Response({"msg":"Data Updated Sucessfully"})
        else:
            return Response(data.errors)