from flask import Blueprint, render_template, jsonify, request, redirect, url_for
from src.models.model_productos import Producto
from src.models.model_categoria import Categoria
from src.models.model_imagenes import ImagenProducto
from src.models.model_producto_mongo import ProductoMongo

productos_c = Blueprint(
    'productos_c', __name__, template_folder='../templates'
)

# ==================== RUTAS DE CATEGORÍAS ====================

@productos_c.route("/")
def index():
    """Página principal"""
    return redirect(url_for('productos_c.categorias_lista'))

@productos_c.route("/categorias")
def categorias_lista():
    """Lista todas las categorías"""
    categorias = Categoria.obtener()
    return render_template("categorias_lista.html", categorias=categorias)

@productos_c.route("/categorias/crear", methods=["GET", "POST"])
def categorias_crear():
    """Crea una nueva categoría"""
    if request.method == "POST":
        nombre = request.form.get("nombre")
        if nombre:
            Categoria.crear(nombre)
            return redirect(url_for('productos_c.categorias_lista'))
    return render_template("categoria_form.html", categoria=None)

@productos_c.route("/categorias/editar/<int:id>", methods=["GET", "POST"])
def categorias_editar(id):
    """Edita una categoría"""
    if request.method == "POST":
        nombre = request.form.get("nombre")
        if nombre:
            Categoria.actualizar(id, nombre)
            return redirect(url_for('productos_c.categorias_lista'))
    
    categoria = Categoria.obtener_por_id(id)
    return render_template("categoria_form.html", categoria=categoria)

@productos_c.route("/categorias/eliminar/<int:id>")
def categorias_eliminar(id):
    """Elimina una categoría"""
    Categoria.eliminar(id)
    return redirect(url_for('productos_c.categorias_lista'))

# ==================== RUTAS DE PRODUCTOS MYSQL ====================

@productos_c.route("/productos")
def productos_lista():
    """Lista todos los productos de MySQL con categorías"""
    productos = Producto.leer_productos()
    return render_template("productos_lista.html", datos=productos)

@productos_c.route("/productos/crear", methods=["GET", "POST"])
def productos_crear():
    """Crea un nuevo producto"""
    if request.method == "POST":
        nombre = request.form.get("nombre")
        precio = request.form.get("precio")
        categoria_id = request.form.get("categoria_id")
        
        if nombre and precio and categoria_id:
            Producto.crear(nombre, float(precio), int(categoria_id))
            return redirect(url_for('productos_c.productos_lista'))
    
    categorias = Categoria.obtener()
    return render_template("producto_form.html", producto=None, categorias=categorias)

@productos_c.route("/productos/editar/<int:id>", methods=["GET", "POST"])
def productos_editar(id):
    """Edita un producto"""
    if request.method == "POST":
        nombre = request.form.get("nombre")
        precio = request.form.get("precio")
        categoria_id = request.form.get("categoria_id")
        
        if nombre and precio and categoria_id:
            Producto.actualizar(id, nombre, float(precio), int(categoria_id))
            return redirect(url_for('productos_c.productos_lista'))
    
    producto = Producto.obtener_por_id(id)
    categorias = Categoria.obtener()
    return render_template("producto_form.html", producto=producto, categorias=categorias)

@productos_c.route("/productos/eliminar/<int:id>")
def productos_eliminar(id):
    """Elimina un producto"""
    # Primero eliminar de MongoDB si existe
    ProductoMongo.eliminar_por_id_mysql(id)
    # Luego eliminar de MySQL
    Producto.eliminar(id)
    return redirect(url_for('productos_c.productos_lista'))

# ==================== RUTAS DE PRODUCTOS MONGODB ====================

@productos_c.route("/productos-mongo")
def productos_mongo_lista():
    """Lista todos los productos de MongoDB"""
    productos = ProductoMongo.listar()
    return render_template("productos_mongo_lista.html", productos=productos)

@productos_c.route("/productos-mongo/crear", methods=["GET", "POST"])
def productos_mongo_crear():
    """Crea un nuevo producto en MongoDB sincronizado con MySQL"""
    if request.method == "POST":
        id_mysql = request.form.get("id_mysql")
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")
        url_imagen = request.form.get("url_imagen")
        
        # Validar que el producto existe en MySQL
        producto_mysql = Producto.obtener_por_id(int(id_mysql))
        if producto_mysql:
            data = {
                "id_mysql": int(id_mysql),
                "nombre": nombre,
                "descripcion": descripcion,
                "url_imagen": url_imagen
            }
            ProductoMongo.crear(data)
            return redirect(url_for('productos_c.productos_mongo_lista'))
    
    # Obtener productos de MySQL para el dropdown
    productos = Producto.leer_productos()
    return render_template("producto_mongo_form.html", producto=None, productos=productos)

@productos_c.route("/productos-mongo/editar/<id_mongo>", methods=["GET", "POST"])
def productos_mongo_editar(id_mongo):
    """Edita un producto en MongoDB"""
    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")
        url_imagen = request.form.get("url_imagen")
        
        data = {
            "nombre": nombre,
            "descripcion": descripcion,
            "url_imagen": url_imagen
        }
        ProductoMongo.actualizar(id_mongo, data)
        return redirect(url_for('productos_c.productos_mongo_lista'))
    
    producto = ProductoMongo.obtener_por_id(id_mongo)
    productos = Producto.leer_productos()
    return render_template("producto_mongo_form.html", producto=producto, productos=productos)

@productos_c.route("/productos-mongo/eliminar/<id_mongo>")
def productos_mongo_eliminar(id_mongo):
    """Elimina un producto de MongoDB"""
    ProductoMongo.eliminar(id_mongo)
    return redirect(url_for('productos_c.productos_mongo_lista'))

# ==================== RUTA DE VISTA CONSISTENTE ====================

@productos_c.route("/imagenes_productos")
def obtener_imagenes():
    """Vista de productos y categorías relacionados"""
    data2 = ImagenProducto.leer_imagenes()
    return render_template("imagenes_productos.html", data2=data2)

# ==================== RUTAS API (JSON) ====================

@productos_c.route("/api/categorias")
def api_categorias():
    """API de categorías en JSON"""
    categorias = Categoria.obtener()
    return jsonify(categorias)

@productos_c.route("/api/productos")
def api_productos():
    """API de productos en JSON"""
    productos = Producto.leer_productos()
    return jsonify(productos)

@productos_c.route("/api/productos-mongo")
def api_productos_mongo():
    """API de productos MongoDB en JSON"""
    productos = ProductoMongo.listar()
    return jsonify(productos)