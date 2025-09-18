from rest_framework import serializers
from api.models import Patient, Doctor,Appointment
from django.contrib.auth.models import User



class PatientSerializer(serializers.ModelSerializer):
    slug =serializers.CharField(read_only=True)
    class Meta:
        model = Patient
        fields='__all__'


class DoctorSerializer(serializers.ModelSerializer):
    slug = serializers.CharField(read_only=True)  
    class Meta:
        model = Doctor
        fields ='__all__'      


class AppointmentSerializer(serializers.ModelSerializer):
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)
    patient_id= serializers.PrimaryKeyRelatedField(
        queryset=Patient.objects.all(), source="patient", write_only=True
    )
    doctor_id= serializers.PrimaryKeyRelatedField(
        queryset=Doctor.objects.all(), source="doctor", write_only=True
    )
    
    class Meta:
        model = Appointment
        fields ='__all__'



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','email','password']



    def create(self,validated_data):
        user = User.objects.create_user(
            username = validated_data['username'],
            email = validated_data['email'],
            password = validated_data['password']
        )

        return user
