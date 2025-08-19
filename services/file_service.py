"""
Servicio para manejar operaciones de archivos
"""

import json
import os
from typing import Dict, Any, Optional
from utils.constants import ARCHIVO_PELICULAS

class FileService:
    """Servicio para manejar operaciones de archivos"""
    
    def __init__(self, archivo_peliculas: str = ARCHIVO_PELICULAS):
        self.archivo_peliculas = archivo_peliculas
    
    def verificar_archivo_existe(self, archivo: str) -> bool:
        """Verifica si un archivo existe"""
        return os.path.exists(archivo)
    
    def leer_json(self, archivo: str) -> Optional[Dict[str, Any]]:
        """Lee un archivo JSON y retorna su contenido"""
        try:
            if not self.verificar_archivo_existe(archivo):
                return None
            
            with open(archivo, 'r', encoding='utf-8') as archivo_abierto:
                return json.load(archivo_abierto)
                
        except json.JSONDecodeError as e:
            print(f"❌ Error: El archivo JSON '{archivo}' tiene formato incorrecto")
            print(f"Detalle: {e}")
            return None
        except Exception as e:
            print(f"❌ Error inesperado al leer '{archivo}': {e}")
            return None
    
    def escribir_json(self, datos: Dict[str, Any], archivo: str) -> bool:
        """Escribe datos en un archivo JSON"""
        try:
            with open(archivo, 'w', encoding='utf-8') as archivo_abierto:
                json.dump(datos, archivo_abierto, indent=2, ensure_ascii=False)
            return True
            
        except Exception as e:
            print(f"❌ Error al escribir en '{archivo}': {e}")
            return False
    
    def crear_backup(self, archivo_original: str, sufijo: str = "_backup") -> bool:
        """Crea un backup de un archivo"""
        try:
            if not self.verificar_archivo_existe(archivo_original):
                return False
            
            nombre_base, extension = os.path.splitext(archivo_original)
            archivo_backup = f"{nombre_base}{sufijo}{extension}"
            
            # Leer archivo original
            datos = self.leer_json(archivo_original)
            if datos is None:
                return False
            
            # Escribir backup
            return self.escribir_json(datos, archivo_backup)
            
        except Exception as e:
            print(f"❌ Error al crear backup: {e}")
            return False
    
    def restaurar_backup(self, archivo_backup: str, archivo_destino: str) -> bool:
        """Restaura un archivo desde un backup"""
        try:
            if not self.verificar_archivo_existe(archivo_backup):
                return False
            
            # Leer backup
            datos = self.leer_json(archivo_backup)
            if datos is None:
                return False
            
            # Escribir en destino
            return self.escribir_json(datos, archivo_destino)
            
        except Exception as e:
            print(f"❌ Error al restaurar backup: {e}")
            return False
    
    def obtener_tamaño_archivo(self, archivo: str) -> Optional[int]:
        """Obtiene el tamaño de un archivo en bytes"""
        try:
            if not self.verificar_archivo_existe(archivo):
                return None
            
            return os.path.getsize(archivo)
            
        except Exception as e:
            print(f"❌ Error al obtener tamaño de '{archivo}': {e}")
            return None
    
    def obtener_fecha_modificacion(self, archivo: str) -> Optional[str]:
        """Obtiene la fecha de última modificación de un archivo"""
        try:
            if not self.verificar_archivo_existe(archivo):
                return None
            
            timestamp = os.path.getmtime(archivo)
            from datetime import datetime
            return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
            
        except Exception as e:
            print(f"❌ Error al obtener fecha de '{archivo}': {e}")
            return None
    
    def validar_estructura_json(self, datos: Dict[str, Any]) -> bool:
        """Valida que la estructura del JSON sea correcta"""
        try:
            # Verificar que sea un diccionario
            if not isinstance(datos, dict):
                return False
            
            # Verificar que tenga géneros
            if not datos:
                return False
            
            # Verificar que cada género tenga una lista de películas
            for genero, peliculas in datos.items():
                if not isinstance(peliculas, list):
                    return False
                
                # Verificar que cada película tenga los campos requeridos
                for pelicula in peliculas:
                    if not isinstance(pelicula, dict):
                        return False
                    
                    campos_requeridos = ['id', 'titulo', 'año', 'duración', 'sinopsis', 'rating', 'director', 'actores']
                    for campo in campos_requeridos:
                        if campo not in pelicula:
                            return False
            
            return True
            
        except Exception:
            return False
    
    def exportar_datos_csv(self, datos: Dict[str, Any], archivo_csv: str) -> bool:
        """Exporta los datos a formato CSV"""
        try:
            import csv
            
            with open(archivo_csv, 'w', newline='', encoding='utf-8') as archivo_csv_abierto:
                writer = csv.writer(archivo_csv_abierto)
                
                # Escribir encabezado
                writer.writerow(['Género', 'ID', 'Título', 'Año', 'Duración', 'Rating', 'Director', 'Actores', 'Sinopsis'])
                
                # Escribir datos
                for genero, peliculas in datos.items():
                    for pelicula in peliculas:
                        writer.writerow([
                            genero,
                            pelicula['id'],
                            pelicula['titulo'],
                            pelicula['año'],
                            pelicula['duración'],
                            pelicula['rating'],
                            pelicula['director'],
                            pelicula['actores'],
                            pelicula['sinopsis']
                        ])
            
            return True
            
        except Exception as e:
            print(f"❌ Error al exportar a CSV: {e}")
            return False
    
    def importar_datos_csv(self, archivo_csv: str) -> Optional[Dict[str, Any]]:
        """Importa datos desde un archivo CSV"""
        try:
            import csv
            
            if not self.verificar_archivo_existe(archivo_csv):
                return None
            
            datos = {}
            
            with open(archivo_csv, 'r', encoding='utf-8') as archivo_csv_abierto:
                reader = csv.DictReader(archivo_csv_abierto)
                
                for fila in reader:
                    genero = fila['Género']
                    if genero not in datos:
                        datos[genero] = []
                    
                    pelicula = {
                        'id': int(fila['ID']),
                        'titulo': fila['Título'],
                        'año': int(fila['Año']),
                        'duración': fila['Duración'],
                        'rating': float(fila['Rating']),
                        'director': fila['Director'],
                        'actores': fila['Actores'],
                        'sinopsis': fila['Sinopsis']
                    }
                    
                    datos[genero].append(pelicula)
            
            return datos
            
        except Exception as e:
            print(f"❌ Error al importar desde CSV: {e}")
            return None
