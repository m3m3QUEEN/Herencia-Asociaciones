from .producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion: int,
        valor: float,
        periodo_carencia: int,
    ):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        if periodo_carencia is None or periodo_carencia < 0:
            raise ValueError("El periodo de carencia es obligatorio y no puede ser negativo.")
        self.periodo_carencia = int(periodo_carencia)