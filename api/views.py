from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Appointment, Doctor, Patient
from api.serializer import AppointmentSerializer, DoctorSerializer, PatientSerializer, RegisterSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView



# Create your views here.

class PatientViewSet(ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields  = ['name','email','phone']
    search_fields  = ['name']
    ordering_fields   = ['created_at','name']


class DoctorViewSet(ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['name','speciality','phone']
    search_fields = ['name','speciality']
    ordering_fields = ['created_at','name']


class AppointmentViewSet(ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['patient','doctor','status','date']
    search_fields = ['patient__name','doctor__name']
    ordering_fields = ['date', 'created_at']


class RegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"User created Successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)