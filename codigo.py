import tkinter as tk
from tkinter import ttk, messagebox


class AplicacionDESIN:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Prácticas - DESIN (2º DAW)")
        self.root.geometry("680x450")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f6f9")

        self._crear_estilos()
        self._crear_widgets()

    def _crear_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TLabel", background="#f4f6f9", font=("Segoe UI", 10))
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 14, "bold"), foreground="#1e293b")
        estilo.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _crear_widgets(self):
        # Cabecera
        frame_top = tk.Frame(self.root, bg="#f4f6f9", pady=15)
        frame_top.pack(fill="x", padx=20)
        ttk.Label(frame_top, text="Panel de Control - Desarrollo de Interfaces", style="Titulo.TLabel").pack(anchor="w")

        # Formulario de entrada
        frame_form = tk.LabelFrame(
            self.root, text=" Nueva Actividad ", bg="#f4f6f9", font=("Segoe UI", 10, "bold"), padx=15, pady=10
        )
        frame_form.pack(fill="x", padx=20, pady=5)

        ttk.Label(frame_form, text="Nombre de la práctica:").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_nombre = ttk.Entry(frame_form, width=32)
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=5)

        ttk.Label(frame_form, text="Tecnología:").grid(row=0, column=2, sticky="w", pady=5)
        self.combo_tec = ttk.Combobox(
            frame_form, values=["Python / Tkinter", "PySide6 / PyQt", "HTML / CSS / JS", "C# / WPF"], state="readonly", width=18
        )
        self.combo_tec.current(0)
        self.combo_tec.grid(row=0, column=3, padx=10, pady=5)

        ttk.Label(frame_form, text="Estado:").grid(row=1, column=0, sticky="w", pady=5)
        self.combo_estado = ttk.Combobox(
            frame_form, values=["Pendiente", "En progreso", "Completada"], state="readonly", width=29
        )
        self.combo_estado.current(0)
        self.combo_estado.grid(row=1, column=1, padx=10, pady=5)

        # Botones de acción
        frame_botones = tk.Frame(self.root, bg="#f4f6f9", pady=10)
        frame_botones.pack(fill="x", padx=20)

        ttk.Button(frame_botones, text="Añadir Práctica", command=self.anadir_practica).pack(side="left", padx=(0, 10))
        ttk.Button(frame_botones, text="Eliminar Seleccionada", command=self.eliminar_practica).pack(side="left", padx=(0, 10))
        ttk.Button(frame_botones, text="Limpiar Campos", command=self.limpiar_campos).pack(side="left")

        # Tabla de registros
        frame_tabla = tk.Frame(self.root, bg="#f4f6f9")
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        columnas = ("nombre", "tecnologia", "estado")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=8)
        self.tabla.heading("nombre", text="Nombre de la Práctica")
        self.tabla.heading("tecnologia", text="Tecnología")
        self.tabla.heading("estado", text="Estado")

        self.tabla.column("nombre", width=300)
        self.tabla.column("tecnologia", width=180, anchor="center")
        self.tabla.column("estado", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)

        self.tabla.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def anadir_practica(self):
        nombre = self.entry_nombre.get().strip()
        tecnologia = self.combo_tec.get()
        estado = self.combo_estado.get()

        if not nombre:
            messagebox.showwarning("Campo vacío", "Por favor, escribe el nombre de la práctica.")
            return

        self.tabla.insert("", "end", values=(nombre, tecnologia, estado))
        self.limpiar_campos()

    def eliminar_practica(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showinfo("Sin selección", "Selecciona una fila de la tabla para eliminarla.")
            return
        for item in seleccion:
            self.tabla.delete(item)

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.combo_tec.current(0)
        self.combo_estado.current(0)
        self.entry_nombre.focus()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AplicacionDESIN(ventana)
    ventana.mainloop()