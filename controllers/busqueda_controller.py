"""
Controlador para la gestión de búsquedas de películas
"""

from typing import List, Tuple
from models.database import Database
from views.menu_views import MenuViews
from views.pelicula_views import PeliculaViews
from utils.helpers import obtener_entrada_usuario, pausar

class BusquedaController:
    """Controlador para manejar la lógica de búsquedas"""
    
    def __init__(self, database: Database):
        self.database = database
        self.menu_views = MenuViews()
        self.pelicula_views = PeliculaViews()
    
    def mostrar_busqueda_avanzada(self):
        """Muestra el menú de búsqueda avanzada"""
        while True:
            self.menu_views.mostrar_menu_busqueda_avanzada()
            opcion = self.menu_views.obtener_tipo_busqueda()
            
            if opcion == "1":
                self._buscar_por_titulo()
                break
            elif opcion == "2":
                self._buscar_por_director()
                break
            elif opcion == "3":
                self._buscar_por_actor()
                break
            elif opcion == "4":
                self._buscar_por_año()
                break
            elif opcion == "5":
                self._buscar_por_rating()
                break
            elif opcion == "6":
                break  # Volver al menú principal
    
    def _buscar_por_titulo(self):
        """Busca películas por título"""
        termino = obtener_entrada_usuario("\n🔍 Escribe el título o parte del título: ")
        
        if not termino:
            print("❌ Debes escribir algo para buscar")
            pausar()
            return
        
        resultados = self.database.buscar_por_titulo(termino)
        self._mostrar_y_procesar_resultados(resultados, f"título: {termino}")
    
    def _buscar_por_director(self):
        """Busca películas por director"""
        termino = obtener_entrada_usuario("\n🎭 Escribe el nombre del director: ")
        
        if not termino:
            return
        
        resultados = self.database.buscar_por_director(termino)
        self._mostrar_y_procesar_resultados(resultados, f"director: {termino}")
    
    def _buscar_por_actor(self):
        """Busca películas por actor"""
        termino = obtener_entrada_usuario("\n👥 Escribe el nombre del actor: ")
        
        if not termino:
            return
        
        resultados = self.database.buscar_por_actor(termino)
        self._mostrar_y_procesar_resultados(resultados, f"actor: {termino}")
    
    def _buscar_por_año(self):
        """Busca películas por año"""
        try:
            año = int(obtener_entrada_usuario("\n📅 Escribe el año: "))
            resultados = self.database.buscar_por_año(año)
            self._mostrar_y_procesar_resultados(resultados, f"año: {año}")
        except ValueError:
            print("❌ Por favor ingresa un año válido")
            pausar()
    
    def _buscar_por_rating(self):
        """Busca películas por rating mínimo"""
        try:
            rating_min = float(obtener_entrada_usuario("\n⭐ Escribe el rating mínimo (ej: 8.0): "))
            resultados = self.database.buscar_por_rating_minimo(rating_min)
            self._mostrar_y_procesar_resultados(resultados, f"rating ≥ {rating_min}")
        except ValueError:
            print("❌ Por favor ingresa un número válido")
            pausar()
    
    def _mostrar_y_procesar_resultados(self, resultados: List[Tuple], termino: str):
        """Muestra los resultados y permite procesar la selección"""
        if not resultados:
            print(f"\n❌ No se encontraron películas con '{termino}'")
            pausar()
            return
        
        # Mostrar resultados
        self.pelicula_views.mostrar_resultados_busqueda(resultados, termino)
        
        # Permitir seleccionar una película de los resultados
        seleccion = self.pelicula_views.obtener_seleccion_busqueda(len(resultados))
        if seleccion is not None:
            pelicula_seleccionada = resultados[seleccion][0]
            self._procesar_pelicula_busqueda(pelicula_seleccionada)
    
    def _procesar_pelicula_busqueda(self, pelicula):
        """Procesa una película seleccionada de los resultados de búsqueda"""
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
    
    def buscar_peliculas_por_multiple_criterios(self, criterios: dict):
        """Busca películas por múltiples criterios"""
        todas_peliculas = self.database.obtener_todas_peliculas()
        resultados = []
        
        for pelicula in todas_peliculas:
            cumple_criterios = True
            
            # Verificar cada criterio
            if 'titulo' in criterios and criterios['titulo'].lower() not in pelicula.titulo.lower():
                cumple_criterios = False
            
            if 'director' in criterios and criterios['director'].lower() not in pelicula.director.lower():
                cumple_criterios = False
            
            if 'actor' in criterios and criterios['actor'].lower() not in pelicula.actores.lower():
                cumple_criterios = False
            
            if 'año' in criterios and pelicula.año != criterios['año']:
                cumple_criterios = False
            
            if 'rating_min' in criterios and pelicula.rating < criterios['rating_min']:
                cumple_criterios = False
            
            if cumple_criterios:
                # Encontrar el género de la película
                genero = self._encontrar_genero_pelicula(pelicula)
                resultados.append((pelicula, genero))
        
        return resultados
    
    def _encontrar_genero_pelicula(self, pelicula):
        """Encuentra el género de una película específica"""
        for genero, peliculas in self.database.peliculas.items():
            if pelicula in peliculas:
                return genero
        return "desconocido"
    
    def obtener_sugerencias_busqueda(self, termino: str, max_sugerencias: int = 5):
        """Obtiene sugerencias de búsqueda basadas en el término"""
        todas_peliculas = self.database.obtener_todas_peliculas()
        sugerencias = []
        
        for pelicula in todas_peliculas:
            if termino.lower() in pelicula.titulo.lower():
                sugerencias.append(pelicula.titulo)
                if len(sugerencias) >= max_sugerencias:
                    break
        
        return sugerencias
    
    def mostrar_historial_busquedas(self, historial_busquedas: List[str]):
        """Muestra el historial de búsquedas recientes"""
        if not historial_busquedas:
            print("\n📚 No hay búsquedas recientes")
            return
        
        print("\n📚 BÚSQUEDAS RECIENTES:")
        print("━" * 40)
        for i, busqueda in enumerate(historial_busquedas[-5:], 1):  # Últimas 5
            print(f"{i}. {busqueda}")
        print("━" * 40)
