"""
Vistas para mostrar información de películas
"""

from utils.helpers import limpiar_pantalla, pausar, formatear_titulo, formatear_genero, dividir_sinopsis
from utils.constants import ANCHO_TABLA, EMOJIS_GENERO, MENSAJES_GENERO

class PeliculaViews:
    """Clase para manejar las vistas relacionadas con películas"""
    
    def mostrar_peliculas_genero(self, peliculas, genero, nombre_genero):
        """Muestra todas las películas de un género específico"""
        limpiar_pantalla()
        
        emoji = EMOJIS_GENERO.get(genero, "🎬")
        mensaje = MENSAJES_GENERO.get(genero, "¡Disfruta de estas increíbles películas!")
        
        print(f"{emoji} PELÍCULAS DE {nombre_genero.upper()} {emoji}")
        print("=" * ANCHO_TABLA)
        print(f"✨ {mensaje}")
        print("=" * ANCHO_TABLA)
        
        # Mostrar encabezado de la tabla
        print(f"{'#':<3} {'TÍTULO':<35} {'AÑO':<6} {'RATING':<8}")
        print("━" * ANCHO_TABLA)
        
        # Mostrar lista numerada de películas
        for i, pelicula in enumerate(peliculas, 1):
            titulo = formatear_titulo(pelicula.titulo)
            
            # Destacar películas con rating alto
            if pelicula.es_excelente():
                print(f"{i:<3} {titulo:<35} {pelicula.año:<6} ⭐{pelicula.rating:<7} 🏆")
            else:
                print(f"{i:<3} {titulo:<35} {pelicula.año:<6} ⭐{pelicula.rating:<7}")
        
        print("━" * ANCHO_TABLA)
        print(f"{len(peliculas) + 1}. ⬅️ Volver al menú principal")
        print(f"\n📊 Total en este género: {len(peliculas)} películas")
    
    def obtener_seleccion_pelicula(self, total_peliculas: int):
        """Obtiene la selección de película del usuario"""
        from utils.helpers import obtener_entrada_usuario
        
        opciones_validas = [str(i) for i in range(1, total_peliculas + 2)]
        opcion = obtener_entrada_usuario(
            f"\n👉 Elige una película (1-{total_peliculas}) o {total_peliculas + 1} para volver: ",
            opciones_validas
        )
        
        if opcion == str(total_peliculas + 1):
            return None  # Volver al menú principal
        
        return int(opcion) - 1  # Índice de la película
    
    def mostrar_detalle_pelicula(self, pelicula):
        """Muestra todos los detalles de una película"""
        limpiar_pantalla()
        
        # Encabezado de la película
        print("🎬" + "=" * 58 + "🎬")
        titulo = pelicula.titulo.upper()
        espacios = (60 - len(titulo)) // 2
        print(" " * espacios + titulo + " " * espacios)
        print("🎬" + "=" * 58 + "🎬")
        
        # Información básica
        print(f"\n📅 Año: {pelicula.año}")
        print(f"⏱️ Duración: {pelicula.duración}")
        print(f"⭐ Rating: {pelicula.rating}/10")
        print(f"🎭 Director: {pelicula.director}")
        print(f"👥 Actores principales: {pelicula.actores}")
        
        # Sinopsis
        print(f"\n📖 SINOPSIS:")
        print("━" * 60)
        
        lineas_sinopsis = dividir_sinopsis(pelicula.sinopsis)
        for linea in lineas_sinopsis:
            print(linea)
        
        print("━" * 60)
    
    def mostrar_opciones_pelicula(self):
        """Muestra las opciones disponibles para una película"""
        print("\n🎯 ¿QUÉ QUIERES HACER?")
        print("━" * 30)
        print("1. 🍿 'Ver' esta película")
        print("2. ❤️ Agregar a favoritas")
        print("3. 📊 Ver más estadísticas")
        print("4. ⬅️ Volver a la lista")
        print("5. 🏠 Volver al menú principal")
        print("━" * 30)
    
    def obtener_opcion_pelicula(self):
        """Obtiene la opción del usuario para una película"""
        from utils.helpers import obtener_entrada_usuario
        
        opciones_validas = ['1', '2', '3', '4', '5']
        return obtener_entrada_usuario("\n👉 Elige una opción (1-5): ", opciones_validas)
    
    def mostrar_simulacion_reproduccion(self, pelicula):
        """Muestra la simulación de reproducción de una película"""
        limpiar_pantalla()
        
        print("🎬" + "=" * 58 + "🎬")
        print(f"     🍿 REPRODUCIENDO: {pelicula.titulo} 🍿")
        print("🎬" + "=" * 58 + "🎬")
        
        print("\n🎵 *Música épica de apertura* 🎵")
        print("🎥 *Títulos iniciales aparecen* 🎥")
        print("🍿 *Te acomodas en tu asiento virtual* 🍿")
        print("✨ *La magia del cine comienza* ✨")
        
        print(f"\n📽️ Disfrutando de '{pelicula.titulo}'...")
        print(f"⏱️ Duración: {pelicula.duración}")
        print("🎭 *Actuaciones increíbles en pantalla*")
        print("🎼 *Banda sonora épica*")
        
        input("\n⏸️ Presiona Enter cuando 'termines' de ver la película...")
        
        print("\n🎉 ¡Película terminada!")
        print("⭐ ¡Esperamos que la hayas disfrutado!")
        print(f"📚 '{pelicula.titulo}' agregada a tu historial")
        
        pausar()
    
    def mostrar_estadisticas_pelicula(self, pelicula):
        """Muestra estadísticas adicionales de una película"""
        from utils.helpers import obtener_categoria_rating, obtener_tipo_duracion
        
        print(f"\n📊 ESTADÍSTICAS DE '{pelicula.titulo}'")
        print("━" * 50)
        
        # Estadísticas básicas
        print(f"🆔 ID en base de datos: {pelicula.id}")
        print(f"📅 Año de estreno: {pelicula.año}")
        print(f"📆 Década: {pelicula.decada}s")
        
        # Categoría por rating
        categoria = obtener_categoria_rating(pelicula.rating)
        print(f"🏅 Categoría: {categoria}")
        
        # Estadísticas de duración
        tipo_duracion = obtener_tipo_duracion(pelicula.duracion_minutos)
        print(f"⏱️ Tipo de duración: {tipo_duracion}")
        print(f"🕓 Minutos totales: {pelicula.duracion_minutos}")
        
        # Contar actores
        print(f"👥 Actores principales: {pelicula.num_actores}")
        
        pausar()
    
    def mostrar_resultados_busqueda(self, resultados, termino):
        """Muestra los resultados de una búsqueda"""
        limpiar_pantalla()
        
        if not resultados:
            print("🔍 RESULTADOS DE BÚSQUEDA")
            print("=" * 40)
            print(f"❌ No se encontraron películas con '{termino}'")
            print("\n💡 Sugerencias:")
            print("   • Verifica la ortografía")
            print("   • Intenta con menos palabras")
            print("   • Usa solo parte del título")
            pausar()
            return
        
        print("🔍 RESULTADOS DE BÚSQUEDA")
        print("=" * 60)
        print(f"🎯 Término buscado: '{termino}'")
        print(f"📊 Se encontraron {len(resultados)} película(s)")
        print("=" * 60)
        
        # Mostrar resultados
        print(f"{'#':<3} {'TÍTULO':<30} {'GÉNERO':<12} {'AÑO':<6} {'RATING'}")
        print("━" * 60)
        
        for i, (pelicula, genero) in enumerate(resultados, 1):
            titulo = formatear_titulo(pelicula.titulo, 27)
            genero_mostrar = formatear_genero(genero)
            print(f"{i:<3} {titulo:<30} {genero_mostrar:<12} {pelicula.año:<6} ⭐{pelicula.rating}")
        
        print("━" * 60)
        print(f"{len(resultados) + 1}. ⬅️ Volver al menú principal")
    
    def obtener_seleccion_busqueda(self, total_resultados: int):
        """Obtiene la selección de los resultados de búsqueda"""
        from utils.helpers import obtener_entrada_usuario
        
        opciones_validas = [str(i) for i in range(1, total_resultados + 2)]
        opcion = obtener_entrada_usuario(
            f"\n👉 Elige una película (1-{total_resultados}) o {total_resultados + 1} para volver: ",
            opciones_validas
        )
        
        if opcion == str(total_resultados + 1):
            return None  # Volver al menú principal
        
        return int(opcion) - 1  # Índice del resultado
