from src.config.mysql_connection import get_mysql_connection

class Producto:

    @staticmethod
    def leer_productos():
        """Obtiene todos los productos con su categoría relacionada"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = """
            SELECT p.id, p.nombre, p.precio, p.categoria_id, c.nombre AS categoria
            FROM producto p
            INNER JOIN categoria c
            ON p.categoria_id = c.id
            """
            cursor.execute(sql)
            productos = cursor.fetchall()
        connection.close()
        return productos

    @staticmethod
    def obtener_por_id(id):
        """Obtiene un producto por ID"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = """
            SELECT p.id, p.nombre, p.precio, p.categoria_id, c.nombre AS categoria
            FROM producto p
            INNER JOIN categoria c
            ON p.categoria_id = c.id
            WHERE p.id=%s
            """
            cursor.execute(sql, (id,))
            producto = cursor.fetchone()
        connection.close()
        return producto

    @staticmethod
    def crear(nombre, precio, categoria_id):
        """Crea un nuevo producto"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = "INSERT INTO producto(nombre, precio, categoria_id) VALUES(%s, %s, %s)"
            cursor.execute(sql, (nombre, precio, categoria_id))
        connection.commit()
        connection.close()

    @staticmethod
    def actualizar(id, nombre, precio, categoria_id):
        """Actualiza un producto"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = """
            UPDATE producto 
            SET nombre=%s, precio=%s, categoria_id=%s 
            WHERE id=%s
            """
            cursor.execute(sql, (nombre, precio, categoria_id, id))
        connection.commit()
        connection.close()

    @staticmethod
    def eliminar(id):
        """Elimina un producto"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = "DELETE FROM producto WHERE id=%s"
            cursor.execute(sql, (id,))
        connection.commit()
        connection.close()