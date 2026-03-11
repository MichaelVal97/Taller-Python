from src.config.mongo_connection import get_mongo_connection
from bson.objectid import ObjectId

class ProductoMongo:

    @staticmethod
    def crear(data):
        """Crea un producto en MongoDB con validación de MySQL"""
        db = get_mongo_connection()
        coleccion = db.producto

        # Validar que el producto existe en MySQL mediante id_mysql
        existe = coleccion.find_one({"id_mysql": data.get("id_mysql")})

        if not existe:
            coleccion.insert_one(data)
            return True
        return False

    @staticmethod
    def listar():
        """Lista todos los productos de MongoDB"""
        db = get_mongo_connection()
        coleccion = db.producto
        productos = list(coleccion.find())
        
        # Convertir ObjectId a string para JSON serialization
        for producto in productos:
            if "_id" in producto:
                producto["_id"] = str(producto["_id"])
        
        return productos

    @staticmethod
    def obtener_por_id(id_mongo):
        """Obtiene un producto por su ID de MongoDB"""
        db = get_mongo_connection()
        coleccion = db.producto
        
        try:
            producto = coleccion.find_one({"_id": ObjectId(id_mongo)})
            if producto:
                producto["_id"] = str(producto["_id"])
            return producto
        except:
            return None

    @staticmethod
    def obtener_por_id_mysql(id_mysql):
        """Obtiene un producto por su ID de MySQL"""
        db = get_mongo_connection()
        coleccion = db.producto
        producto = coleccion.find_one({"id_mysql": id_mysql})
        
        if producto:
            producto["_id"] = str(producto["_id"])
        
        return producto

    @staticmethod
    def actualizar(id_mongo, data):
        """Actualiza un producto en MongoDB"""
        db = get_mongo_connection()
        coleccion = db.producto
        
        try:
            result = coleccion.update_one(
                {"_id": ObjectId(id_mongo)},
                {"$set": data}
            )
            return result.modified_count > 0
        except:
            return False

    @staticmethod
    def eliminar(id_mongo):
        """Elimina un producto de MongoDB"""
        db = get_mongo_connection()
        coleccion = db.producto
        
        try:
            result = coleccion.delete_one({"_id": ObjectId(id_mongo)})
            return result.deleted_count > 0
        except:
            return False

    @staticmethod
    def eliminar_por_id_mysql(id_mysql):
        """Elimina un producto de MongoDB usando su ID de MySQL"""
        db = get_mongo_connection()
        coleccion = db.producto
        result = coleccion.delete_one({"id_mysql": id_mysql})
        return result.deleted_count > 0