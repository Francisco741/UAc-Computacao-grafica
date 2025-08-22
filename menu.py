"""
    Feito por: Franscico Arruda, João Machado e Miguel Pacheco
"""
# Import da biblioteca Tkinter
import tkinter as tk

# Import da função colorchooser da biblioteca Tkinter
from tkinter import colorchooser

# Import da função messagebox da biblioteca Tkinter
from tkinter import messagebox

# Import do módulo app
import app


# Criar a classe do menu principal
class MainMenu:
    """Classe responsável por criar e gerenciar o menu principal da aplicação."""

    # Inicializa a classe MainMenu
    def __init__(self, master):
        """
        Inicializa a classe MainMenu.

        Args:
            master: Instância da janela principal.
        """
        self.master = master
        # Título da janela principal
        self.master.title("Projeto 2: Renderização")
        # Tamanho da janela principal como "750x550"
        self.master.geometry("750x550")

        # Criar frame para os botões
        self.frame = tk.Frame(self.master, bg="white")
        # Compacta a frame para preencher todo o espaço disponível
        self.frame.pack(fill="both", expand=True)

        # Define a cor de background padrão
        self.cor_background = "white"
        # Define o estado inicial do modo fullscreen
        self.fullscreen = 0

        # Botão "Começar"
        self.button_start = tk.Button(
            self.frame,
            text="Começar",
            font=("Arial", 18),
            width=25,
            height=2,
            command=self.iniciar_app,
        )
        # Posicionar o botão no centro verticalmente em relação à frame
        self.button_start.place(relx=0.5, rely=0.2, anchor="center")
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        self.button_start.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        self.button_start.bind("<Leave>", self.desmarcar_botao)

        # Botão "Cor Background"
        self.button_background = tk.Button(
            self.frame,
            text="Cor Background",
            font=("Arial", 18),
            width=22,
            height=2,
            command=self.open_color_window,
        )
        # Posicionar o botão no centro verticalmente em relação à frame
        self.button_background.place(relx=0.5, rely=0.4, anchor="center")
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        self.button_background.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        self.button_background.bind("<Leave>", self.desmarcar_botao)

        # Botão "FullScreen / Modo Janela"
        self.button_fullscreen = tk.Button(
            self.frame,
            text="FullScreen / Modo Janela",
            font=("Arial", 18),
            width=22,
            height=2,
            command=self.toggle_fullscreen,
        )
        # Posicionar o botão no centro verticalmente em relação à frame
        self.button_fullscreen.place(relx=0.5, rely=0.6, anchor="center")
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        self.button_fullscreen.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        self.button_fullscreen.bind("<Leave>", self.desmarcar_botao)

        # Botão "Sair"
        self.button_exit = tk.Button(
            self.frame,
            text="Sair",
            font=("Arial", 18),
            width=15,
            height=2,
            command=lambda: self.sair(),
        )
        # Posicionar o botão no centro verticalmente em relação à frame
        self.button_exit.place(relx=0.5, rely=0.8, anchor="center")
        # Chamada da função para alterar o visual dos botões ao passar o cursor por cima
        self.button_exit.bind("<Enter>", self.selecionar_botao)
        # Chamada da função para reverter as alterações
        self.button_exit.bind("<Leave>", self.desmarcar_botao)

    # Função "sair" para fechar o programa com confirmação
    def sair(self):
        """
        Fecha o programa com confirmação.
        """
        # Mostrar diálogo de confirmação
        if messagebox.askyesno("Aviso", "Deseja mesmo sair do programa?"):
            # Destroir a janela principal (menu) se a confirmação for "Sim"
            self.master.destroy()

    def iniciar_app(self):
        """
        Inicia a aplicação.
        """
        # Fecha a janela principal
        self.master.destroy()
        # Chama a função iniciar do módulo app
        app.iniciar(self.cor_background, self.fullscreen)

    # Função "open_color_window" para escolher uma cor para background
    def open_color_window(self):
        """
        Abre uma janela para selecionar uma cor para o background.
        """
        # Abrir uma janela para selecionar e armazenar uma cor
        color = colorchooser.askcolor()[1]
        # Se uma cor foi selecionada
        if color:
            # Configura o fundo da frame com a cor selecionada
            self.frame.configure(bg=color)
            # Atualiza a cor de background
            self.cor_background = color

    # Função "toggle_fullscreen" para alternar entre o modo "Fullscreen" e "Modo Janela"
    def toggle_fullscreen(self):
        """
        Alterna entre o modo Fullscreen e o modo Janela.
        """
        # Alternar o atributo de fullscreen da janela principal
        self.master.attributes("-fullscreen", not self.master.attributes("-fullscreen"))
        if self.fullscreen == 0:
            self.fullscreen = 1
        else:
            self.fullscreen = 0

    # Função "selecionar_botao" para alterar o visual do botão e cursor ao passar pelos botões com o cursor
    def selecionar_botao(self, event):
        """
        Altera o visual do botão e cursor ao passar pelo botão com o cursor.
        """
        # Configura o cursor do widget para uma mão
        event.widget.config(cursor="hand2")
        # Altera a cor de fundo e o relevo do botão
        event.widget.config(bg="light blue", relief=tk.SOLID)

    # Função "desmarcar_botao" para reverter as alterações feitas pela função "selecionar_botao"
    def desmarcar_botao(self, event):
        """
        Reverte as alterações feitas pela função "selecionar_botao".
        """
        # Remove a configuração do cursor personalizado
        event.widget.config(cursor="")
        # Restaura a cor de fundo e o relevo original do botão
        event.widget.config(bg="SystemButtonFace", relief=tk.RAISED)


# Cria a janela principal
root = tk.Tk()
# Cria uma instância da classe MainMenu com a janela principal como argumento
menu = MainMenu(root)
# Inicia o loop principal da interface gráfica
root.mainloop()
