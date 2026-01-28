import streamlit as st
import pandas as pd

# Título de la aplicación
st.title('Registro de Compras de Supermercado El Potro')

# Inicializar variables
if 'productos' not in st.session_state:
    st.session_state.productos = []

# Función para agregar un producto
def agregar_producto():
    nombre = st.text_input('Nombre del producto')
    precio = st.number_input('Precio del producto', min_value=0.0, format='%.2f')
    cantidad = st.number_input('Cantidad', min_value=1)
    if st.button('Agregar producto'):
        total = precio * cantidad
        st.session_state.productos.append({'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'total': total})
        st.success(f'Producto {nombre} agregado con éxito!')

# Agregar impuesto
TASA_IMPUESTO = 0.15  # 15% de impuesto

# Función para mostrar el detalle de compra
def mostrar_detalle():
    if st.session_state.productos:
        st.write('### Detalle de Compra')
        total_ventas = 0
        total_impuesto = 0
        # Crear un DataFrame para organizar los datos
        datos = []
        for producto in st.session_state.productos:
            datos.append({
                'Producto': producto['nombre'],
                'Precio': f'${producto["precio"]:.2f}',
                'Cantidad': producto['cantidad'],
                'Total': f'${producto["total"]:.2f}'
            })
            total_ventas += producto['total']
        total_impuesto = total_ventas * TASA_IMPUESTO
        total_final = total_ventas + total_impuesto
        # Crear un DataFrame y mostrarlo como tabla
        df = pd.DataFrame(datos)
        st.dataframe(df)
        st.write(f'**Total de Ventas: ${total_ventas:.2f}**')
        st.write(f'**Impuesto (15%): ${total_impuesto:.2f}**')
        st.write(f'**Total Final: ${total_final:.2f}**')
    else:
        st.write('No hay productos registrados.')

# Agregar producto
agregar_producto()

# Mostrar detalle de compra
mostrar_detalle()