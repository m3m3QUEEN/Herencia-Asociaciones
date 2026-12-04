class ProductoControl:
    def __init__(self, registro_ica: str, nombre: str, frecuencia_aplicacion: int, valor: float):
        if not registro_ica or not str(registro_ica).strip():
            raise ValueError("El registro ICA es obligatorio.")
        if not nombre or not str(nombre).strip():
            raise ValueError("El nombre del producto es obligatorio.")
        if frecuencia_aplicacion is None or frecuencia_aplicacion <= 0:
            raise ValueError("La frecuencia de aplicación debe ser un entero positivo (días).")
        if valor is None or valor <= 0:
            raise ValueError("El valor del producto debe ser mayor que cero.")

        self.registro_ica = str(registro_ica).strip()
        self.nombre = str(nombre).strip()
        self.frecuencia_aplicacion = int(frecuencia_aplicacion)
        self.valor = float(valor)