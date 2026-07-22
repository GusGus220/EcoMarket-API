from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.infrastructure.schemas import PedidoDB, ProductoDB, ClienteDB
from app.domain.models import LogicaPedido
from pydantic import BaseModel
import uuid

router = APIRouter()

# --- Esquemas de Validación de Entrada (Pydantic) ---


class ItemPedidoInput(BaseModel):
    id_producto: str
    cantidad: int


class PedidoInput(BaseModel):
    id_cliente: str
    items: list[ItemPedidoInput]


class ClienteInput(BaseModel):
    id_cliente: str
    nombre: str
    direccion: str


# --- Endpoints de la API REST ---

@router.post("/pedidos/", status_code=status.HTTP_201_CREATED)
def crear_pedido(payload: PedidoInput, db: Session = Depends(get_db)):
    # 1. Validar la existencia del cliente en la infraestructura cloud/local
    cliente = db.query(ClienteDB).filter(
        ClienteDB.id_cliente == payload.id_cliente).first()
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El cliente especificado no existe en el sistema."
        )

    monto_total = 0.0

    # 2. Procesar los ítems aplicando el comportamiento POO
    for item in payload.items:
        producto = db.query(ProductoDB).filter(
            ProductoDB.id_producto == item.id_producto).first()
        if not producto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID '{item.id_producto}' no encontrado."
            )

        try:
            # Invocamos el comportamiento encapsulado en la capa de dominio puro
            subtotal = LogicaPedido.verificar_y_reducir_stock(
                producto, item.cantidad)
            monto_total += subtotal
        except ValueError as e:
            db.rollback()  # Transaccionalidad atómica ante fallos de stock
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )

    # 3. Instanciar y persistir la entidad física del Pedido
    nuevo_pedido = PedidoDB(
        id_pedido=str(uuid.uuid4())[:8].upper(),
        id_cliente=payload.id_cliente,
        estado="Listo para Despacho",
        total=monto_total
    )

    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)

    return {
        "mensaje": "Proceso de despacho automatizado exitosamente",
        "id_pedido": nuevo_pedido.id_pedido,
        "monto_total": float(nuevo_pedido.total),
        "estado_logistico": nuevo_pedido.estado
    }


@router.post("/clientes/", status_code=status.HTTP_201_CREATED)
def registrar_nuevo_cliente(payload: ClienteInput, db: Session = Depends(get_db)):
    # Evitar duplicados en el identificador único
    existe = db.query(ClienteDB).filter(
        ClienteDB.id_cliente == payload.id_cliente).first()
    if existe:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El código de cliente ya está registrado."
        )

    nuevo_cliente = ClienteDB(
        id_cliente=payload.id_cliente,
        nombre=payload.nombre,
        direccion=payload.direccion
    )
    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)
    return {"mensaje": f"Cliente {nuevo_cliente.nombre} registrado con éxito."}


# Corrección al final de app/api/routes.py

# O simplemente quita el parámetro para que FastAPI lo infiera solo:
@router.get("/productos/", response_model=list[ClienteInput])
@router.get("/productos/")
def listar_productos(db: Session = Depends(get_db)):
    # Jala todos los productos registrados en la base de datos de XAMPP
    return db.query(ProductoDB).all()

# Agregar al final de app/api/routes.py


class ProductoInput(BaseModel):
    id_producto: str
    nombre: str
    precio: float
    stock: int


@router.post("/productos/", status_code=status.HTTP_201_CREATED)
def registrar_o_abastecer_producto(payload: ProductoInput, db: Session = Depends(get_db)):
    # Buscar si el producto ya existe para actualizar stock, o crearlo si es nuevo
    producto = db.query(ProductoDB).filter(
        ProductoDB.id_producto == payload.id_producto).first()

    if producto:
        producto.stock += payload.stock
        producto.precio = payload.precio
        mensaje = f"Stock actualizado para {producto.nombre}. Nuevo total: {producto.stock} uds."
    else:
        nuevo_producto = ProductoDB(
            id_producto=payload.id_producto,
            nombre=payload.nombre,
            precio=payload.precio,
            stock=payload.stock
        )
        db.add(nuevo_producto)
        mensaje = f"Nuevo producto '{nuevo_producto.nombre}' registrado en el catálogo."

    db.commit()
    return {"mensaje": mensaje}


@router.get("/productos/siguiente-id")
def obtener_siguiente_id(db: Session = Depends(get_db)):
    # 1. Traer todos los códigos de producto actuales
    ids = db.query(ProductoDB.id_producto).all()

    # 2. Filtrar y extraer la parte numérica (ej: 'PROD-04' -> 4)
    numeros = []
    for (id_prod,) in ids:
        if id_prod.startswith("PROD-"):
            try:
                num = int(id_prod.split("-")[1])
                numeros.append(num)
            except ValueError:
                continue

    # 3. Si no hay productos, empezamos en 1. Si hay, sumamos 1 al mayor.
    siguiente_num = max(numeros) + 1 if numeros else 1

    # 4. Devolvemos el string formateado con dos dígitos (ej: PROD-11)
    return {"siguiente_id": f"PROD-{siguiente_num:02d}"}
