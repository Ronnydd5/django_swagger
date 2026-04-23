from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth.models import User
from .models import CityTemperature
from .serializers import CityTemperatureSerializer
from decimal import Decimal

# Se agrupan los casos de prueba primarios para el modelo, serializador y vistas de DRF.
class CityTemperatureTests(TestCase):
    """
    Este conjunto de pruebas se encarga de validar la correcta estructura interna
    del sistema, incluyendo permisos, la persistencia en base de datos y su presentación serializada.
    """

    def setUp(self):
        # Se prepara el cliente REST y se crea un usuario simulado para pruebas
        self.client = APIClient()
        self.user = User.objects.create_user(username='tester', password='testpassword')
        
        # Se genera un registro inicial para disponer de datos base en consultas de lectura 
        self.city_weather = CityTemperature.objects.create(city='Caracas', temperature=Decimal('28.50'))
        
        # Se obtienen las URL correspondientes generadas por el router de DRF
        self.list_url = reverse('citytemperature-list')
        self.detail_url = reverse('citytemperature-detail', kwargs={'pk': self.city_weather.pk})

    def test_model_str(self):
        """ Se verifica que el método __str__ del modelo entregue un formato legible. """
        self.assertEqual(str(self.city_weather), 'Caracas - 28.50°C')

    def test_serializer_valid_data(self):
        """ Se comprueba que el serializador valide diccionarios de datos correctos exitosamente. """
        data = {'city': 'Bogotá', 'temperature': '15.00'}
        serializer = CityTemperatureSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_serializer_invalid_data(self):
        """ Se evalúa la respuesta negativa (fallo) del serializador al omitir campos obligatorios. """
        data = {'temperature': '15.00'}
        serializer = CityTemperatureSerializer(data=data)
        self.assertFalse(serializer.is_valid())

    def test_public_get_request(self):
        """ Se garantiza que un visitante no autenticado pueda recolectar los datos registrados vía GET. """
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # La lista debería estar conformada exclusivamente por el registro inicial "Caracas"
        self.assertEqual(len(response.data), 1)

    def test_unauthenticated_post_request(self):
        """ Se asegura que se rechacen las iteraciones de escritura o creación si no se inicia sesión. """
        data = {'city': 'Medellín', 'temperature': '22.00'}
        response = self.client.post(self.list_url, data)
        # Resultará en no autorizado para cumplir con su restricción de permisos
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
    def test_authenticated_post_request(self):
        """ Se valida la creación e inserción de una ciudad nueva gracias al acceso autenticado del usuario. """
        self.client.force_authenticate(user=self.user)
        data = {'city': 'Buenos Aires', 'temperature': '18.25'}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CityTemperature.objects.count(), 2)

    def test_authenticated_put_request(self):
        """ Se testea la correcta actualización transversal de una temperatura habiéndose autenticado apropiadamente. """
        self.client.force_authenticate(user=self.user)
        data = {'city': 'Caracas', 'temperature': '30.00'}
        response = self.client.put(self.detail_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Se solicita la última versión guardada en la base de datos de manera explícita
        self.city_weather.refresh_from_db()
        self.assertEqual(self.city_weather.temperature, Decimal('30.00'))

    def test_authenticated_delete_request(self):
        """ Se prueba la destrucción de un recaudo puntual garantizando la autorización provista por Token o session force. """
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(CityTemperature.objects.count(), 0)
