"""
    Feito por: Franscico Arruda, João Machado e Miguel Pacheco
"""
# Import da biblioteca Tkinter
import tkinter as tk

# Import da função colorchooser da biblioteca Tkinter
from tkinter import colorchooser

# Import da função messagebox da biblioteca Tkinter
from tkinter import messagebox

# Import do módulo numpy
import numpy as np

from ficheiro import Figura


class AppPoligonos:
    """Classe responsável por criar e gerenciar a aplicação de renderização de polígonos."""

    def __init__(self, root, bg_color="white", fullscreen="0"):
        """Inicializador da classe AppPoligonos.

        Args:
            root (tk.Tk): A janela principal da aplicação.
            bg_color (str, optional): Cor de fundo da aplicação. Padrão é "white".
            fullscreen (str, optional): Indica se a aplicação deve iniciar em modo de tela cheia. Padrão é "0" (modo janela).
        """
        # Configurações iniciais da janela principal
        self.root = root
        self.root.title("Projeto 2: Renderização")
        self.root.configure(bg=bg_color)

        # Configuração do modo de tela cheia
        if fullscreen == 1:
            self.root.attributes("-fullscreen", not self.root.attributes("-fullscreen"))

        # Criação do canvas para desenho dos polígonos
        self.canvas = tk.Canvas(
            self.root, width=800, height=600, bg=bg_color, border=4, relief="solid"
        )
        self.canvas.pack()

        # Configurações iniciais para renderização dos polígonos
        self.camera_position = np.array([0, 0, 5])
        self.view_vector = np.array([0, 0, -1])
        self.up_vector = np.array([0, 1, 0])
        self.figura = "cubo"
        self.scale_factor = 100
        self.cores_iniciais()
        self.vertices = np.array(self.cubo()[0])
        self.faces = self.cubo()[1]

        self.ficheiro_figura = Figura()
        
        # Ângulo inicial de rotação
        self.angle = 0

        # Desenha os eixos e inicia a rotação do cubo
        self.draw_axes()
        self.rotate_cube_y()
        self.rotate_cube_x()

        # Criação do frame para os botões
        self.frame_botoes = tk.Frame(root, width=800, height=200, bg=bg_color)
        self.frame_botoes.pack()

        # Criação dos botões
        self.botoes()

        # Associação de eventos de teclado para movimentação da câmera
        self.root.bind("<Left>", self.andar_esquerda)
        self.root.bind("<Right>", self.andar_direita)
        self.root.bind("<Up>", self.andar_cima)
        self.root.bind("<Down>", self.andar_baixo)
        #self.root.bind("<Shift>", self.zoom_in)
        #self.root.bind("<Ctrl>", self.zoom_out)
        

    def cores_iniciais(self):
        """Inicializa as cores das faces dos polígonos."""
        # Cores padrão das faces
        # Face 1
        self.cor_face_1_r = 255
        self.cor_face_1_g = 0
        self.cor_face_1_b = 0

        # Face 2
        self.cor_face_2_r = 0
        self.cor_face_2_g = 255
        self.cor_face_2_b = 0

        # Face 3
        self.cor_face_3_r = 0
        self.cor_face_3_g = 0
        self.cor_face_3_b = 255

        # Face 4
        self.cor_face_4_r = 255
        self.cor_face_4_g = 255
        self.cor_face_4_b = 0

        # Face 5
        self.cor_face_5_r = 255
        self.cor_face_5_g = 0
        self.cor_face_5_b = 255

        # Face 6
        self.cor_face_6_r = 0
        self.cor_face_6_g = 255
        self.cor_face_6_b = 255

        # Verifica qual é a figura para dar 'reset' das cores
        if self.figura == "cubo":
            self.faces = self.cubo()[1]
        elif self.figura == "paralelepipedo":
            self.faces = self.paralelepipedo()[1]
        elif self.figura == "casa":
            self.faces = self.casa()[1]
        elif self.figura == "ficheiro":
            self.faces = self.ficheiro()[1]

    def botoes(self):
        """Cria e configura os botões da interface."""
        # Botão para renderizar um cubo
        botao_cubo = tk.Button(
            self.frame_botoes,
            text="Cubo",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.mostrar_cubo,
        )
        botao_cubo.grid(column=0, row=0, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_cubo.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_cubo.bind("<Leave>", self.desmarcar_botao)

        # Botão para renderizar um paralelepipedo
        botao_paralelepipedo = tk.Button(
            self.frame_botoes,
            text="Paralelepípedo",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.mostrar_paralelepipedo,
        )
        botao_paralelepipedo.grid(column=1, row=0, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_paralelepipedo.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_paralelepipedo.bind("<Leave>", self.desmarcar_botao)

        # Botão para renderizar uma casa
        botao_casa = tk.Button(
            self.frame_botoes,
            text="Casa",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.mostrar_casa,
        )
        botao_casa.grid(column=2, row=0, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_casa.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_casa.bind("<Leave>", self.desmarcar_botao)

        # Botão para renderizar uma figura do ficheiro
        botao_ficheiro = tk.Button(
            self.frame_botoes,
            text="Figura ficheiro",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.mostrar_ficheiro,
            )
        botao_ficheiro.grid(column=3, row=0, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_cubo.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_ficheiro.bind("<Leave>", self.desmarcar_botao)

        # Botão para alterar a cor de uma das faces do poligono
        botao_face1 = tk.Button(
            self.frame_botoes,
            text="Face 1",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cor_face_1,
        )
        botao_face1.grid(column=0, row=1, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_face1.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_face1.bind("<Leave>", self.desmarcar_botao)

        # Botão para alterar a cor de uma das faces do poligono
        botao_face2 = tk.Button(
            self.frame_botoes,
            text="Face 2",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cor_face_2,
        )
        botao_face2.grid(column=1, row=1, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_face2.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_face2.bind("<Leave>", self.desmarcar_botao)

        # Botão para alterar a cor de uma das faces do poligono
        botao_face3 = tk.Button(
            self.frame_botoes,
            text="Face 3",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cor_face_3,
        )
        botao_face3.grid(column=2, row=1, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_face3.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_face3.bind("<Leave>", self.desmarcar_botao)

        # Botão para alterar a cor de uma das faces do poligono
        botao_face4 = tk.Button(
            self.frame_botoes,
            text="Face 4",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cor_face_4,
        )
        botao_face4.grid(column=3, row=1, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_face4.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_face4.bind("<Leave>", self.desmarcar_botao)

        # Botão para alterar a cor de uma das faces do poligono
        botao_face5 = tk.Button(
            self.frame_botoes,
            text="Face 5",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cor_face_5,
        )
        botao_face5.grid(column=4, row=1, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_face5.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_face5.bind("<Leave>", self.desmarcar_botao)

        # Botão para alterar a cor de uma das faces do poligono
        botao_face6 = tk.Button(
            self.frame_botoes,
            text="Face 6",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cor_face_6,
        )
        botao_face6.grid(column=5, row=1, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_face6.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_face6.bind("<Leave>", self.desmarcar_botao)

        # Botão para obter ajuda sobre os controlos dos polígnos
        botao_ajuda = tk.Button(
            self.frame_botoes,
            text="Controlos",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.info_controlos,
        )
        botao_ajuda.grid(column=0, row=2, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_ajuda.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_ajuda.bind("<Leave>", self.desmarcar_botao)

        # Botão para alternar entre o modo "Fullscreen" e "Modo Janela"
        botao_fullscreen = tk.Button(
            self.frame_botoes,
            text="FullScreen",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.fullscreen,
        )
        botao_fullscreen.grid(column=1, row=2, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_fullscreen.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_fullscreen.bind("<Leave>", self.desmarcar_botao)

        # Botão para alternar a cor de fundo
        botao_cor_background = tk.Button(
            self.frame_botoes,
            text="Cor background",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.open_color_window,
        )
        botao_cor_background.grid(column=2, row=2, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_cor_background.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_cor_background.bind("<Leave>", self.desmarcar_botao)

        # Botão para reverter as alterações de cores efetuados nos poligonos
        botao_limpar_cores = tk.Button(
            self.frame_botoes,
            text="Limpar cores",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.cores_iniciais,
        )
        botao_limpar_cores.grid(column=3, row=2, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_limpar_cores.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_limpar_cores.bind("<Leave>", self.desmarcar_botao)

        # Botão para sair do programa
        botao_sair = tk.Button(
            self.frame_botoes,
            text="Sair",
            font=("Arial", 15),
            width=15,
            height=1,
            command=self.sair,
        )
        botao_sair.grid(column=4, row=2, padx=10, pady=10)
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        botao_sair.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        botao_sair.bind("<Leave>", self.desmarcar_botao)

    def project_vertex(self, vertex):
        """Projeta um vértice no espaço 3D para o espaço 2D.

        Args:
            vertex (numpy.array): Coordenadas do vértice no espaço 3D.

        Returns:
            numpy.array: Coordenadas do vértice no espaço 2D.
        """
        # Normaliza os vetores de visualização e cima
        view_norm = self.view_vector / np.linalg.norm(self.view_vector)
        up_norm = self.up_vector / np.linalg.norm(self.up_vector)

        # Calcula o vetor lateral como o produto vetorial dos vetores de visualização e cima
        side_vector = np.cross(view_norm, up_norm)

        # Cria a matriz de projeção com os vetores laterais, de cima e de visualização
        projection_matrix = np.array(
            [
                [side_vector[0], up_norm[0], view_norm[0]],
                [side_vector[1], up_norm[1], view_norm[1]],
                [side_vector[2], up_norm[2], view_norm[2]],
            ]
        )

        # Calcula a posição relativa do vértice em relação à posição da câmera
        relative_position = vertex - self.camera_position

        # Aplica a matriz de projeção ao vetor relativo para obter a projeção 2D
        projected_vertex = np.dot(projection_matrix, relative_position)

        # Fator de escala para ajustar o tamanho da projeção
        projected_vertex *= self.scale_factor

        # Retorna as coordenadas do vértice projetado, ajustando para o centro do canvas
        return np.array([projected_vertex[0] + 400, 300 - projected_vertex[1]])

    def draw_cube_projection(self):
        """Desenha a projeção do cubo no canvas."""
        # Projeta todos os vértices do cubo para o espaço 2D
        projected_vertices = np.array(
            [self.project_vertex(vertex) for vertex in self.vertices]
        )

        # Itera sobre as faces do cubo
        for face in self.faces:
            # Calcula dois vetores que formam a face para obter a sua normal
            v1 = projected_vertices[face[1]] - projected_vertices[face[0]]
            v2 = projected_vertices[face[2]] - projected_vertices[face[1]]
            normal = np.cross(v1, v2)  # Calcula a normal da face

            # Calcula o produto escalar entre a normal da face e o vetor de visualização da câmara
            dot_product = np.dot(normal, self.view_vector)

            # Verifica se a face está voltada para a câmara
            if np.all(dot_product <= 0):
                continue  # Ignora a face se estiver voltada para longe da câmara

            # Coleta as coordenadas dos vértices da face projetados
            face_coords = [
                (
                    projected_vertices[vertex_index][0],
                    projected_vertices[vertex_index][1],
                )
                for vertex_index in face[:-3]
            ]

            # Coleta a cor da face
            rgb = tuple(face[-3:])

            # Desenha um polígono na tela usando as coordenadas da face e a cor coletada
            self.canvas.create_polygon(
                face_coords, fill="#%02x%02x%02x" % rgb, outline="black"
            )

    def draw_axes(self):
        """Desenha os eixos X e Y no canvas."""
        # Eixo X (vermelho)
        self.canvas.create_line(400, 300, 700, 300, fill="red", arrow=tk.LAST)
        self.canvas.create_text(700, 300, text="X", anchor=tk.NW)

        # Eixo Y (verde)
        self.canvas.create_line(400, 300, 400, 100, fill="green", arrow=tk.LAST)
        self.canvas.create_text(410, 100, text="Y", anchor=tk.NW)

    def rotate_cube_y(self):
        """Realiza a rotação do cubo em torno do eixo Y."""
        # Define o ângulo de rotação
        self.angle = 0.02

        # Define a matriz de rotação em torno do eixo y
        rotation_matrix = np.array(
            [
                [np.cos(self.angle), 0, np.sin(self.angle)],
                [0, 1, 0],
                [-np.sin(self.angle), 0, np.cos(self.angle)],
            ]
        )

        # Aplica a rotação a cada vértice do cubo
        self.vertices = np.dot(self.vertices, rotation_matrix)

        # Limpa o canvas
        self.canvas.delete("all")

        # Desenha os eixos e o cubo com as novas coordenadas
        self.draw_axes()
        self.draw_cube_projection()

        # Chama recursivamente a função após um intervalo de tempo
        self.root.after(10, self.rotate_cube_y)

    def rotate_cube_x(self):
        """Realiza a rotação do cubo em torno do eixo Y."""
        # Define o ângulo de rotação
        self.angle = 0.02

        # Define a matriz de rotação em torno do eixo x
        rotation_matrix = np.array(
            [
                [1, 0, 0],
                [0, np.cos(self.angle), -np.sin(self.angle)],
                [0, np.sin(self.angle), np.cos(self.angle)],
            ]
        )

        # Aplica a rotação a cada vértice do cubo
        self.vertices = np.dot(self.vertices, rotation_matrix)

        # Limpa o canvas
        self.canvas.delete("all")

        # Desenha os eixos e o cubo com as novas coordenadas
        self.draw_axes()
        self.draw_cube_projection()

        # Chama recursivamente a função após um intervalo de tempo
        self.root.after(10, self.rotate_cube_x)

    def cubo(self):
        """Define as coordenadas e cores dos vértices para representar um cubo.

        Returns:
            tuple: Tupla contendo as coordenadas e as cores das faces do cubo.
        """
        # Define as coordenadas dos vértices do cubo
        vertices = np.array(
            [
                [-0.5, -0.5, -0.5],
                [0.5, -0.5, -0.5],
                [0.5, 0.5, -0.5],
                [-0.5, 0.5, -0.5],
                [-0.5, -0.5, 0.5],
                [0.5, -0.5, 0.5],
                [0.5, 0.5, 0.5],
                [-0.5, 0.5, 0.5],
            ]
        )

        # Define as coordenadas das faces do cubo
        faces = [
            [0, 1, 2, 3, self.cor_face_1_r, self.cor_face_1_g, self.cor_face_1_b],
            [1, 5, 6, 2, self.cor_face_2_r, self.cor_face_2_g, self.cor_face_2_b],
            [5, 4, 7, 6, self.cor_face_3_r, self.cor_face_3_g, self.cor_face_3_b],
            [4, 0, 3, 7, self.cor_face_4_r, self.cor_face_4_g, self.cor_face_4_b],
            [3, 2, 6, 7, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
            [0, 4, 5, 1, self.cor_face_6_r, self.cor_face_6_g, self.cor_face_6_b],
        ]
        self.figura = "cubo"
        return (vertices, faces)

    def paralelepipedo(self):
        """Define as coordenadas e cores dos vértices para representar um paralelepípedo.

        Returns:
            tuple: Tupla contendo as coordenadas e as cores das faces do paralelepípedo.
        """
        # Define as coordenadas dos vértices do paralelepípedo
        vertices = np.array(
            [
                [-0.5, -1, -0.5],
                [0.5, -1, -0.5],
                [0.5, 1, -0.5],
                [-0.5, 1, -0.5],
                [-0.5, -1, 0.5],
                [0.5, -1, 0.5],
                [0.5, 1, 0.5],
                [-0.5, 1, 0.5],
            ]
        )

        # Define as coordenadas das faces do paralelepípedo
        faces = [
            [0, 1, 2, 3, self.cor_face_1_r, self.cor_face_1_g, self.cor_face_1_b],
            [1, 5, 6, 2, self.cor_face_2_r, self.cor_face_2_g, self.cor_face_2_b],
            [5, 4, 7, 6, self.cor_face_3_r, self.cor_face_3_g, self.cor_face_3_b],
            [4, 0, 3, 7, self.cor_face_4_r, self.cor_face_4_g, self.cor_face_4_b],
            [3, 2, 6, 7, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
            [0, 4, 5, 1, self.cor_face_6_r, self.cor_face_6_g, self.cor_face_6_b],
        ]
        self.figura = "paralelepipedo"
        return (vertices, faces)

    def casa(self):
        """Define as coordenadas e cores dos vértices para representar uma casa.

        Returns:
            tuple: Tupla contendo as coordenadas e as cores das faces da casa.
        """
        # Define as coordenadas dos vértices da casa
        vertices = np.array(
            [
                [-0.5, -0.5, -0.5],
                [0.5, -0.5, -0.5],
                [0.5, 0.5, -0.5],
                [-0.5, 0.5, -0.5],
                [-0.5, -0.5, 0.5],
                [0.5, -0.5, 0.5],
                [0.5, 0.5, 0.5],
                [-0.5, 0.5, 0.5],
                [0, 1, 0],
            ]
        )

        # Define as coordenadas das faces da casa
        faces = [
            [0, 1, 2, 3, self.cor_face_1_r, self.cor_face_1_g, self.cor_face_1_b],
            [1, 5, 6, 2, self.cor_face_2_r, self.cor_face_2_g, self.cor_face_2_b],
            [5, 4, 7, 6, self.cor_face_3_r, self.cor_face_3_g, self.cor_face_3_b],
            [4, 0, 3, 7, self.cor_face_4_r, self.cor_face_4_g, self.cor_face_4_b],
            [3, 2, 6, 7, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
            [0, 4, 5, 1, self.cor_face_6_r, self.cor_face_6_g, self.cor_face_6_b],
            [3, 2, 8, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
            [2, 6, 8, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
            [6, 7, 8, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
            [7, 3, 8, self.cor_face_5_r, self.cor_face_5_g, self.cor_face_5_b],
        ]
        self.figura = "casa"
        return (vertices, faces)
    
    def ficheiro(self):
        """Define as coordenadas e cores dos vértices para representar uma figura do ficheiro.

        Returns:
            tuple: Tupla contendo as coordenadas e as cores das faces da figura do ficheiro.
        """
        # Define as coordenadas dos vértices da figura do ficheiro
        num_vertices = self.ficheiro_figura.vertices.__len__()

        # Define as coordenadas das faces da figura do ficheiro
        faces = []
        num_faces = 0
        for f in self.ficheiro_figura.faces:
            if num_faces == 0:
                f.append(self.cor_face_1_r)
                f.append(self.cor_face_1_g)
                f.append(self.cor_face_1_b)
            elif num_faces == 1:
                f.append(self.cor_face_2_r)
                f.append(self.cor_face_2_g)
                f.append(self.cor_face_2_b)
            elif num_faces == 2:
                f.append(self.cor_face_3_r)
                f.append(self.cor_face_3_g)
                f.append(self.cor_face_3_b)
            elif num_faces == 3:
                f.append(self.cor_face_4_r)
                f.append(self.cor_face_4_g)
                f.append(self.cor_face_4_b)
            elif num_faces == 4:
                f.append(self.cor_face_5_r)
                f.append(self.cor_face_5_g)
                f.append(self.cor_face_5_b)
            elif num_faces == 5:
                f.append(self.cor_face_6_r)
                f.append(self.cor_face_6_g)
                f.append(self.cor_face_6_b)
            num_faces += 1
        self.figura = "ficheiro"
        return (self.ficheiro_figura.vertices, faces)

    def mostrar_cubo(self):
        """Exibe a representação de um cubo no canvas."""
        # Limpa o canvas
        self.canvas.delete("all")
        # Atualiza as coordenadas dos vértices e das faces
        self.vertices = np.array(self.cubo()[0])
        self.faces = self.cubo()[1]

    def mostrar_paralelepipedo(self):
        """Exibe a representação de um paralelepipedo no canvas."""
        # Limpa o canvas
        self.canvas.delete("all")
        # Atualiza as coordenadas dos vértices e das faces
        self.vertices = np.array(self.paralelepipedo()[0])
        self.faces = self.paralelepipedo()[1]

    def mostrar_casa(self):
        """Exibe a representação de uma casa no canvas."""
        # Limpa o canvas
        self.canvas.delete("all")
        # Atualiza as coordenadas dos vértices e das faces
        self.vertices = np.array(self.casa()[0])
        self.faces = self.casa()[1]

    def mostrar_ficheiro(self):
        """Exibe a representação de uma figura no canvas."""
        # Limpa o canvas
        self.canvas.delete("all")
        # Atualiza as coordenadas dos vértices e das faces
        self.vertices = np.array(self.ficheiro()[0])
        self.faces = self.ficheiro()[1]

    def selecionar_botao(self, event):
        """Função "selecionar_botao" para alterar o visual do botão e cursor ao passar pelos botões com o cursor"""
        # Configura o cursor do widget para uma mão
        event.widget.config(cursor="hand2")
        # Altera a cor de fundo e o relevo do botão
        event.widget.config(bg="light blue", relief=tk.SOLID)

    def desmarcar_botao(self, event):
        """Função "desmarcar_botao" para reverter as alterações feitas pela função "selecionar_botao"""
        # Remove a configuração do cursor personalizado
        event.widget.config(cursor="")
        # Restaura a cor de fundo e o relevo original do botão
        event.widget.config(bg="SystemButtonFace", relief=tk.RAISED)

    def fullscreen(self):
        """
        Alterna entre o modo Fullscreen e o modo Janela.
        """
        # Alternar o atributo de fullscreen da janela principal
        self.root.attributes("-fullscreen", not self.root.attributes("-fullscreen"))

    def sair(self):
        """Função "sair" para fechar o programa com confirmação"""
        # Mostrar diálogo de confirmação
        if messagebox.askyesno("Aviso", "Deseja mesmo sair do programa?"):
            # Destroir a janela principal (menu) se a confirmação for "Sim"
            self.root.destroy()

    def info_controlos(self):
        """Função que mostra uma mensagem sobre os controlos dos polígonos"""
        messagebox.showinfo(
            "Ajuda",
            "CONTROLOS:\n  • Mover para cima: ↑ \n  • Mover para baixo: ↓ \n  • Mover para a esquerda: ← \n  • Mover para a direita: → ",
        )

    def open_color_window(self):
        """Função "open_color_window" para escolher uma cor para background"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[1]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.root.configure(bg=color)
            self.canvas.configure(bg=color)
            self.frame_botoes.configure(bg=color)
            self.cor_background = color

    def andar_esquerda(self, botao):
        """Função para mover o polígono para a esquerda"""
        self.camera_position[0] += 1

    def andar_direita(self, botao):
        """Função para mover o polígono para a direita"""
        self.camera_position[0] -= 1

    def andar_cima(self, botao):
        """Função para mover o polígono para cima"""
        self.camera_position[1] -= 1

    def andar_baixo(self, botao):
        """Função para mover o polígono para baixo"""
        self.camera_position[1] += 1

    def cor_face_1(self):
        """Função para alterar a cor da face do polígono"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[0]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.cor_face_1_r = color[0]
            self.cor_face_1_g = color[1]
            self.cor_face_1_b = color[2]
            if self.figura == "cubo":
                self.faces = self.cubo()[1]
            elif self.figura == "paralelepipedo":
                self.faces = self.paralelepipedo()[1]
            elif self.figura == "casa":
                self.faces = self.casa()[1]
            elif self.figura == "ficheiro":
                self.faces = self.ficheiro()[1]

    def cor_face_2(self):
        """Função para alterar a cor da face do polígono"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[0]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.cor_face_2_r = color[0]
            self.cor_face_2_g = color[1]
            self.cor_face_2_b = color[2]
            if self.figura == "cubo":
                self.faces = self.cubo()[1]
            elif self.figura == "paralelepipedo":
                self.faces = self.paralelepipedo()[1]
            elif self.figura == "casa":
                self.faces = self.casa()[1]
            elif self.figura == "ficheiro":
                self.faces = self.ficheiro()[1]

    def cor_face_3(self):
        """Função para alterar a cor da face do polígono"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[0]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.cor_face_3_r = color[0]
            self.cor_face_3_g = color[1]
            self.cor_face_3_b = color[2]
            if self.figura == "cubo":
                self.faces = self.cubo()[1]
            elif self.figura == "paralelepipedo":
                self.faces = self.paralelepipedo()[1]
            elif self.figura == "casa":
                self.faces = self.casa()[1]
            elif self.figura == "ficheiro":
                self.faces = self.ficheiro()[1]

    def cor_face_4(self):
        """Função para alterar a cor da face do polígono"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[0]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.cor_face_4_r = color[0]
            self.cor_face_4_g = color[1]
            self.cor_face_4_b = color[2]
            if self.figura == "cubo":
                self.faces = self.cubo()[1]
            elif self.figura == "paralelepipedo":
                self.faces = self.paralelepipedo()[1]
            elif self.figura == "casa":
                self.faces = self.casa()[1]
            elif self.figura == "ficheiro":
                self.faces = self.ficheiro()[1]

    def cor_face_5(self):
        """Função para alterar a cor da face do polígono"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[0]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.cor_face_5_r = color[0]
            self.cor_face_5_g = color[1]
            self.cor_face_5_b = color[2]
            if self.figura == "cubo":
                self.faces = self.cubo()[1]
            elif self.figura == "paralelepipedo":
                self.faces = self.paralelepipedo()[1]
            elif self.figura == "casa":
                self.faces = self.casa()[1]
            elif self.figura == "ficheiro":
                self.faces = self.ficheiro()[1]

    def cor_face_6(self):
        """Função para alterar a cor da face do polígono"""
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[0]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.cor_face_6_r = color[0]
            self.cor_face_6_g = color[1]
            self.cor_face_6_b = color[2]
            if self.figura == "cubo":
                self.faces = self.cubo()[1]
            elif self.figura == "paralelepipedo":
                self.faces = self.paralelepipedo()[1]
            elif self.figura == "casa":
                self.faces = self.casa()[1]
            elif self.figura == "ficheiro":
                self.faces = self.ficheiro()[1]


def iniciar(cor="white", fullscreen="0"):
    """Função principal para iniciar a aplicação.

    Args:
        cor (str, optional): Cor de fundo da aplicação. Padrão é "white".
        fullscreen (str, optional): Indica se a aplicação deve iniciar em modo de tela cheia. Padrão é "0" (modo janela).
    """
    # Criação da janela principal e instância da classe AppPoligonos
    root = tk.Tk()
    app = AppPoligonos(root, cor, fullscreen)
    root.mainloop()
