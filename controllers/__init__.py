"""
Paquete de controladores para Netflix Console
"""

from .pelicula_controller import PeliculaController
from .genero_controller import GeneroController
from .busqueda_controller import BusquedaController
from .favoritos_controller import FavoritosController

__all__ = ['PeliculaController', 'GeneroController', 'BusquedaController', 'FavoritosController']
