from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
            
    def test_serializer_valid_data(self):
        data = {
            'first_number': 10.0,
            'second_number': 5.0,
            'operation': 'add',
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['first_number'], 10.0)
        self.assertEqual(validated_data['operation'], 'add')
        
    def test_serializer_invalid_data(self):
        data = {
            'first_number': 10.0,
            'second_number': 0.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Division by zero is not allowed.", serializer.errors['non_field_errors'])

    def test_serializer_division_by_zero_validation(self):
        data = {
            'first_number': 10.0,
            'second_number': 0.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        with self.assertRaises(ValidationError) as context:
            serializer.validate(data)
        self.assertEqual(str(context.exception), "['Division by zero is not allowed.']")