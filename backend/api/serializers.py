from rest_framework import serializers
from .models import Attendee

class AttendeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendee
        # Pastikan penulisannya persis seperti ini (string '__all__'):
        fields = '__all__'