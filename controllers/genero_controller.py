"""
Controlador para la gestión de géneros de películas
"""

from models.database import Database
from views.pelicula_views import PeliculaViews
from utils.helpers import obtener_entrada_usuario

class GeneroController:
    """Controlador para manejar la lógica de géneros"""
    
    def __init__(self, database: Database):
        self.database = database
        self.pelicula_views = PeliculaViews()
    
    def navegar_genero(self, genero: str, nombre_genero: str):
        """Navega por un género específico"""
        while True:
            # Obtener películas del género
            peliculas = self.database.obtener_peliculas_genero(genero)
            
            # Mostrar películas del género
            self.pelicula_views.mostrar_peliculas_genero(peliculas, genero, nombre_genero)
            
            # Obtener selección del usuario
            seleccion = self.pelicula_views.obtener_seleccion_pelicula(len(peliculas))
            
            if seleccion is None:
                break  # Volver al menú principal
            
            # Procesar película seleccionada
            pelicula_seleccionada = peliculas[seleccion]
            accion = self._procesar_pelicula_genero(pelicula_seleccionada)
            
            if accion == "menu_principal":
                break  # Volver al menú principal
    
    def _procesar_pelicula_genero(self, pelicula):
        """Procesa una película seleccionada de un género"""
        while True:
            # Mostrar detalles de la película
            self.pelicula_views.mostrar_detalle_pelicula(pelicula)
            self.pelicula_views.mostrar_opciones_pelicula()
            
            # Obtener opción del usuario
            opcion = self.pelicula_views.obtener_opcion_pelicula()
            
            if opcion == "1":
                # Simular reproducción
                self.pelicula_views.mostrar_simulacion_reproduccion(pelicula)
                return "volver_detalle"
            elif opcion == "2":
                # Agregar a favoritas (se maneja en FavoritosController)
                return "agregar_favoritas"
            elif opcion == "3":
                # Ver estadísticas
                self.pelicula_views.mostrar_estadisticas_pelicula(pelicula)
                return "volver_detalle"
            elif opcion == "4":
                # Volver a la lista
                return "volver_lista"
            elif opcion == "5":
                # Volver al menú principal
                return "menu_principal"
    
    def mostrar_estadisticas_genero(self, genero: str):
        """Muestra estadísticas de un género específico"""
        estadisticas = self.database.obtener_estadisticas_genero(genero)
        if estadisticas:
            nombre_genero = genero.replace('_', ' ').title()
            print(f"\n📊 ESTADÍSTICAS DE {nombre_genero.upper()}")
            print("━" * 40)
            print(f"📊 Total de películas: {estadisticas['total']}")
            print(f"⭐ Rating promedio: {estadisticas['rating_promedio']:.2f}/10")
            print(f"🏆 Rating más alto: {estadisticas['rating_maximo']}/10")
            print(f"📉 Rating más bajo: {estadisticas['rating_minimo']}/10")
            print(f"📅 Año más antiguo: {estadisticas['año_antiguo']}")
            print(f"📅 Año más reciente: {estadisticas['año_reciente']}")
        else:
            print(f"\n❌ No hay estadísticas disponibles para {genero}")
    
    def obtener_generos_disponibles(self):
        """Obtiene la lista de géneros disponibles"""
        return self.database.generos_disponibles
    
    def obtener_total_peliculas_genero(self, genero: str):
        """Obtiene el total de películas de un género"""
        peliculas = self.database.obtener_peliculas_genero(genero)
        return len(peliculas)
    
    def obtener_mejor_pelicula_genero(self, genero: str):
        """Obtiene la mejor película de un género por rating"""
        peliculas = self.database.obtener_peliculas_genero(genero)
        if peliculas:
            return max(peliculas, key=lambda x: x.rating)
        return None
    
    def obtener_peliculas_por_rating_genero(self, genero: str, rating_min: float):
        """Obtiene películas de un género con rating mínimo"""
        peliculas = self.database.obtener_peliculas_genero(genero)
        return [p for p in peliculas if p.rating >= rating_min]
    
    def obtener_peliculas_por_año_genero(self, genero: str, año: int):
        """Obtiene películas de un género por año"""
        peliculas = self.database.obtener_peliculas_genero(genero)
        return [p for p in peliculas if p.año == año]
    
    def obtener_peliculas_por_director_genero(self, genero: str, director: str):
        """Obtiene películas de un género por director"""
        peliculas = self.database.obtener_peliculas_genero(genero)
        director_lower = director.lower()
        return [p for p in peliculas if director_lower in p.director.lower()]
    
    def obtener_peliculas_por_actor_genero(self, genero: str, actor: str):
        """Obtiene películas de un género por actor"""
        peliculas = self.database.obtener_peliculas_genero(genero)
        actor_lower = actor.lower()
        return [p for p in peliculas if actor_lower in p.actores.lower()]
