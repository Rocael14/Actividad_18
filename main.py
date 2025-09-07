import tkinter as tk
from tkinter import ttk

class ConcursoBandasApp:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Concurso de Bandas - Quetzaltenango")
        self.ventana.geometry("500x300")

        self.menu()

        tk.Label(
            self.ventana,
            text="Sistema de Inscripción y Evaluación de Bandas Escolares\nConcurso 14 de Septiembre - Quetzaltenango",
            font=("Arial", 12, "bold"),
            justify="center"
        ).pack(pady=50)

        self.ventana.mainloop()

    def menu(self):
        barra = tk.Menu(self.ventana)
        opciones = tk.Menu(barra, tearoff=0)
        opciones.add_command(label="Inscribir Banda", command=self.inscribir_banda)
        opciones.add_command(label="Registrar Evaluación", command=self.registrar_evaluacion)
        opciones.add_command(label="Listar Bandas", command=self.listar_bandas)
        opciones.add_command(label="Ver Ranking", command=self.ver_ranking)
        opciones.add_separator()
        opciones.add_command(label="Salir", command=self.ventana.quit)
        barra.add_cascade(label="Opciones", menu=opciones)
        self.ventana.config(menu=barra)

    def inscribir_banda(self):
            print("Se abrió la ventana: Inscribir Banda")
            ventana_inscribir = tk.Toplevel(self.ventana)
            ventana_inscribir.title("Inscribir Banda")
            tk.Label(ventana_inscribir, text="Nombre Banda:").pack(pady=5)
            entrada_banda = tk.Entry(ventana_inscribir).pack(pady=5)
            tk.Label(ventana_inscribir, text="Institucion:").pack(pady=5)
            entrada_institucion = tk.Entry(ventana_inscribir).pack(pady=5)
            tk.Label(ventana_inscribir, text="Categoria:").pack(pady=5)
            categorias = ["Infantil", "Juvenil", "Mayor", "Profesional"]
            combo_categoria = ttk.Combobox(ventana_inscribir, values=categorias, state="readonly")
            combo_categoria.pack(pady=5)

            tk.Button(ventana_inscribir, text="Guardar", command=lambda: print("Banda inscrita")).pack(pady=10)

    def registrar_evaluacion(self):
        print("Se abrió la ventana: Registrar Evaluación")
        vetana_registrar = tk.Toplevel(self.ventana)
        vetana_registrar.title("Registrar Evaluacion")

    def listar_bandas(self):
        print("Se abrió la ventana: Listado de Bandas")
        ventana_listar = tk.Toplevel(self.ventana)
        ventana_listar.title("Listado de Bandas")

    def ver_ranking(self):
        print("Se abrió la ventana: Ranking Final")
        ventana_ranking = tk.Toplevel(self.ventana)
        ventana_ranking.title("Ranking Final")


if __name__ == "__main__":
    ConcursoBandasApp()