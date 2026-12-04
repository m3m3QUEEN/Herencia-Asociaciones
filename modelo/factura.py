from datetime import date
from .producto_control import ProductoControl
from .antibiotico import Antibiotico


class Factura:
    def __init__(
        self,
        fecha: date,
        productos_control: list[ProductoControl] | None = None,
        antibioticos: list[Antibiotico] | None = None,
    ):
        if not isinstance(fecha, date):
            raise ValueError("La fecha de la factura es obligatoria y debe ser una fecha válida.")

        self.fecha = fecha
        self.productos_control: list[ProductoControl] = []
        self.antibioticos: list[Antibiotico] = []

        if productos_control:
            for prod in productos_control:
                self.agregar_producto_control(prod)
        if antibioticos:
            for abx in antibioticos:
                self.agregar_antibiotico(abx)

    def agregar_producto_control(self, producto: ProductoControl) -> None:
        if not isinstance(producto, ProductoControl):
            raise TypeError("Solo se pueden agregar instancias de ProductoControl.")
        self.productos_control.append(producto)

    def agregar_antibiotico(self, antibiotico: Antibiotico) -> None:
        if not isinstance(antibiotico, Antibiotico):
            raise TypeError("Solo se pueden agregar instancias de Antibiotico.")
        self.antibioticos.append(antibiotico)

    @property
    def valor_total(self) -> float:
        total_control = sum(p.valor for p in self.productos_control)
        total_abx = sum(a.precio for a in self.antibioticos)
        return float(total_control + total_abx)