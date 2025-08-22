import numpy as np

class Figura:
    def __init__(self):
        """Define as coordenadas e cores dos vértices para representar um cubo.

        Returns:
            tuple: Tupla contendo as coordenadas e as cores das faces do cubo.
        """
        # Define as coordenadas dos vértices do cubo
        self.vertices = np.array(
            [
                [-0.5, -0.5, -0.1],
                [0.5, -0.5, 0.1],
                [0.5, 0.5, 0.1],
                [-0.5, 0.5, -0.1],
                [-0.5, -0.5, 0.3],
                [0.5, -0.5, 0.5],
                [0.5, 0.5, 0.5],
                [-0.5, 0.5, 0.3],
            ]
        )

        # Define as coordenadas das faces do cubo
        self.faces = [
            [0, 1, 2, 3],
            [1, 5, 6, 2],
            [5, 4, 7, 6],
            [4, 0, 3, 7],
            [3, 2, 6, 7],
            [0, 4, 5, 1],
        ]