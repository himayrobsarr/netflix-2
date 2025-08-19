"""
Controlador para la gestión de películas
"""

from typing import List, Tuple
from models.database import Database
from views.pelicula_views import PeliculaViews
from views.estadisticas_views import EstadisticasViews
from utils.helpers import pausar

class PeliculaController:
    """Controlador para manejar la lógica de películas"""
    
    def __init__(self, database: Database):
        self.database = database
        self.pelicula_views = PeliculaViews()
        self.estadisticas_views = EstadisticasViews()
    
    def mostrar_top_10(self):
        """Muestra las 10 películas mejor calificadas"""
        top_peliculas = self.database.obtener_top_peliculas(10)
        self.estadisticas_views.mostrar_top_10(top_peliculas)
        
        # Permitir seleccionar una película del top 10
        seleccion = self.estadisticas_views.obtener_seleccion_top_10()
        if seleccion is not None:
            pelicula_seleccionada = top_peliculas[seleccion][0]
            self._procesar_pelicula_seleccionada(pelicula_seleccionada)
    
    def mostrar_estadisticas_completas(self):
        """Muestra estadísticas completas del sistema"""
        # Obtener estadísticas generales
        estadisticas = self.database.obtener_estadisticas_generales()
        
        # Obtener estadísticas por género
        generos_info = {}
        for genero in self.database.generos_disponibles:
            generos_info[genero] = self.database.obtener_estadisticas_genero(genero)
        
        # Agregar estadísticas de décadas
        todas_peliculas = self.database.obtener_todas_peliculas()
        decadas = {}
        for pelicula in todas_peliculas:
            decada = pelicula.decada
            decadas[decada] = decadas.get(decada, 0) + 1
        estadisticas['decadas'] = decadas
        
        # Mostrar estadísticas
        self.estadisticas_views.mostrar_estadisticas_completas(estadisticas, generos_info)
    
    def mostrar_estadisticas_pelicula(self, pelicula):
        """Muestra estadísticas de una película específica"""
        self.pelicula_views.mostrar_estadisticas_pelicula(pelicula)
    
    def simular_reproduccion(self, pelicula):
        """Simula la reproducción de una película"""
        self.pelicula_views.mostrar_simulacion_reproduccion(pelicula)
        return "volver_detalle"
    
    def _procesar_pelicula_seleccionada(self, pelicula):
        """Procesa una película seleccionada del top 10"""
        while True:
            self.pelicula_views.mostrar_detalle_pelicula(pelicula)
            self.pelicula_views.mostrar_opciones_pelicula()
            
            opcion = self.pelicula_views.obtener_opcion_pelicula()
            
            if opcion == "1":
                # Simular reproducción
                self.simular_reproduccion(pelicula)
            elif opcion == "2":
                # Agregar a favoritas (se maneja en FavoritosController)
                return "agregar_favoritas"
            elif opcion == "3":
                # Ver estadísticas
                self.mostrar_estadisticas_pelicula(pelicula)
            elif opcion == "4":
                # Volver a la lista
                return "volver_lista"
            elif opcion == "5":
                # Volver al menú principal
                return "menu_principal"
    
    def buscar_pelicula(self, termino: str) -> List[Tuple]:
        """Busca películas por título"""
        return self.database.buscar_por_titulo(termino)
    
    def buscar_por_director(self, director: str) -> List[Tuple]:
        """Busca películas por director"""
        return self.database.buscar_por_director(director)
    
    def buscar_por_actor(self, actor: str) -> List[Tuple]:
        """Busca películas por actor"""
        return self.database.buscar_por_actor(actor)
    
    def buscar_por_año(self, año: int) -> List[Tuple]:
        """Busca películas por año"""
        return self.database.buscar_por_año(año)
    
    def buscar_por_rating(self, rating_min: float) -> List[Tuple]:
        """Busca películas por rating mínimo"""
        return self.database.buscar_por_rating_minimo(rating_min)
    
    def mostrar_resultados_busqueda(self, resultados, termino):
        """Muestra los resultados de una búsqueda"""
        self.pelicula_views.mostrar_resultados_busqueda(resultados, termino)
        
        # Permitir seleccionar una película de los resultados
        seleccion = self.pelicula_views.obtener_seleccion_busqueda(len(resultados))
        if seleccion is not None:
            pelicula_seleccionada = resultados[seleccion][0]
            return self._procesar_pelicula_seleccionada(pelicula_seleccionada)
        
        return "menu_principal"
    
    def obtener_pelicula_por_id(self, id_pelicula: int):
        """Obtiene una película por su ID"""
        return self.database.obtener_pelicula_por_id(id_pelicula)
    
    def obtener_peliculas_genero(self, genero: str):
        """Obtiene todas las películas de un género específico"""
        return self.database.obtener_peliculas_genero(genero)
