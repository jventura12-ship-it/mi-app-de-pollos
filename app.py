import streamlit as st

# Configuración de la página (para que se adapte mejor al celular)
st.set_page_config(page_title="Control Pollos", layout="centered")

st.title("🍗 Control del Negocio de Pollos")
st.write("Gestiona tu inventario, clientes y boletas desde aquí.")

# Creamos las 3 pestañas principales de la aplicación
pestaña1, pestaña2, pestaña3 = st.tabs(["⚖️ Control de Peso", "👥 Clientes", "🧾 Crear Boleta"])

# --- SECCIÓN 1: CONTROL DE PESO ---
with pestaña1:
    st.header("Balance de Mercadería")
    
    # Cuadros para ingresar datos con botones de + y -
    peso_entrada = st.number_input("Peso de Entrada (Kilos que compraste):", min_value=0.0, step=0.1)
    peso_salida = st.number_input("Peso de Salida (Kilos vendidos/asignados):", min_value=0.0, step=0.1)
    
    # Cálculo automático
    stock_actual = peso_entrada - peso_salida
    
    st.metric(label="Stock Actual en Local (Kilos)", value=f"{stock_actual:.2f} kg")
    
    if st.button("Guardar Registro de Peso"):
        st.success("¡Peso registrado con éxito!")

# --- SECCIÓN 2: DIRECTORIO DE CLIENTES ---
with pestaña2:
    st.header("Registro de Clientes")
    
    nombre = st.text_input("Nombre del Cliente:")
    celular = st.text_input("Número de Celular:")
    notas = st.text_area("Notas Extra (Ej: Prefiere pechuga, paga con yape, etc.):")
    
    if st.button("Guardar Cliente"):
        if nombre and celular:
            st.success(f"Cliente '{nombre}' guardado correctamente.")
        else:
            st.warning("Por favor, llena el nombre y celular.")

# --- SECCIÓN 3: GENERADOR DE BOLETAS ---
with pestaña3:
    st.header("Generar Boleta para WhatsApp")
    
    c_nombre = st.text_input("Nombre para la boleta:")
    kilos_vendidos = st.number_input("Kilos que lleva:", min_value=0.0, step=0.1)
    precio_por_kilo = st.number_input("Precio por Kilo ($):", min_value=0.0, step=0.1)
    
    total = kilos_vendidos * precio_por_kilo
    st.subheader(f"Total a pagar: ${total:.2f}")
    
    # Texto limpio listo para copiar y pegar en WhatsApp
    texto_boleta = f"🍗 *BOLETA DE VENTA* 🍗\n\n👤 *Cliente:* {c_nombre}\n⚖️ *Kilos:* {kilos_vendidos} kg\n💵 *Precio x kg:* ${precio_por_kilo:.2f}\n\n💰 *Total a pagar:* ${total:.2f}\n\n¡Gracias por su compra! 😊"
    
    st.text_area("Texto listo para WhatsApp (Copia y pega):", value=texto_boleta, height=150)