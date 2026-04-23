from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CityTemperatureViewSet

# Se inicializa el enrutador predeterminado de DRF
router = DefaultRouter()

# Se registra el ViewSet en el enrutador para generar automáticamente las URLs de CRUD
# Esto mapeará rutas como GET /temperatures/, POST /temperatures/, GET /temperatures/1/, etc.
router.register(r'temperatures', CityTemperatureViewSet)

# Se definen los patrones de URL que serán exportados por la aplicación
urlpatterns = [
    # Se incluyen las rutas autogeneradas por el enrutador en el listado base
    path('', include(router.urls)),
]
