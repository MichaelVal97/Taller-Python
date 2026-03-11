from src.config.mysql_connection import get_mysql_connection

class Categoria:

    @staticmethod
    def obtener():
        """Obtiene todas las categorías"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM categoria")
            data = cursor.fetchall()
        connection.close()
        return data

    @staticmethod
    def obtener_por_id(id):
        """Obtiene una categoría por ID"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = "SELECT * FROM categoria WHERE id=%s"
            cursor.execute(sql, (id,))
            data = cursor.fetchone()
        connection.close()
        return data

    @staticmethod
    def crear(nombre):
        """Crea una nueva categoría"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = "INSERT INTO categoria(nombre) VALUES(%s)"
            cursor.execute(sql, (nombre,))
        connection.commit()
        connection.close()

    @staticmethod
    def actualizar(id, nombre):
        """Actualiza una categoría"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = "UPDATE categoria SET nombre=%s WHERE id=%s"
            cursor.execute(sql, (nombre, id))
        connection.commit()
        connection.close()

    @staticmethod
    def eliminar(id):
        """Elimina una categoría"""
        connection = get_mysql_connection()
        with connection.cursor() as cursor:
            sql = "DELETE FROM categoria WHERE id=%s"
            cursor.execute(sql, (id,))
        connection.commit()
        connection.close()