# sistema.py
from abc import ABC, abstractmethod
import logging

# 1. CONFIGURACIÓN DEL LOGGER (Archivo de registro de errores)
logging.basicConfig(
    filename='app_logs.log',
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# 2. EXCEPCIONES PERSONALIZADAS
class SoftwareFJException(Exception):
    """Excepción base para el sistema"""
    pass

class ClienteInvalidoError(SoftwareFJException):
    pass

class ReservaError(SoftwareFJException):
    pass


# 3. CLASE ABSTRACTA GENERAL ENTIDAD
class EntidadSistema(ABC):
    @abstractmethod
    def obtener_id(self):
        pass


# 4. CLASE CLIENTE (Con encapsulación y validaciones estrictas)
class Cliente(EntidadSistema):
    def __init__(self, id_cliente: int, nombre: str, email: str):
        self._id_cliente = id_cliente
        self.nombre = nombre
        self.email = email  # Esto dispara el setter automáticamente

    def obtener_id(self):
        return self._id_cliente

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor: str):
        # Validación estricta
        if "@" not in valor or "." not in valor:
            raise ClienteInvalidoError(f"El correo '{valor}' no tiene un formato válido.")
        self._email = valor


# 5. CLASE ABSTRACTA SERVICIO (Polimorfismo)
class Servicio(ABC):
    def __init__(self, id_servicio: int, costo_base: float):
        self.id_servicio = id_servicio
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, **kwargs) -> float:
        """Método sobrecargado mediante argumentos opcionales (**kwargs)"""
        pass

    @abstractmethod
    def describir(self) -> str:
        pass


# 6. TRES SERVICIOS ESPECIALIZADOS (Heredan de Servicio)
class ReservaSala(Servicio):
    def calcular_costo(self, horas=1, es_fin_de_semana=False):
        costo = self.costo_base * horas
        if es_fin_de_semana:
            costo *= 1.20  # 20% más los fines de semana
        return costo

    def describir(self):
        return "Reserva de Sala de Juntas / Capacitaciones"


class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias=1, descuento=0.0):
        costo = self.costo_base * dias
        return costo * (1 - descuento)

    def describir(self):
        return "Alquiler de Computadores/Proyectores"


class Asesoria(Servicio):
    def calcular_costo(self, horas=1):
        if horas <= 0:
            raise ValueError("Las horas de asesoría deben ser mayores a cero.")
        return self.costo_base * horas

    def describir(self):
        return "Asesoría de Software Especializada"


# 7. CLASE RESERVA
class Reserva(EntidadSistema):
    def __init__(self, id_reserva: int, cliente: Cliente, servicio: Servicio, **detalles_costo):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio
        self.estado = "Pendiente"
        # Intentamos calcular el costo usando los parámetros enviados
        try:
            self.costo_total = self.servicio.calcular_costo(**detalles_costo)
        except Exception as e:
            # Encadenamiento de excepciones solicitado por la guía
            raise ReservaError("No se pudo calcular el costo de la reserva.") from e

    def obtener_id(self):
        return self.id_reserva

    def confirmar(self):
        if self.estado == "Cancelada":
            raise ReservaError("No se puede confirmar una reserva que ya fue cancelada.")
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"