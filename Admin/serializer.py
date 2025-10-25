from rest_framework import serializers
from Admin.models import *


class District(serializers.ModelSerializer):
    class Meta:
        model = tbl_district
        fields = ['id','district_name']

class Admin(serializers.ModelSerializer):
    class Meta:
        model = tbl_admin
        fields=['id','admin_name','admin_email','admin_password']

class Place(serializers.ModelSerializer):
    district_data = District(source='district',read_only=True)
    class Meta:
        model=tbl_place
        fields='__all__'