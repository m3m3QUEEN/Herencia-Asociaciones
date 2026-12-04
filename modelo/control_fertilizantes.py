from datetime import date
from .producto_control import ProductoControl


class ControlFertilizantes(ProductoControl):
    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion: int,
        valor: float,
        fecha_ultima_aplicacion: date,
    ):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        if not isinstance(fecha_ultima_aplicacion, date):
            raise ValueError("La fecha de última aplicación es obligatoria y debe ser una fecha válida.")
        self.fecha_ultima_aplicacion = fecha_ultima_aplicacion