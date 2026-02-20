import requests
import json

BASE_URL = "http://localhost:8000/api/productos/"

# ─────────────────────────────────────────────
# Utilidad para imprimir respuestas
# ─────────────────────────────────────────────
def imprimir_respuesta(metodo, response):
    print(f"\n{'='*50}")
    print(f"  {metodo}")
    print(f"{'='*50}")
    print(f"  Status Code : {response.status_code}")
    try:
        print(f"  Respuesta   : {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception:
        print(f"  Respuesta   : {response.text}")
    print(f"{'='*50}\n")


# ─────────────────────────────────────────────
# 1. GET - Listar todos los productos
# ─────────────────────────────────────────────
def listar_productos():
    try:
        response = requests.get(BASE_URL)
        imprimir_respuesta("GET - Listar productos", response)
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor. ¿Está corriendo Django?")


# ─────────────────────────────────────────────
# 2. POST - Crear un nuevo producto
# ─────────────────────────────────────────────
def crear_producto():
    nuevo_producto = {
        "nombre": "Laptop Gaming",
        "precio": "1299.99",
        "stock": 10,
        "descripcion": "Laptop de alto rendimiento para gaming"
    }
    try:
        # json=data agrega automáticamente el header Content-Type: application/json
        response = requests.post(BASE_URL, json=nuevo_producto)
        imprimir_respuesta("POST - Crear producto", response)
        # Retornamos el ID para usarlo después
        if response.status_code == 201:
            return response.json().get("id")
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor.")
    return None


# ─────────────────────────────────────────────
# 3. PUT - Reemplazo total del producto
# ─────────────────────────────────────────────
def actualizar_producto_put(producto_id):
    """
    PUT reemplaza TODOS los campos del objeto.
    Si omites un campo, puede quedar vacío o con valor por defecto.
    """
    datos_completos = {
        "nombre": "Laptop Gaming Pro",
        "precio": "1499.99",
        "stock": 8,
        "descripcion": "Versión Pro con más RAM y almacenamiento"
    }
    try:
        response = requests.put(f"{BASE_URL}{producto_id}/", json=datos_completos)
        imprimir_respuesta(f"PUT - Actualización total (ID={producto_id})", response)
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor.")


# ─────────────────────────────────────────────
# 4. PATCH - Actualización parcial del producto
# ─────────────────────────────────────────────
def actualizar_producto_patch(producto_id):
    """
    PATCH actualiza SOLO los campos que envías.
    Los demás campos no se tocan.
    """
    solo_precio = {
        "precio": "1199.99"
    }
    try:
        response = requests.patch(f"{BASE_URL}{producto_id}/", json=solo_precio)
        imprimir_respuesta(f"PATCH - Actualización parcial (ID={producto_id})", response)
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor.")


# ─────────────────────────────────────────────
# 5. DELETE - Eliminar un producto
# ─────────────────────────────────────────────
def eliminar_producto(producto_id):
    try:
        response = requests.delete(f"{BASE_URL}{producto_id}/")
        imprimir_respuesta(f"DELETE - Eliminar producto (ID={producto_id})", response)
        if response.status_code == 204:
            print("  ✅ Producto eliminado exitosamente (204 No Content)")
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor.")


# ─────────────────────────────────────────────
# MAIN - Ejecutar el flujo completo
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🚀 Iniciando script CRUD con Python Requests\n")

    print("📋 PASO 1: Listando productos existentes...")
    listar_productos()

    print("➕ PASO 2: Creando un nuevo producto...")
    nuevo_id = crear_producto()

    if nuevo_id:
        print(f"📝 PASO 3: Actualizando producto con PUT (ID={nuevo_id})...")
        actualizar_producto_put(nuevo_id)

        print(f"✏️  PASO 4: Actualizando precio con PATCH (ID={nuevo_id})...")
        actualizar_producto_patch(nuevo_id)

        print(f"🗑️  PASO 5: Eliminando producto (ID={nuevo_id})...") #comentar este paso si se quiere conservar el producto jjjjsadkjasdjaks
        eliminar_producto(nuevo_id)

        print("\n📋 PASO 6: Listado final (verificando eliminación)...")
        listar_productos()
    else:
        print("⚠️  No se pudo crear el producto. Verifica que el servidor esté activo.")

    print("\n✅ Script finalizado.\n")
