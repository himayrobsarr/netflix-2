"""
Modelo de datos para una película
"""

from dataclasses import dataclass
from typing import List

@dataclass
class Pelicula:
    """Clase que representa una película"""
    
    id: int
    titulo: str
    año: int
    duración: str
    sinopsis: str
    rating: float
    director: str
    actores: str
    
    def __post_init__(self):
        """Validaciones después de la inicialización"""
        if not isinstance(self.rating, (int, float)) or not 0 <= self.rating <= 10:
            raise ValueError("El rating debe ser un número entre 0 y 10")
        
        if not isinstance(self.año, int) or self.año < 1900 or self.año > 2030:
            raise ValueError("El año debe ser un número entre 1900 y 2030")
    
    @property
    def duracion_minutos(self) -> int:
        """Obtiene la duración en minutos"""
        return int(self.duración.split()[0])
    
    @property
    def decada(self) -> int:
        """Obtiene la década de la película"""
        return (self.año // 10) * 10
    
    @property
    def lista_actores(self) -> List[str]:
        """Obtiene la lista de actores como lista"""
        return [actor.strip() for actor in self.actores.split(',')]
    
    @property
    def num_actores(self) -> int:
        """Obtiene el número de actores principales"""
        return len(self.lista_actores)
    
    def es_excelente(self) -> bool:
        """Verifica si la película es excelente (rating >= 8.0)"""
        return self.rating >= 8.0
    
    def es_muy_buena(self) -> bool:
        """Verifica si la película es muy buena (rating >= 7.0)"""
        return self.rating >= 7.0
    
    def es_corta(self) -> bool:
        """Verifica si la película es corta (< 90 min)"""
        return self.duracion_minutos < 90
    
    def es_larga(self) -> bool:
        """Verifica si la película es larga (>= 150 min)"""
        return self.duracion_minutos >= 150
    
    def __str__(self) -> str:
        """Representación en string de la película"""
        return f"{self.titulo} ({self.año}) - ⭐{self.rating}/10"
    
    def __repr__(self) -> str:
        """Representación técnica de la película"""
        return f"Pelicula(id={self.id}, titulo='{self.titulo}', año={self.año}, rating={self.rating})"
