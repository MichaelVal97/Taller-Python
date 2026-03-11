#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Setup Script - Configura el proyecto automáticamente
Uso: python setup.py
"""

import os
import sys
import subprocess

def print_header(text):
    """Imprime un encabezado"""
    print("\n" + "="*50)
    print(text.center(50))
    print("="*50 + "\n")

def print_step(step, total, text):
    """Imprime un paso numerado"""
    print(f"[{step}/{total}] {text}")

def print_success(text):
    """Imprime un mensaje de éxito"""
    print(f"  ✅ {text}")

def print_warning(text):
    """Imprime una advertencia"""
    print(f"  ⚠️  {text}")

def print_error(text):
    """Imprime un error"""
    print(f"  ❌ {text}")

def run_command(command, show_output=False):
    """Ejecuta un comando y retorna si fue exitoso"""
    try:
        if show_output:
            result = subprocess.run(command, shell=True, check=True)
            return result.returncode == 0
        else:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, check=False)
            return result.returncode == 0
    except Exception as e:
        print_error(str(e))
        return False

def main():
    print_header("SETUP - Sistema de Gestión de Productos")
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("app.py"):
        print_error("Ejecuta este script desde la carpeta del proyecto")
        sys.exit(1)
    
    # Paso 1: Verificar Python
    print_step(1, 5, "Verificando Python...")
    python_version = sys.version.split()[0]
    print_success(f"Python {python_version}")
    
    # Paso 2: Instalar dependencias
    print_step(2, 5, "Instalando dependencias...")
    if run_command(f"{sys.executable} -m pip install -r requirements.txt -q"):
        print_success("Dependencias instaladas")
    else:
        print_error("Error al instalar dependencias")
        sys.exit(1)
    
    # Paso 3: Verificar importaciones
    print_step(3, 5, "Verificando módulos Python...")
    try:
        import app
        import src.config.mysql_connection
        import src.config.mongo_connection
        import src.models.model_categoria
        import src.models.model_productos
        import src.models.model_producto_mongo
        import src.controllers.controller
        print_success("Todos los módulos importan correctamente")
    except ImportError as e:
        print_error(f"Error en importación: {e}")
        sys.exit(1)
    
    # Paso 4: Verificar conexiones
    print_step(4, 5, "Verificando conexiones a bases de datos...")
    
    # MySQL
    try:
        from src.config.mysql_connection import get_mysql_connection
        conn = get_mysql_connection()
        conn.close()
        print_success("MySQL conectado")
    except Exception as e:
        print_warning(f"MySQL - {str(e)[:50]}")
    
    # MongoDB
    try:
        from src.config.mongo_connection import get_mongo_connection
        db = get_mongo_connection()
        print_success("MongoDB conectado")
    except Exception as e:
        print_warning(f"MongoDB - {str(e)[:50]}")
    
    # Paso 5: Verificar archivos
    print_step(5, 5, "Verificando archivos del proyecto...")
    
    files_to_check = [
        ("README.md", "Documentación"),
        ("GUIA_RAPIDA.md", "Guía rápida"),
        ("CAMBIOS.md", "Registro de cambios"),
        ("src/templates/base.html", "Template base"),
        ("src/config/mysql_connection.py", "Conexión MySQL"),
        ("src/config/mongo_connection.py", "Conexión MongoDB"),
    ]
    
    for file_path, description in files_to_check:
        if os.path.exists(file_path):
            print_success(description)
        else:
            print_warning(f"{description} - No encontrado")
    
    # Resumen final
    print_header("SETUP COMPLETADO")
    
    print("Próximos pasos:")
    print("\n1. BASES DE DATOS")
    print("   - Asegúrate que MySQL esté corriendo en localhost:3306")
    print("   - Asegúrate que MongoDB esté corriendo en localhost:27017")
    
    print("\n2. CREAR TABLAS EN MYSQL")
    print("   Ejecuta en tu cliente MySQL:")
    print("""
   CREATE DATABASE mercancia;
   USE mercancia;
   
   CREATE TABLE categoria (
       id INT AUTO_INCREMENT PRIMARY KEY,
       nombre VARCHAR(100) NOT NULL UNIQUE
   );
   
   CREATE TABLE producto (
       id INT AUTO_INCREMENT PRIMARY KEY,
       nombre VARCHAR(100) NOT NULL,
       precio DECIMAL(10, 2) NOT NULL,
       categoria_id INT NOT NULL,
       FOREIGN KEY (categoria_id) REFERENCES categoria(id)
   );
    """)
    
    print("\n3. CREAR COLECCIÓN EN MONGODB")
    print("   Ejecuta en MongoDB:")
    print("""
   use mercancia
   db.createCollection("producto")
    """)
    
    print("\n4. EJECUTAR LA APLICACIÓN")
    print("""
   python app.py
    """)
    
    print("\n5. ABRIR EN EL NAVEGADOR")
    print("   http://localhost:5000")
    
    print("\n" + "="*50)
    print("¡El proyecto está listo para usar!")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
