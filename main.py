"""
NETFLIX CONSOLE - Versión Modularizada
Punto de entrada principal del programa
"""

from models.database import Database
from views.menu_views import MenuViews
from controllers.pelicula_controller import PeliculaController
from controllers.genero_controller import GeneroController
from controllers.busqueda_controller import BusquedaController
from controllers.favoritos_controller import FavoritosController
from utils.helpers import limpiar_pantalla, pausar

def main():
    """Función principal del programa"""
    try:
        # Inicializar la base de datos
        print("🎬 Iniciando Netflix Console...")
        print("⏳ Cargando base de datos de películas...")
        
        database = Database()
        print(f"📊 {database.total_peliculas} películas disponibles")
        pausar()
        
        # Inicializar controladores
        pelicula_controller = PeliculaController(database)
        genero_controller = GeneroController(database)
        busqueda_controller = BusquedaController(database)
        favoritos_controller = FavoritosController()
        
        # Inicializar vistas
        menu_views = MenuViews()
        
        # Bucle principal del programa
        while True:
            try:
                limpiar_pantalla()
                menu_views.mostrar_header()
                menu_views.mostrar_menu_principal()
                
                opcion = menu_views.obtener_opcion_usuario()
                
                # Procesar la opción elegida
                if opcion == "0":
                    if menu_views.confirmar_salida():
                        menu_views.mostrar_despedida()
                        favoritos_controller.mostrar_resumen_sesion()
                        favoritos_controller.limpiar_datos_sesion()
                        break
                
                elif opcion == "1":
                    genero_controller.navegar_genero("accion", "ACCIÓN")
                    
                elif opcion == "2":
                    genero_controller.navegar_genero("comedia", "COMEDIA")
                    
                elif opcion == "3":
                    genero_controller.navegar_genero("terror", "TERROR")
                    
                elif opcion == "4":
                    genero_controller.navegar_genero("romance", "ROMANCE")
                    
                elif opcion == "5":
                    genero_controller.navegar_genero("ciencia_ficcion", "CIENCIA FICCIÓN")
                    
                elif opcion == "6":
                    busqueda_controller.mostrar_busqueda_avanzada()
                    
                elif opcion == "7":
                    pelicula_controller.mostrar_top_10()
                    
                elif opcion == "8":
                    favoritos_controller.mostrar_favoritas()
                    
                elif opcion == "9":
                    pelicula_controller.mostrar_estadisticas_completas()
                    
            except KeyboardInterrupt:
                if menu_views.confirmar_salida():
                    break
            except Exception as e:
                print(f"\n❌ Error inesperado: {e}")
                print("🔧 El programa continuará funcionando...")
                pausar()
                
    except Exception as e:
        print(f"❌ Error crítico: {e}")
        print("🔧 No se puede continuar sin la base de datos")
        input("Presiona Enter para salir...")

if __name__ == "__main__":
    main()

