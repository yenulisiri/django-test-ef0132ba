from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoint for performing calculations.
    """
    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            first_number = serializer.validated_data['first_number']
            second_number = serializer.validated_data['second_number']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = first_number + second_number
                elif operation == 'subtract':
                    result = first_number - second_number
                elif operation == 'multiply':
                    result = first_number * second_number
                elif operation == 'divide':
                    result = first_number / second_number
                else:
                    return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

                serializer.validated_data['result'] = result
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)

            except ZeroDivisionError:
                return Response({"error": "Division by zero is not allowed"}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Retrieves all calculations.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    """
    API endpoint for retrieving, updating, or deleting a single calculation.
    """
    def get_object(self, pk):
        """
        Helper method to retrieve a Calculation instance by its primary key.
        """
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        Retrieves a single calculation by its primary key.
        """
        calculation = self.get_object(pk)
        if calculation is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk):
        """
        Updates an existing calculation.
        """
        calculation = self.get_object(pk)
        if calculation is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            try:
                first_number = serializer.validated_data['first_number']
                second_number = serializer.validated_data['second_number']
                operation = serializer.validated_data['operation']

                if operation == 'add':
                    result = first_number + second_number
                elif operation == 'subtract':
                    result = first_number - second_number
                elif operation == 'multiply':
                    result = first_number * second_number
                elif operation == 'divide':
                    result = first_number / second_number
                else:
                    return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

                serializer.validated_data['result'] = result
                serializer.save()
                return Response(serializer.data)
            except ZeroDivisionError:
                return Response({"error": "Division by zero is not allowed"}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Deletes a calculation.
        """
        calculation = self.get_object(pk)
        if calculation is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)