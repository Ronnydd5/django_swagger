from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import CityTemperature
from .serializers import CityTemperatureSerializer


class CityTemperatureViewSet(viewsets.ModelViewSet):
    """
    Este ViewSet proporciona automáticamente todos los métodos vinculados 
    al CRUD (Crear, Leer, Actualizar y Eliminar) para gestionar las temperaturas de ciudades.
    
    Permite realizar operaciones de creación, consulta, actualización y eliminación
    de registros de temperatura asociados a una ciudad específica.
    """
    # Se consulta la base de datos para obtener todos los registros almacenados
    queryset = CityTemperature.objects.all()
    
    # Se especifica el serializador que se usará para validar y formatear los datos
    serializer_class = CityTemperatureSerializer
    
    # Se aplican los permisos exigidos: cualquier persona puede ejecutar lecturas (GET),
    # pero las acciones de escritura (POST, PUT, DELETE) requieren que el usuario esté autenticado.
    permission_classes = [IsAuthenticatedOrReadOnly]

    @swagger_auto_schema(
        operation_summary="Listar todas las temperaturas",
        operation_description="Se recuperan todos los registros de temperatura almacenados en la base de datos. "
                              "Esta operación no requiere autenticación.",
        tags=["Temperaturas"]
    )
    def list(self, request, *args, **kwargs):
        """
        Se listan todos los registros de temperatura disponibles.
        
        Esta operación permite obtener una colección completa de registros sin necesidad de autenticación.
        """
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Obtener detalles de una temperatura",
        operation_description="Se recupera un registro específico de temperatura identificado por su ID. "
                              "Esta operación no requiere autenticación.",
        tags=["Temperaturas"],
        responses={
            200: openapi.Response(
                description="Registro encontrado exitosamente",
                examples={
                    'application/json': {
                        'id': 1,
                        'city': 'Buenos Aires',
                        'temperature': 25.5,
                        'recorded_at': '2024-01-15T10:30:00Z'
                    }
                }
            ),
            404: openapi.Response(description="El registro solicitado no existe")
        }
    )
    def retrieve(self, request, *args, **kwargs):
        """
        Se obtiene un registro individual de temperatura por su identificador único.
        
        El parámetro requerido es el ID del registro que se desea consultar.
        """
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Crear nuevo registro de temperatura",
        operation_description="Se crea un nuevo registro de temperatura para una ciudad específica. "
                              "Esta operación requiere autenticación mediante token.",
        tags=["Temperaturas"],
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['city', 'temperature'],
            properties={
                'city': openapi.Schema(type=openapi.TYPE_STRING, description='Nombre de la ciudad'),
                'temperature': openapi.Schema(type=openapi.TYPE_NUMBER, format=openapi.FORMAT_FLOAT, 
                                              description='Valor de temperatura en grados Celsius'),
                'recorded_at': openapi.Schema(type=openapi.TYPE_STRING, format=openapi.FORMAT_DATETIME, 
                                              description='Fecha y hora del registro (opcional)')
            },
            example={
                'city': 'Madrid',
                'temperature': 28.5,
                'recorded_at': '2024-01-15T14:00:00Z'
            }
        ),
        responses={
            201: openapi.Response(
                description="Registro creado exitosamente",
                examples={
                    'application/json': {
                        'id': 2,
                        'city': 'Madrid',
                        'temperature': 28.5,
                        'recorded_at': '2024-01-15T14:00:00Z'
                    }
                }
            ),
            400: openapi.Response(description="Datos inválidos proporcionados"),
            401: openapi.Response(description="No autorizado - se requiere autenticación")
        }
    )
    def create(self, request, *args, **kwargs):
        """
        Se crea un nuevo registro de temperatura asociado a una ciudad.
        
        Requiere autenticación válida. Los campos obligatorios son 'city' y 'temperature'.
        El campo 'recorded_at' es opcional y si no se proporciona se usa la fecha actual.
        """
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Actualizar registro de temperatura",
        operation_description="Se actualiza completamente un registro existente de temperatura. "
                              "Esta operación requiere autenticación mediante token.",
        tags=["Temperaturas"],
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['city', 'temperature'],
            properties={
                'city': openapi.Schema(type=openapi.TYPE_STRING, description='Nombre de la ciudad'),
                'temperature': openapi.Schema(type=openapi.TYPE_NUMBER, format=openapi.FORMAT_FLOAT, 
                                              description='Valor de temperatura en grados Celsius'),
                'recorded_at': openapi.Schema(type=openapi.TYPE_STRING, format=openapi.FORMAT_DATETIME, 
                                              description='Fecha y hora del registro')
            },
            example={
                'city': 'Madrid Actualizada',
                'temperature': 30.0,
                'recorded_at': '2024-01-15T16:00:00Z'
            }
        ),
        responses={
            200: openapi.Response(
                description="Registro actualizado exitosamente",
                examples={
                    'application/json': {
                        'id': 2,
                        'city': 'Madrid Actualizada',
                        'temperature': 30.0,
                        'recorded_at': '2024-01-15T16:00:00Z'
                    }
                }
            ),
            400: openapi.Response(description="Datos inválidos proporcionados"),
            401: openapi.Response(description="No autorizado - se requiere autenticación"),
            404: openapi.Response(description="El registro solicitado no existe")
        }
    )
    def update(self, request, *args, **kwargs):
        """
        Se actualiza completamente un registro existente de temperatura.
        
        Requiere autenticación válida. Se deben proporcionar todos los campos del registro.
        """
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Actualizar parcialmente un registro",
        operation_description="Se actualizan solo los campos proporcionados de un registro existente. "
                              "Esta operación requiere autenticación mediante token.",
        tags=["Temperaturas"],
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'city': openapi.Schema(type=openapi.TYPE_STRING, description='Nombre de la ciudad'),
                'temperature': openapi.Schema(type=openapi.TYPE_NUMBER, format=openapi.FORMAT_FLOAT, 
                                              description='Valor de temperatura en grados Celsius'),
                'recorded_at': openapi.Schema(type=openapi.TYPE_STRING, format=openapi.FORMAT_DATETIME, 
                                              description='Fecha y hora del registro')
            },
            example={
                'temperature': 32.5
            }
        ),
        responses={
            200: openapi.Response(
                description="Registro actualizado parcialmente exitosamente",
                examples={
                    'application/json': {
                        'id': 2,
                        'city': 'Madrid',
                        'temperature': 32.5,
                        'recorded_at': '2024-01-15T14:00:00Z'
                    }
                }
            ),
            400: openapi.Response(description="Datos inválidos proporcionados"),
            401: openapi.Response(description="No autorizado - se requiere autenticación"),
            404: openapi.Response(description="El registro solicitado no existe")
        }
    )
    def partial_update(self, request, *args, **kwargs):
        """
        Se actualizan parcialmente los campos de un registro existente de temperatura.
        
        Requiere autenticación válida. Solo se modifican los campos proporcionados en la solicitud.
        """
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Eliminar registro de temperatura",
        operation_description="Se elimina permanentemente un registro de temperatura de la base de datos. "
                              "Esta operación requiere autenticación mediante token.",
        tags=["Temperaturas"],
        responses={
            204: openapi.Response(description="Registro eliminado exitosamente"),
            401: openapi.Response(description="No autorizado - se requiere autenticación"),
            404: openapi.Response(description="El registro solicitado no existe")
        }
    )
    def destroy(self, request, *args, **kwargs):
        """
        Se elimina un registro de temperatura de forma permanente.
        
        Requiere autenticación válida. Una vez eliminado, el registro no puede recuperarse.
        """
        return super().destroy(request, *args, **kwargs)
