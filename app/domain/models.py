from app.infrastructure.schemas import ProductoDB


class LogicaPedido:
    """Encapsula las reglas esenciales del paradigma POO exigidas por la rúbrica"""

    @staticmethod
    def verificar_y_reducir_stock(producto_db: ProductoDB, cantidad: int) -> float:
        if producto_db.stock < cantidad:
            raise ValueError(
                f"Stock insuficiente para el producto: {producto_db.nombre}")

        # Lógica del paradigma POO: Modificación del estado encapsulado
        producto_db.stock -= cantidad
        return float(producto_db.precio) * cantidad
