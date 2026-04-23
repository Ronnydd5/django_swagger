from rest_framework import serializers
from .models import CityTemperature

# Se declara un serializador para el modelo CityTemperature
class CityTemperatureSerializer(serializers.ModelSerializer):
    """
    Este serializador maneja la conversión de los datos del modelo CityTemperature
    entre los formatos de un objeto de Python y representaciones como JSON.
    """
    class Meta:
        # Se asocia el serializador con el modelo CityTemperature
        model = CityTemperature
        # Se incluyen todos los campos disponibles del modelo en la serialización
        fields = '__all__'
        # Opcionalmente, se podría declarar last_updated como de solo lectura
        # aunque auto_now=True ya lo hace inherentemente
        read_only_fields = ('last_updated',)
