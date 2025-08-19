"""
Funciones auxiliares para Netflix Console
"""

import os
from typing import Dict, List, Tuple, Optional

def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    """Pausa el programa hasta que el usuario presione Enter"""
    input("\n⏸️ Presiona Enter para continuar...")

def obtener_categoria_rating(rating: float) -> str:
    """Obtiene la categoría de rating de una película"""
    from .constants import CATEGORIAS_RATING
    
    for limite, categoria in sorted(CATEGORIAS_RATING.items(), reverse=True):
        if rating >= limite:
            return categoria
    return CATEGORIAS_RATING[0.0]

def obtener_tipo_duracion(duracion_min: int) -> str:
    """Obtiene el tipo de duración de una película"""
    from .constants import TIPOS_DURACION
    
    for limite, tipo in sorted(TIPOS_DURACION.items()):
        if duracion_min < limite:
            return tipo
    return TIPOS_DURACION[999]

def formatear_titulo(titulo: str, max_longitud: int = 32) -> str:
    """Formatea un título para que quepa en la tabla"""
    if len(titulo) > max_longitud:
        return titulo[:max_longitud-3] + "..."
    return titulo

def formatear_genero(genero: str, max_longitud: int = 9) -> str:
    """Formatea un nombre de género para la tabla"""
    genero_formateado = genero.replace('_', ' ').title()
    if len(genero_formateado) > max_longitud:
        return genero_formateado[:max_longitud-1] + "."
    return genero_formateado

def dividir_sinopsis(sinopsis: str, max_longitud: int = 57) -> List[str]:
    """Divide una sinopsis en líneas de longitud máxima"""
    palabras = sinopsis.split()
    lineas = []
    linea_actual = ""
    
    for palabra in palabras:
        if len(linea_actual + palabra) <= max_longitud:
            linea_actual += palabra + " "
        else:
            if linea_actual:
                lineas.append(linea_actual.strip())
            linea_actual = palabra + " "
    
    if linea_actual:
        lineas.append(linea_actual.strip())
    
    return lineas

def validar_opcion(opcion: str, opciones_validas: List[str]) -> bool:
    """Valida si una opción es válida"""
    return opcion in opciones_validas

def obtener_entrada_usuario(mensaje: str, opciones_validas: Optional[List[str]] = None) -> str:
    """Obtiene y valida la entrada del usuario"""
    while True:
        try:
            entrada = input(mensaje).strip()
            
            if opciones_validas is None or entrada in opciones_validas:
                return entrada
            else:
                print(f"❌ Opción no válida. Opciones válidas: {', '.join(opciones_validas)}")
                
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            exit(0)
        except Exception as e:
            print(f"❌ Error: {e}")

def mostrar_separador(longitud: int = 60, caracter: str = "=") -> None:
    """Muestra un separador en la consola"""
    print(caracter * longitud)

def mostrar_subseparador(longitud: int = 35, caracter: str = "━") -> None:
    """Muestra un subseparador en la consola"""
    print(caracter * longitud)
