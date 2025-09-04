from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer

# We have removed the StudentListView as it's no longer needed.

class StudentDetailView(APIView):
    """
    API view to get the detailed results for a single student by roll number.
    This is now the only view we need.
    """
    def get(self, request, roll_number, format=None):
        try:
            # Find the student with the matching roll number
            student = Student.objects.get(roll_number=roll_number)
            # Serialize the student data into a JSON format
            serializer = StudentSerializer(student)
            return Response(serializer.data)
        except Student.DoesNotExist:
            # If no student is found, return a 404 error
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)

