class Antibiotico:
    TIPOS_ANIMALES_VALIDOS = ("Bovinos", "Caprinos", "Porcinos")

    def __init__(self, nombre: str, dosis: float, tipo_animal: str, precio: float):
        if not nombre or not str(nombre).strip():
            raise ValueError("El nombre del antibiótico es obligatorio.")
        if dosis is None or not (400 <= float(dosis) <= 600):
            raise ValueError("La dosis es obligatoria y debe estar entre 400 Kg y 600 Kg.")
        if not tipo_animal or str(tipo_animal).strip().capitalize() not in self.TIPOS_ANIMALES_VALIDOS:
            raise ValueError(
                f"El tipo de animal es obligatorio y debe ser uno de: {', '.join(self.TIPOS_ANIMALES_VALIDOS)}."
            )
        if precio is None or precio <= 0:
            raise ValueError("El precio del antibiótico debe ser mayor que cero.")

        self.nombre = str(nombre).strip()
        self.dosis = float(dosis)
        self.tipo_animal = str(tipo_animal).strip().capitalize()
        self.precio = float(precio)