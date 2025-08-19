"""
Servicio para manejar cálculos de estadísticas
"""

from typing import Dict, List, Tuple
from models.pelicula import Pelicula
from collections import Counter, defaultdict

class StatsService:
    """Servicio para manejar cálculos de estadísticas"""
    
    def __init__(self):
        pass
    
    def calcular_estadisticas_generales(self, peliculas: List[Pelicula]) -> Dict:
        """Calcula estadísticas generales de todas las películas"""
        if not peliculas:
            return {}
        
        # Estadísticas básicas
        total = len(peliculas)
        ratings = [p.rating for p in peliculas]
        años = [p.año for p in peliculas]
        
        # Rating promedio y extremos
        rating_promedio = sum(ratings) / total
        rating_maximo = max(ratings)
        rating_minimo = min(ratings)
        
        # Años extremos
        año_antiguo = min(años)
        año_reciente = max(años)
        
        # Distribución por categorías de rating
        excelentes = len([r for r in ratings if r >= 8.0])
        muy_buenas = len([r for r in ratings if 7.0 <= r < 8.0])
        buenas = len([r for r in ratings if 6.0 <= r < 7.0])
        regulares = len([r for r in ratings if r < 6.0])
        
        return {
            'total_peliculas': total,
            'rating_promedio': rating_promedio,
            'rating_maximo': rating_maximo,
            'rating_minimo': rating_minimo,
            'año_antiguo': año_antiguo,
            'año_reciente': año_reciente,
            'excelentes': excelentes,
            'muy_buenas': muy_buenas,
            'buenas': buenas,
            'regulares': regulares
        }
    
    def calcular_estadisticas_por_genero(self, peliculas_por_genero: Dict[str, List[Pelicula]]) -> Dict[str, Dict]:
        """Calcula estadísticas para cada género"""
        estadisticas = {}
        
        for genero, peliculas in peliculas_por_genero.items():
            if peliculas:
                estadisticas[genero] = self.calcular_estadisticas_generales(peliculas)
        
        return estadisticas
    
    def calcular_estadisticas_por_decada(self, peliculas: List[Pelicula]) -> Dict[int, int]:
        """Calcula estadísticas por décadas"""
        decadas = defaultdict(int)
        
        for pelicula in peliculas:
            decada = pelicula.decada
            decadas[decada] += 1
        
        return dict(decadas)
    
    def calcular_top_directores(self, peliculas: List[Pelicula], top_n: int = 5) -> List[Tuple[str, int]]:
        """Calcula los directores con más películas"""
        directores = Counter()
        
        for pelicula in peliculas:
            directores[pelicula.director] += 1
        
        return directores.most_common(top_n)
    
    def calcular_top_actores(self, peliculas: List[Pelicula], top_n: int = 5) -> List[Tuple[str, int]]:
        """Calcula los actores con más películas"""
        actores = Counter()
        
        for pelicula in peliculas:
            for actor in pelicula.lista_actores:
                actores[actor] += 1
        
        return actores.most_common(top_n)
    
    def calcular_distribucion_duracion(self, peliculas: List[Pelicula]) -> Dict[str, int]:
        """Calcula la distribución de películas por duración"""
        distribucion = {
            'cortas': 0,      # < 90 min
            'estandar': 0,    # 90-149 min
            'largas': 0       # >= 150 min
        }
        
        for pelicula in peliculas:
            duracion = pelicula.duracion_minutos
            
            if duracion < 90:
                distribucion['cortas'] += 1
            elif duracion < 150:
                distribucion['estandar'] += 1
            else:
                distribucion['largas'] += 1
        
        return distribucion
    
    def calcular_rating_promedio_por_año(self, peliculas: List[Pelicula]) -> Dict[int, float]:
        """Calcula el rating promedio por año"""
        ratings_por_año = defaultdict(list)
        
        for pelicula in peliculas:
            ratings_por_año[pelicula.año].append(pelicula.rating)
        
        # Calcular promedio para cada año
        promedios = {}
        for año, ratings in ratings_por_año.items():
            promedios[año] = sum(ratings) / len(ratings)
        
        return promedios
    
    def calcular_rating_promedio_por_decada(self, peliculas: List[Pelicula]) -> Dict[int, float]:
        """Calcula el rating promedio por década"""
        ratings_por_decada = defaultdict(list)
        
        for pelicula in peliculas:
            decada = pelicula.decada
            ratings_por_decada[decada].append(pelicula.rating)
        
        # Calcular promedio para cada década
        promedios = {}
        for decada, ratings in ratings_por_decada.items():
            promedios[decada] = sum(ratings) / len(ratings)
        
        return promedios
    
    def calcular_correlacion_rating_año(self, peliculas: List[Pelicula]) -> float:
        """Calcula la correlación entre rating y año"""
        if len(peliculas) < 2:
            return 0.0
        
        # Obtener datos
        ratings = [p.rating for p in peliculas]
        años = [p.año for p in peliculas]
        
        # Calcular correlación de Pearson
        n = len(peliculas)
        sum_xy = sum(r * a for r, a in zip(ratings, años))
        sum_x = sum(ratings)
        sum_y = sum(años)
        sum_x2 = sum(r * r for r in ratings)
        sum_y2 = sum(a * a for a in años)
        
        numerador = n * sum_xy - sum_x * sum_y
        denominador = ((n * sum_x2 - sum_x * sum_x) * (n * sum_y2 - sum_y * sum_y)) ** 0.5
        
        if denominador == 0:
            return 0.0
        
        return numerador / denominador
    
    def calcular_estadisticas_favoritas(self, favoritas: List[Pelicula]) -> Dict:
        """Calcula estadísticas específicas de las películas favoritas"""
        if not favoritas:
            return {}
        
        # Usar el método general
        estadisticas = self.calcular_estadisticas_generales(favoritas)
        
        # Agregar estadísticas específicas de favoritas
        if favoritas:
            mejor_calificada = max(favoritas, key=lambda x: x.rating)
            peor_calificada = min(favoritas, key=lambda x: x.rating)
            
            estadisticas.update({
                'mejor_calificada': mejor_calificada,
                'peor_calificada': peor_calificada,
                'rango_rating': mejor_calificada.rating - peor_calificada.rating
            })
        
        return estadisticas
    
    def calcular_estadisticas_historial(self, historial: List[Pelicula]) -> Dict:
        """Calcula estadísticas específicas del historial de películas vistas"""
        if not historial:
            return {}
        
        # Usar el método general
        estadisticas = self.calcular_estadisticas_generales(historial)
        
        # Agregar estadísticas específicas del historial
        if historial:
            # Películas vistas por día (simulado)
            estadisticas['peliculas_por_sesion'] = len(historial)
            
            # Géneros más vistos
            generos_vistos = defaultdict(int)
            for pelicula in historial:
                # Aquí necesitaríamos acceso a la base de datos para determinar el género
                # Por ahora lo dejamos como placeholder
                pass
        
        return estadisticas
    
    def generar_reporte_estadisticas(self, peliculas: List[Pelicula], 
                                   favoritas: List[Pelicula] = None,
                                   historial: List[Pelicula] = None) -> Dict:
        """Genera un reporte completo de estadísticas"""
        reporte = {
            'fecha_generacion': self._obtener_fecha_actual(),
            'estadisticas_generales': self.calcular_estadisticas_generales(peliculas),
            'estadisticas_por_decada': self.calcular_estadisticas_por_decada(peliculas),
            'top_directores': self.calcular_top_directores(peliculas),
            'top_actores': self.calcular_top_actores(peliculas),
            'distribucion_duracion': self.calcular_distribucion_duracion(peliculas),
            'correlacion_rating_año': self.calcular_correlacion_rating_año(peliculas)
        }
        
        if favoritas:
            reporte['estadisticas_favoritas'] = self.calcular_estadisticas_favoritas(favoritas)
        
        if historial:
            reporte['estadisticas_historial'] = self.calcular_estadisticas_historial(historial)
        
        return reporte
    
    def _obtener_fecha_actual(self) -> str:
        """Obtiene la fecha actual en formato string"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def exportar_estadisticas_csv(self, estadisticas: Dict, archivo_csv: str) -> bool:
        """Exporta las estadísticas a formato CSV"""
        try:
            import csv
            
            with open(archivo_csv, 'w', newline='', encoding='utf-8') as archivo:
                writer = csv.writer(archivo)
                
                # Escribir estadísticas generales
                writer.writerow(['ESTADÍSTICAS GENERALES'])
                writer.writerow(['Métrica', 'Valor'])
                
                for clave, valor in estadisticas['estadisticas_generales'].items():
                    writer.writerow([clave, valor])
                
                writer.writerow([])  # Línea en blanco
                
                # Escribir top directores
                writer.writerow(['TOP DIRECTORES'])
                writer.writerow(['Director', 'Películas'])
                
                for director, cantidad in estadisticas['top_directores']:
                    writer.writerow([director, cantidad])
                
                writer.writerow([])  # Línea en blanco
                
                # Escribir top actores
                writer.writerow(['TOP ACTORES'])
                writer.writerow(['Actor', 'Películas'])
                
                for actor, cantidad in estadisticas['top_actores']:
                    writer.writerow([actor, cantidad])
            
            return True
            
        except Exception as e:
            print(f"❌ Error al exportar estadísticas a CSV: {e}")
            return False
