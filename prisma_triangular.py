import numpy as np

def prisma_triangular(self):
    """Define as coordenadas e cores dos vértices para representar um prisma triangular.

    Returns:
        tuple: Tupla contendo as coordenadas e as cores das faces do prisma triangular.
    """
    # Define as coordenadas dos vértices do prisma triangular
    vertices = np.array(
        [
            [0.0, -0.5, 0.0],  # V0
            [0.5, -0.5, 0.5],  # V1
            [1.0, -0.5, 0.0],  # V2
            [0.5, 0.5, 0.5],   # V3
            [0.5, 0.5, -0.5],  # V4
            [0.0, 0.5, 0.0]    # V5
        ]
    )

    # Define as coordenadas das faces do prisma triangular
    faces = [
        # Base
        [0, 1, 2, self.cor_face_1_r, self.cor_face_1_g, self.cor_face_1_b],
        # Lateral 1
        [0, 1, 3, self.cor_face_2_r, self.cor_face_2_g, self.cor_face_2_b],
        [1, 2, 3, self.cor_face_3_r, self.cor_face_3_g, self.cor_face_3_b],
        # Lateral 2
        [0, 2, 4, self.cor_face_4_r, self.cor_face_4_g, self.cor_face_4_b],
        [2, 3, 4, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
        # Topo
        [3, 4, 5, self.cor_face_6_r, self.cor_face_6_g, self.cor_face_6_b]
    ]
    self.figura = "prisma_triangular"
    return (vertices, faces)
