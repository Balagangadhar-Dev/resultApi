from rest_framework import serializers
from .models import Student, Subject, Result

class ResultSerializer(serializers.ModelSerializer):
    # Use subject's name instead of its ID in the API response
    subject = serializers.StringRelatedField()

    class Meta:
        model = Result
        fields = ['subject', 'marks']

class StudentSerializer(serializers.ModelSerializer):
    # Nest the results within the student data
    results = ResultSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'name', 'roll_number', 'results']
