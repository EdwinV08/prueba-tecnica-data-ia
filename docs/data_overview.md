# Descripción de los Datos

La base de datos analizada corresponde a un conjunto de transacciones comerciales almacenadas en SQLite.

## Tipo de datos
Los datos son de tipo **transaccional**, donde cada fila representa una línea de factura asociada a la venta (o devolución) de un producto.

## Variables disponibles

- **Factura (TEXT)**  
  Identificador único de la transacción.

- **CodigoStock (TEXT)**  
  Código único del producto.

- **Descripcion (TEXT)**  
  Nombre descriptivo del producto.

- **Cantidad (INTEGER)**  
  Número de unidades vendidas. Valores negativos indican devoluciones.

- **FechaFactura (TIMESTAMP)**  
  Fecha y hora en que se realizó la transacción.

- **Precio (REAL)**  
  Precio unitario del producto en la transacción.

- **IDCliente (REAL)**  
  Identificador único del cliente. Puede contener valores nulos.

- **Pais (TEXT)**  
  País de residencia del cliente.

## Observaciones iniciales
- Existen devoluciones representadas por cantidades negativas.
- Es posible la presencia de clientes sin identificación.
- La granularidad del dato es a nivel de línea de factura.
