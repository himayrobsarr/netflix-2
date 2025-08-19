"""
Vistas para los menús del sistema Netflix Console
"""

from utils.helpers import limpiar_pantalla, pausar, obtener_entrada_usuario
from utils.constants import ANCHO_PANTALLA, ANCHO_MENU

class MenuViews:
    """Clase para manejar todas las vistas de menús"""
    
    def mostrar_header(self):
        """Muestra el encabezado del programa"""
        print("=" * ANCHO_PANTALLA)
        print("🎬" + " " * 20 + "NETFLIX CONSOLE" + " " * 20 + "🎬")
        print("=" * ANCHO_PANTALLA)
        print("🍿 Tu plataforma de películas favorita en la consola 🍿")
        print("=" * ANCHO_PANTALLA)
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal con todas las opciones"""
        print("\n🎯 ¿QUÉ QUIERES HACER HOY?")
        print("━" * ANCHO_MENU)
        print("1. 🔥 Películas de Acción")
        print("2. 😂 Películas de Comedia")
        print("3. 👻 Películas de Terror")
        print("4. ❤️ Películas de Romance")
        print("5. 🚀 Películas de Ciencia Ficción")
        print("6. 🔍 Buscar película específica")
        print("7. 🏆 Top 10 mejor calificadas")
        print("8. ❤️ Ver mis películas favoritas")
        print("9. 📊 Estadísticas del sistema")
        print("0. ❌ Salir del programa")
        print("━" * ANCHO_MENU)
    
    def obtener_opcion_usuario(self):
        """Obtiene y valida la opción del usuario"""
        opciones_validas = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        return obtener_entrada_usuario("\n👉 Elige una opción (0-9): ", opciones_validas)
    
    def confirmar_salida(self):
        """Confirma si el usuario realmente quiere salir"""
        print("\n❓ ¿Estás seguro de que quieres salir?")
        print("1. ✅ Sí, salir del programa")
        print("2. ❌ No, volver al menú")
        
        opcion = obtener_entrada_usuario("\n👉 Elige (1 o 2): ", ['1', '2'])
        return opcion == "1"
    
    def mostrar_despedida(self):
        """Muestra mensaje de despedida"""
        limpiar_pantalla()
        self.mostrar_header()
        
        print("\n📋 RESUMEN DE TU SESIÓN:")
        print("━" * 30)
        print("🎬 ¡Gracias por usar Netflix Console! 🎬")
        print("🍿 ¡Que disfrutes viendo películas reales! 🍿")
        print("👋 ¡Hasta la próxima!")
    
    def mostrar_menu_busqueda_avanzada(self):
        """Muestra el menú de búsqueda avanzada"""
        print("🔍 BÚSQUEDA AVANZADA")
        print("=" * 40)
        print("1. 🎬 Buscar por título")
        print("2. 🎭 Buscar por director")
        print("3. 👥 Buscar por actor")
        print("4. 📅 Buscar por año")
        print("5. ⭐ Buscar por rating mínimo")
        print("6. ⬅️ Volver al menú")
        print("=" * 40)
    
    def obtener_tipo_busqueda(self):
        """Obtiene el tipo de búsqueda del usuario"""
        opciones_validas = ['1', '2', '3', '4', '5', '6']
        return obtener_entrada_usuario("\n👉 Elige tipo de búsqueda (1-6): ", opciones_validas)
    
    def mostrar_menu_favoritas(self, total_favoritas: int):
        """Muestra el menú de favoritas"""
        print("❤️ MIS PELÍCULAS FAVORITAS ❤️")
        print("=" * 50)
        
        if total_favoritas == 0:
            print("💔 No tienes películas favoritas aún")
            print("\n💡 Consejos para agregar favoritas:")
            print("   • Navega por géneros")
            print("   • Selecciona una película")
            print("   • Elige 'Agregar a favoritas'")
            pausar()
            return None
        
        print(f"❤️ Tienes {total_favoritas} película(s) favorita(s)")
        print("=" * 50)
        print(f"{'#':<3} {'TÍTULO':<35} {'AÑO':<6} {'RATING'}")
        print("━" * 50)
        
        # Las opciones se mostrarán en el controlador
        return total_favoritas
    
    def mostrar_opciones_favoritas(self, total_favoritas: int):
        """Muestra las opciones disponibles para favoritas"""
        print("━" * 50)
        print(f"{total_favoritas + 1}. 🗑️ Eliminar película de favoritas")
        print(f"{total_favoritas + 2}. 📊 Estadísticas de favoritas")
        print(f"{total_favoritas + 3}. ⬅️ Volver al menú principal")
    
    def obtener_opcion_favoritas(self, total_favoritas: int):
        """Obtiene la opción del usuario para favoritas"""
        opciones_validas = [str(i) for i in range(1, total_favoritas + 4)]
        return obtener_entrada_usuario(f"\n👉 Elige una opción (1-{total_favoritas + 3}): ", opciones_validas)
    
    def mostrar_menu_eliminar_favoritas(self, favoritas):
        """Muestra el menú para eliminar favoritas"""
        limpiar_pantalla()
        print("🗑️ ELIMINAR DE FAVORITAS")
        print("=" * 40)
        
        print(f"{'#':<3} {'TÍTULO':<30} {'AÑO'}")
        print("━" * 40)
        
        for i, pelicula in enumerate(favoritas, 1):
            titulo = pelicula.titulo
            if len(titulo) > 27:
                titulo = titulo[:24] + "..."
            print(f"{i:<3} {titulo:<30} {pelicula.año}")
        
        print("━" * 40)
        print(f"{len(favoritas) + 1}. ⬅️ Cancelar")
    
    def obtener_pelicula_a_eliminar(self, total_favoritas: int):
        """Obtiene qué película eliminar de favoritas"""
        opciones_validas = [str(i) for i in range(1, total_favoritas + 2)]
        return obtener_entrada_usuario(f"\n👉 ¿Cuál quieres eliminar? (1-{total_favoritas + 1}): ", opciones_validas)
