from rest_framework import serializers
from Guest.models import tbl_user
from Admin.models import *

class User(serializers.ModelSerializer):
    class Meta:
        model = tbl_user
        fields = '__all__'

class Login(serializers.Serializer):
    email = serializers.CharField(max_length=50)
    password = serializers.CharField(max_length=20)