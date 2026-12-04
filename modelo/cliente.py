from .factura import Factura


class Cliente:
    def __init__(self, nombre: str, cedula: str, facturas: list[Factura] | None = None):
        if not nombre or not str(nombre).strip():
            raise ValueError("El nombre del cliente es obligatorio.")
        if not cedula or not str(cedula).strip():
            raise ValueError("La cédula del cliente es obligatoria.")

        self.nombre = str(nombre).strip()
        self.cedula = str(cedula).strip()
        self.facturas: list[Factura] = []

        if facturas:
            for fac in facturas:
                self.agregar_factura(fac)

    def agregar_factura(self, factura: Factura) -> None:
        if not isinstance(factura, Factura):
            raise TypeError("Solo se pueden asociar instancias de Factura.")
        self.facturas.append(factura)