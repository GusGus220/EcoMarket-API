from sqlalchemy import Column, String, Numeric, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
import datetime
from app.database import Base


class ClienteDB(Base):
    __tablename__ = "clientes"
    id_cliente = Column(String(50), primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    direccion = Column(String(255), nullable=False)


class ProductoDB(Base):
    __tablename__ = "productos"
    id_producto = Column(String(50), primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    # CORRECCIÓN AQUÍ: Se usa Numeric en lugar de Decimal
    precio = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False)


class PedidoDB(Base):
    __tablename__ = "pedidos"
    id_pedido = Column(String(50), primary_key=True, index=True)
    id_cliente = Column(String(50), ForeignKey("clientes.id_cliente"))
    fecha = Column(DateTime, default=datetime.datetime.utcnow)
    estado = Column(String(30), nullable=False, default="Pendiente")
    # CORRECCIÓN AQUÍ: También cambiamos a Numeric para el total del pedido
    total = Column(Numeric(10, 2), nullable=False)
