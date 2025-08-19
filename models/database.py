"""
Gestión de la base de datos de películas
"""

import json
import os
from typing import Dict, List, Optional
from .pelicula import Pelicula
from utils.constants import ARCHIVO_PELICULAS

class Database:
    """Clase para gestionar la base de datos de películas"""
    
    def __init__(self, archivo: str = ARCHIVO_PELICULAS):
        self.archivo = archivo
        self.peliculas: Dict[str, List[Pelicula]] = {}
        self._cargar_datos()
    
    def _cargar_datos(self) -> None:
        """Carga las películas desde el archivo JSON"""
        try:
            if not os.path.exists(self.archivo):
                raise FileNotFoundError(f"No se encontró el archivo '{self.archivo}'")
            
            with open(self.archivo, 'r', encoding='utf-8') as archivo:
                datos_raw = json.load(archivo)
            
            # Convertir datos JSON a objetos Pelicula
            for genero, lista_peliculas_raw in datos_raw.items():
                self.peliculas[genero] = []
                for pelicula_raw in lista_peliculas_raw:
                    try:
                        pelicula = Pelicula(**pelicula_raw)
                        self.peliculas[genero].append(pelicula)
                    except Exception as e:
                        print(f"⚠️ Error cargando película {pelicula_raw.get('titulo', 'Desconocida')}: {e}")
            
            print(f"✅ Base de datos cargada: {self.total_peliculas} películas")
            
        except FileNotFoundError as e:
            print(f"❌ Error: {e}")
            print("💡 Asegúrate de que el archivo esté en la misma carpeta que main.py")
            raise
        except json.JSONDecodeError as e:
            print(f"❌ Error: El archivo JSON tiene formato incorrecto")
            print(f"Detalle: {e}")
            raise
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
            raise
    
    @property
    def total_peliculas(self) -> int:
        """Obtiene el total de películas en la base de datos"""
        return sum(len(peliculas) for peliculas in self.peliculas.values())
    
    @property
    def generos_disponibles(self) -> List[str]:
        """Obtiene la lista de géneros disponibles"""
        return list(self.peliculas.keys())
    
    def obtener_peliculas_genero(self, genero: str) -> List[Pelicula]:
        """Obtiene todas las películas de un género específico"""
        return self.peliculas.get(genero, [])
    
    def obtener_pelicula_por_id(self, id_pelicula: int) -> Optional[Pelicula]:
        """Obtiene una película por su ID"""
        for peliculas in self.peliculas.values():
            for pelicula in peliculas:
                if pelicula.id == id_pelicula:
                    return pelicula
        return None
    
    def obtener_todas_peliculas(self) -> List[Pelicula]:
        """Obtiene todas las películas de todos los géneros"""
        todas = []
        for peliculas in self.peliculas.values():
            todas.extend(peliculas)
        return todas
    
    def buscar_por_titulo(self, termino: str) -> List[tuple[Pelicula, str]]:
        """Busca películas por título"""
        resultados = []
        termino_lower = termino.lower()
        
        for genero, peliculas in self.peliculas.items():
            for pelicula in peliculas:
                if termino_lower in pelicula.titulo.lower():
                    resultados.append((pelicula, genero))
        
        return resultados
    
    def buscar_por_director(self, director: str) -> List[tuple[Pelicula, str]]:
        """Busca películas por director"""
        resultados = []
        director_lower = director.lower()
        
        for genero, peliculas in self.peliculas.items():
            for pelicula in peliculas:
                if director_lower in pelicula.director.lower():
                    resultados.append((pelicula, genero))
        
        return resultados
    
    def buscar_por_actor(self, actor: str) -> List[tuple[Pelicula, str]]:
        """Busca películas por actor"""
        resultados = []
        actor_lower = actor.lower()
        
        for genero, peliculas in self.peliculas.items():
            for pelicula in peliculas:
                if actor_lower in pelicula.actores.lower():
                    resultados.append((pelicula, genero))
        
        return resultados
    
    def buscar_por_año(self, año: int) -> List[tuple[Pelicula, str]]:
        """Busca películas por año"""
        resultados = []
        
        for genero, peliculas in self.peliculas.items():
            for pelicula in peliculas:
                if pelicula.año == año:
                    resultados.append((pelicula, genero))
        
        return resultados
    
    def buscar_por_rating_minimo(self, rating_min: float) -> List[tuple[Pelicula, str]]:
        """Busca películas con rating mínimo"""
        resultados = []
        
        for genero, peliculas in self.peliculas.items():
            for pelicula in peliculas:
                if pelicula.rating >= rating_min:
                    resultados.append((pelicula, genero))
        
        return resultados
    
    def obtener_top_peliculas(self, cantidad: int = 10) -> List[tuple[Pelicula, str]]:
        """Obtiene las mejores películas ordenadas por rating"""
        todas = self.obtener_todas_peliculas()
        todas_con_genero = []
        
        # Agregar información del género a cada película
        for genero, peliculas in self.peliculas.items():
            for pelicula in peliculas:
                todas_con_genero.append((pelicula, genero))
        
        # Ordenar por rating de mayor a menor
        todas_con_genero.sort(key=lambda x: x[0].rating, reverse=True)
        
        return todas_con_genero[:cantidad]
    
    def obtener_estadisticas_genero(self, genero: str) -> Dict:
        """Obtiene estadísticas de un género específico"""
        peliculas = self.obtener_peliculas_genero(genero)
        
        if not peliculas:
            return {}
        
        ratings = [p.rating for p in peliculas]
        años = [p.año for p in peliculas]
        
        return {
            'total': len(peliculas),
            'rating_promedio': sum(ratings) / len(ratings),
            'rating_maximo': max(ratings),
            'rating_minimo': min(ratings),
            'año_antiguo': min(años),
            'año_reciente': max(años)
        }
    
    def obtener_estadisticas_generales(self) -> Dict:
        """Obtiene estadísticas generales de la base de datos"""
        todas = self.obtener_todas_peliculas()
        
        if not todas:
            return {}
        
        ratings = [p.rating for p in todas]
        años = [p.año for p in todas]
        
        # Contar por categorías de rating
        excelentes = len([r for r in ratings if r >= 8.0])
        muy_buenas = len([r for r in ratings if 7.0 <= r < 8.0])
        buenas = len([r for r in ratings if 6.0 <= r < 7.0])
        regulares = len([r for r in ratings if r < 6.0])
        
        return {
            'total_peliculas': len(todas),
            'rating_promedio': sum(ratings) / len(ratings),
            'rating_maximo': max(ratings),
            'rating_minimo': min(ratings),
            'año_antiguo': min(años),
            'año_reciente': max(años),
            'excelentes': excelentes,
            'muy_buenas': muy_buenas,
            'buenas': buenas,
            'regulares': regulares
        }
