from django.db import models

# Se define el modelo para almacenar las temperaturas de las ciudades
class CityTemperature(models.Model):
    """
    Representa el registro de temperatura de una ciudad específica.
    """
    
    # Se añade un campo de caracteres para el nombre de la ciudad, asegurando que sea único
    city = models.CharField(max_length=150, unique=True)
    
    # Se implementa un campo decimal para almacenar la temperatura con precisión decimal
    temperature = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Se introduce un campo de fecha y hora que se actualizará automáticamente en cada guardado
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        # Se retorna una representación legible en cadena de texto del modelo
        return f"{self.city} - {self.temperature}°C"
