"""
Controlador para la gestión de películas favoritas
"""

from typing import List
from models.pelicula import Pelicula
from views.menu_views import MenuViews
from views.pelicula_views import PeliculaViews
from views.estadisticas_views import EstadisticasViews
from utils.helpers import pausar, formatear_titulo

class FavoritosController:
    """Controlador para manejar la lógica de favoritos"""
    
    def __init__(self):
        self.favoritas: List[Pelicula] = []
        self.historial: List[Pelicula] = []
        self.menu_views = MenuViews()
        self.pelicula_views = PeliculaViews()
        self.estadisticas_views = EstadisticasViews()
    
    def mostrar_favoritas(self):
        """Muestra la lista de películas favoritas"""
        total_favoritas = self.menu_views.mostrar_menu_favoritas(len(self.favoritas))
        
        if total_favoritas is None:
            return  # No hay favoritas
        
        # Mostrar lista de favoritas
        for i, pelicula in enumerate(self.favoritas, 1):
            titulo = formatear_titulo(pelicula.titulo)
            print(f"{i:<3} {titulo:<35} {pelicula.año:<6} ⭐{pelicula.rating}")
        
        # Mostrar opciones
        self.menu_views.mostrar_opciones_favoritas(total_favoritas)
        
        # Gestionar opciones
        self._gestionar_favoritas()
    
    def _gestionar_favoritas(self):
        """Gestiona las acciones en la lista de favoritas"""
        total_favoritas = len(self.favoritas)
        opcion = self.menu_views.obtener_opcion_favoritas(total_favoritas)
        
        if opcion == str(total_favoritas + 3):
            return  # Volver al menú principal
        elif opcion == str(total_favoritas + 2):
            self.estadisticas_views.mostrar_estadisticas_favoritas(self.favoritas)
            return
        elif opcion == str(total_favoritas + 1):
            self._eliminar_de_favoritas()
            return
        
        # Seleccionar una película favorita
        try:
            numero = int(opcion)
            if 1 <= numero <= total_favoritas:
                pelicula_seleccionada = self.favoritas[numero - 1]
                self._procesar_pelicula_favorita(pelicula_seleccionada)
        except ValueError:
            print("❌ Por favor ingresa un número válido")
    
    def _procesar_pelicula_favorita(self, pelicula: Pelicula):
        """Procesa una película seleccionada de favoritas"""
        while True:
            # Mostrar detalles de la película
            self.pelicula_views.mostrar_detalle_pelicula(pelicula)
            self.pelicula_views.mostrar_opciones_pelicula()
            
            # Obtener opción del usuario
            opcion = self.pelicula_views.obtener_opcion_pelicula()
            
            if opcion == "1":
                # Simular reproducción
                self.pelicula_views.mostrar_simulacion_reproduccion(pelicula)
                self._agregar_al_historial(pelicula)
                return "volver_detalle"
            elif opcion == "2":
                # Ya está en favoritas
                print(f"\n💔 '{pelicula.titulo}' ya está en tus favoritas")
                pausar()
                return "volver_detalle"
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
    
    def _eliminar_de_favoritas(self):
        """Permite eliminar películas de favoritas"""
        if not self.favoritas:
            print("❌ No hay películas para eliminar")
            pausar()
            return
        
        self.menu_views.mostrar_menu_eliminar_favoritas(self.favoritas)
        
        total_favoritas = len(self.favoritas)
        opcion = self.menu_views.obtener_pelicula_a_eliminar(total_favoritas)
        
        if opcion == str(total_favoritas + 1):
            return  # Cancelar
        
        try:
            numero = int(opcion)
            if 1 <= numero <= total_favoritas:
                pelicula_eliminada = self.favoritas.pop(numero - 1)
                print(f"\n💔 '{pelicula_eliminada.titulo}' eliminada de favoritas")
                pausar()
        except ValueError:
            print("❌ Por favor ingresa un número válido")
    
    def agregar_a_favoritas(self, pelicula: Pelicula):
        """Agrega una película a la lista de favoritas"""
        if pelicula in self.favoritas:
            print(f"\n💔 '{pelicula.titulo}' ya está en tus favoritas")
        else:
            self.favoritas.append(pelicula)
            print(f"\n❤️ ¡'{pelicula.titulo}' agregada a favoritas!")
            print(f"📊 Ahora tienes {len(self.favoritas)} película(s) favorita(s)")
        
        pausar()
        return "volver_detalle"
    
    def _agregar_al_historial(self, pelicula: Pelicula):
        """Agrega una película al historial de vistas"""
        if pelicula not in self.historial:
            self.historial.append(pelicula)
    
    def obtener_favoritas(self) -> List[Pelicula]:
        """Obtiene la lista de películas favoritas"""
        return self.favoritas.copy()
    
    def obtener_historial(self) -> List[Pelicula]:
        """Obtiene el historial de películas vistas"""
        return self.historial.copy()
    
    def limpiar_favoritas(self):
        """Limpia la lista de favoritas"""
        self.favoritas.clear()
        print("🧹 Lista de favoritas limpiada")
    
    def limpiar_historial(self):
        """Limpia el historial de películas vistas"""
        self.historial.clear()
        print("🧹 Historial de películas limpiado")
    
    def limpiar_datos_sesion(self):
        """Limpia todos los datos de la sesión"""
        if self.favoritas or self.historial:
            if self.estadisticas_views.preguntar_limpiar_datos():
                self.limpiar_favoritas()
                self.limpiar_historial()
                print("🧹 Datos de sesión limpiados")
    
    def mostrar_resumen_sesion(self):
        """Muestra un resumen de la sesión actual"""
        self.estadisticas_views.mostrar_resumen_sesion(self.favoritas, self.historial)
    
    def obtener_estadisticas_favoritas(self) -> dict:
        """Obtiene estadísticas de las películas favoritas"""
        if not self.favoritas:
            return {}
        
        ratings = [p.rating for p in self.favoritas]
        años = [p.año for p in self.favoritas]
        
        return {
            'total': len(self.favoritas),
            'rating_promedio': sum(ratings) / len(ratings),
            'rating_maximo': max(ratings),
            'rating_minimo': min(ratings),
            'año_antiguo': min(años),
            'año_reciente': max(años),
            'mejor_calificada': max(self.favoritas, key=lambda x: x.rating)
        }
    
    def obtener_estadisticas_historial(self) -> dict:
        """Obtiene estadísticas del historial de películas vistas"""
        if not self.historial:
            return {}
        
        ratings = [p.rating for p in self.historial]
        años = [p.año for p in self.historial]
        
        return {
            'total': len(self.historial),
            'rating_promedio': sum(ratings) / len(ratings),
            'rating_maximo': max(ratings),
            'rating_minimo': min(ratings),
            'año_antiguo': min(años),
            'año_reciente': max(años),
            'mejor_calificada': max(self.historial, key=lambda x: x.rating)
        }
    
    def buscar_en_favoritas(self, termino: str) -> List[Pelicula]:
        """Busca películas en favoritas por título"""
        termino_lower = termino.lower()
        return [p for p in self.favoritas if termino_lower in p.titulo.lower()]
    
    def ordenar_favoritas_por_rating(self, descendente: bool = True) -> List[Pelicula]:
        """Ordena las favoritas por rating"""
        return sorted(self.favoritas, key=lambda x: x.rating, reverse=descendente)
    
    def ordenar_favoritas_por_año(self, descendente: bool = True) -> List[Pelicula]:
        """Ordena las favoritas por año"""
        return sorted(self.favoritas, key=lambda x: x.año, reverse=descendente)
    
    def obtener_favoritas_por_genero(self, genero: str) -> List[Pelicula]:
        """Obtiene las favoritas de un género específico"""
        # Esto requeriría acceso a la base de datos para determinar el género
        # Por ahora retornamos todas las favoritas
        return self.favoritas.copy()
