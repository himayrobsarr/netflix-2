"""
Vistas para mostrar estadísticas del sistema
"""

from utils.helpers import limpiar_pantalla, pausar, mostrar_separador, mostrar_subseparador
from utils.constants import EMOJIS_GENERO

class EstadisticasViews:
    """Clase para manejar las vistas de estadísticas"""
    
    def mostrar_estadisticas_completas(self, estadisticas, generos_info):
        """Muestra estadísticas completas del sistema"""
        limpiar_pantalla()
        
        print("📊 ESTADÍSTICAS COMPLETAS DEL SISTEMA")
        mostrar_separador()
        
        # Estadísticas básicas
        print(f"🎬 Total de películas en el sistema: {estadisticas['total_peliculas']}")
        print(f"❤️ Películas en favoritas: {estadisticas.get('favoritas', 0)}")
        print(f"📚 Películas vistas: {estadisticas.get('historial', 0)}")
        
        # Películas por género
        print("\n🎭 PELÍCULAS POR GÉNERO:")
        mostrar_subseparador(30)
        for genero, info in generos_info.items():
            emoji = EMOJIS_GENERO.get(genero, "🎬")
            nombre = genero.replace('_', ' ').title()
            print(f"{emoji} {nombre}: {info['total']} películas")
        
        # Estadísticas de años
        print("\n📅 ESTADÍSTICAS POR DÉCADAS:")
        mostrar_subseparador(30)
        if 'decadas' in estadisticas:
            for decada in sorted(estadisticas['decadas'].keys()):
                print(f"📆 {decada}s: {estadisticas['decadas'][decada]} películas")
        
        # Estadísticas de ratings
        print("\n⭐ ESTADÍSTICAS DE CALIFICACIONES:")
        mostrar_subseparador(35)
        print(f"📈 Rating promedio general: {estadisticas['rating_promedio']:.2f}/10")
        print(f"🏆 Rating más alto: {estadisticas['rating_maximo']}/10")
        print(f"📉 Rating más bajo: {estadisticas['rating_minimo']}/10")
        
        # Distribución de calificaciones
        total = estadisticas['total_peliculas']
        excelentes = estadisticas['excelentes']
        muy_buenas = estadisticas['muy_buenas']
        buenas = estadisticas['buenas']
        regulares = estadisticas['regulares']
        
        print(f"\n🏆 Excelentes (≥8.0): {excelentes} ({excelentes/total*100:.1f}%)")
        print(f"⭐ Muy buenas (7.0-7.9): {muy_buenas} ({muy_buenas/total*100:.1f}%)")
        print(f"👍 Buenas (6.0-6.9): {buenas} ({buenas/total*100:.1f}%)")
        print(f"😐 Regulares (<6.0): {regulares} ({regulares/total*100:.1f}%)")
        
        pausar()
    
    def mostrar_estadisticas_genero(self, genero, estadisticas):
        """Muestra estadísticas de un género específico"""
        limpiar_pantalla()
        
        nombre_genero = genero.replace('_', ' ').title()
        emoji = EMOJIS_GENERO.get(genero, "🎬")
        
        print(f"{emoji} ESTADÍSTICAS DE {nombre_genero.upper()} {emoji}")
        mostrar_separador()
        
        print(f"📊 Total de películas: {estadisticas['total']}")
        print(f"⭐ Rating promedio: {estadisticas['rating_promedio']:.2f}/10")
        print(f"🏆 Rating más alto: {estadisticas['rating_maximo']}/10")
        print(f"📉 Rating más bajo: {estadisticas['rating_minimo']}/10")
        print(f"📅 Año más antiguo: {estadisticas['año_antiguo']}")
        print(f"📅 Año más reciente: {estadisticas['año_reciente']}")
        
        pausar()
    
    def mostrar_top_10(self, top_peliculas):
        """Muestra las 10 películas mejor calificadas"""
        limpiar_pantalla()
        
        print("🏆 TOP 10 PELÍCULAS MEJOR CALIFICADAS 🏆")
        mostrar_separador()
        
        print("🥇 ¡Las mejores películas según su calificación!")
        mostrar_separador()
        print(f"{'POS':<4} {'TÍTULO':<30} {'GÉNERO':<12} {'RATING':<8} {'AÑO'}")
        print("━" * 60)
        
        for i, (pelicula, genero) in enumerate(top_peliculas, 1):
            # Emojis especiales para los primeros 3 lugares
            if i == 1:
                pos = "🥇"
            elif i == 2:
                pos = "🥈"
            elif i == 3:
                pos = "🥉"
            else:
                pos = f"{i:2d}."
            
            titulo = pelicula.titulo
            if len(titulo) > 27:
                titulo = titulo[:24] + "..."
            
            genero_mostrar = genero.replace('_', ' ').title()
            if len(genero_mostrar) > 9:
                genero_mostrar = genero_mostrar[:9] + "."
            
            print(f"{pos:<4} {titulo:<30} {genero_mostrar:<12} ⭐{pelicula.rating:<7} {pelicula.año}")
        
        print("━" * 60)
        print(f"11. ⬅️ Volver al menú principal")
    
    def obtener_seleccion_top_10(self):
        """Obtiene la selección del usuario del top 10"""
        from utils.helpers import obtener_entrada_usuario
        
        opciones_validas = [str(i) for i in range(1, 12)]  # 1-10 + 11 para volver
        opcion = obtener_entrada_usuario("\n👉 Elige una película (1-10) o 11 para volver: ", opciones_validas)
        
        if opcion == "11":
            return None  # Volver al menú principal
        
        return int(opcion) - 1  # Índice de la película
    
    def mostrar_estadisticas_favoritas(self, favoritas):
        """Muestra estadísticas de las películas favoritas"""
        if not favoritas:
            print("\n❌ No hay favoritas para mostrar estadísticas")
            pausar()
            return
        
        print("\n📊 ESTADÍSTICAS DE TUS FAVORITAS")
        mostrar_subseparador(45)
        
        # Rating promedio
        ratings = [p.rating for p in favoritas]
        promedio = sum(ratings) / len(ratings)
        print(f"⭐ Rating promedio: {promedio:.2f}/10")
        
        # Año más antiguo y más reciente
        años = [p.año for p in favoritas]
        print(f"📅 Película más antigua: {min(años)}")
        print(f"📅 Película más reciente: {max(años)}")
        
        # Total de favoritas
        print(f"🎬 Total de favoritas: {len(favoritas)}")
        
        # Mejor calificada en favoritas
        mejor = max(favoritas, key=lambda x: x.rating)
        print(f"🏆 Tu favorita mejor calificada: {mejor.titulo} ({mejor.rating}/10)")
        
        pausar()
    
    def mostrar_estadisticas_personas(self, directores_top, actores_top):
        """Muestra estadísticas de directores y actores más frecuentes"""
        print("\n🎭 DIRECTORES Y ACTORES MÁS FRECUENTES:")
        mostrar_subseparador(40)
        
        # Top directores
        print("🎬 Top directores:")
        for i, (director, cantidad) in enumerate(directores_top, 1):
            print(f"   {i}. {director}: {cantidad} película(s)")
        
        # Top actores
        print("\n👥 Top actores:")
        for i, (actor, cantidad) in enumerate(actores_top, 1):
            print(f"   {i}. {actor}: {cantidad} película(s)")
    
    def mostrar_resumen_sesion(self, favoritas, historial):
        """Muestra un resumen de la sesión actual"""
        print("\n📋 RESUMEN DE TU SESIÓN:")
        mostrar_subseparador(30)
        print(f"❤️ Películas agregadas a favoritas: {len(favoritas)}")
        print(f"🍿 Películas 'vistas': {len(historial)}")
        
        if historial:
            print("\n🎬 Últimas películas vistas:")
            for i, pelicula in enumerate(historial[-3:], 1):  # Últimas 3
                print(f"   {i}. {pelicula.titulo} ({pelicula.año})")
        
        if favoritas:
            print(f"\n❤️ Tu película favorita mejor calificada:")
            mejor_favorita = max(favoritas, key=lambda x: x.rating)
            print(f"   🏆 {mejor_favorita.titulo} ({mejor_favorita.rating}/10)")
    
    def preguntar_limpiar_datos(self):
        """Pregunta si quiere limpiar los datos de la sesión"""
        print("\n🗑️ ¿Quieres limpiar los datos de esta sesión?")
        print("   (Esto eliminará favoritas e historial)")
        print("1. ✅ Sí, limpiar todo")
        print("2. ❌ No, mantener datos")
        
        from utils.helpers import obtener_entrada_usuario
        opcion = obtener_entrada_usuario("\n👉 Elige (1 o 2): ", ['1', '2'])
        return opcion == "1"
