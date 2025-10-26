def test_get_calculations(self):
        url = self.calculation_list_url  # Assuming you have a URL for listing calculations

        Calculation.objects.create(first_number=10.0, second_number=5.0, operation='add', result=15.0)
        Calculation.objects.create(first_number=20.0, second_number=10.0, operation='subtract', result=10.0)

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertEqual(len(response.data), 2)  # Check if the number of calculations matches

        self.assertEqual(response.data[0]['first_number'], 10.0)
        self.assertEqual(response.data[0]['second_number'], 5.0)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], 15.0)

        self.assertEqual(response.data[1]['first_number'], 20.0)
        self.assertEqual(response.data[1]['second_number'], 10.0)
        self.assertEqual(response.data[1]['operation'], 'subtract')
        self.assertEqual(response.data[1]['result'], 10.0)

    def test_post_valid_calculation(self):
        url = self.calculation_list_url  # Assuming you have a URL for creating calculations

        data = {'first_number': 7.0, 'second_number': 3.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.assertEqual(response.data['result'], 21.0)

        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.first_number, 7.0)
        self.assertEqual(calculation.second_number, 3.0)
        self.assertEqual(calculation.operation, 'multiply')
        self.assertEqual(calculation.result, 21.0)  # Check calculated result

    def test_post_calculation_detail_rejects_invalid_operation(self):
        url = self.calculation_list_url
        data = {'first_number': 7.0, 'second_number': 3.0, 'operation': 'invalid_operation'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.assertIn("Invalid operation", str(response.content))

        self.assertEqual(Calculation.objects.count(), 0)