"""
Font Preview Application
========================

Aplicación de escritorio para previsualizar texto en diferentes tipografías.
Permite visualizar múltiples fuentes simultáneamente con opciones de 
capitalización e iniciales.

Autor: Emmanuel Chavez
Fecha: 2025
"""

import tkinter as tk
from tkinter import font as tkfont

class FontPreviewApp:
    """Clase principal de la aplicación Font Preview."""
    
    def __init__(self, master):
        """Inicializa la aplicación."""
        self.master = master
        master.title("Font Preview")
        master.configure(bg="white")
        master.state('zoomed')

        # Contenedor principal
        self.container = tk.Frame(master, bg="white")
        self.container.pack(padx=20, pady=20)

        # Etiqueta de instrucción
        self.label = tk.Label(self.container, text="Ingrese el texto:", 
                             font=("Helvetica", 16), bg="white")
        self.label.pack(pady=(0, 0))  

        # Campo de entrada de texto
        self.entry = tk.Entry(self.container, width=50, 
                             font=("Helvetica", 14), bg="white")
        self.entry.pack(pady=(0, 0))

        # Frame para opciones
        self.options_frame = tk.Frame(self.container, bg="white")
        self.options_frame.pack(pady=(0, 0))

        # Checkbox: Capitalización
        self.capitalizacion_var = tk.BooleanVar()
        self.capitalizacion_checkbox = tk.Checkbutton(
            self.options_frame, text="Capitalización", 
            variable=self.capitalizacion_var, 
            command=self.update_preview, bg="white"
        )
        self.capitalizacion_checkbox.pack(side=tk.LEFT, padx=(0, 20))

        # Checkbox: Iniciales
        self.iniciales_var = tk.BooleanVar()
        self.iniciales_checkbox = tk.Checkbutton(
            self.options_frame, text="Iniciales", 
            variable=self.iniciales_var, 
            command=self.update_preview, bg="white"
        )
        self.iniciales_checkbox.pack(side=tk.LEFT)

        # Lista de tipografías
        self.font_list = [
            "Arial", "Berlin Sans FB", "Elephant", "Times New Roman", 
            "Agency FB", "Impact", "Rockwell", "Unispace", "Typo Round", 
            "Ink Free", "Madina", "The California", "Darleston", 
            "Vladimir Script", "Kaufmann BT", "Retro Signature", 
            "Elegant DEMO", "Southland", "Kunstler Script", "Mistral", 
            "VCR OSD Mono", "Magneto", "Forte", "Ethnocentric Rg", 
            "WALTER", "BEST Kids", "Ravie", "Old English Text MT", 
            "Cartoon Fun", "Wonder Night"
        ]

        # Tamaños personalizados por tipografía
        self.font_sizes = {
            "default": 32,
            "Agency FB": 38,
            "Unispace": 28,
            "Madina": 48,
            "The California": 50,
            "Darleston": 48,
            "Vladimir Script": 40,
            "Kaufmann BT": 40,
            "Retro Signature": 54,
            "Elegant DEMO": 36,
            "Southland": 60,
            "Kunstler Script": 50,
            "Mistral": 44, 
            "Ravie": 28,
            "Ethnocentric Rg": 26,
            "Old English Text MT": 38,
            "Cartoon Fun": 26,
            "Wonder Night": 42, 
            "Forte": 38,
            "BEST Kids": 38,
            "WALTER": 28
        }

        # Contenedor para la cuadrícula
        self.grid_container = tk.Frame(self.container, bg="white")
        self.grid_container.pack(pady=(10, 0))  

        self.preview_labels = []

        # Crear cuadrícula de fuentes
        for i, font_name in enumerate(self.font_list):
            row = i % 10
            col = i // 10
            font_size = self.font_sizes.get(font_name, 32)  

            # Número de fuente
            label_index = tk.Label(self.grid_container, text=f"{i+1}.", 
                                  font=("Helvetica", 24), bg="white")
            label_index.grid(row=row, column=col*3, sticky="nsew", padx=(0, 10))  

            # Nombre de la fuente
            label_text = tk.Label(self.grid_container, text=font_name, 
                                 font=(font_name, font_size), bg="white")
            label_text.grid(row=row, column=col*3 + 1, sticky="nsew")

            # Preview del texto
            label_preview = tk.Label(self.grid_container, text="", 
                                    font=(font_name, font_size), bg="white")
            label_preview.grid(row=row, column=col*3 + 2, sticky="nsew", padx=(0, 80))  
                
            self.preview_labels.append((label_text, label_preview, font_name))

            # Eventos de hover
            label_preview.bind("<Enter>", 
                             lambda event, name=font_name: self.show_font_name_window(name))
            label_preview.bind("<Leave>", self.hide_font_name_window)

        # Actualizar al escribir
        self.entry.bind("<KeyRelease>", self.update_preview)

        # Ventana flotante para nombre de fuente
        self.font_name_window = tk.Toplevel(master)
        self.font_name_window.withdraw()  
        self.font_name_label = tk.Label(self.font_name_window, 
                                       font=("Helvetica", 14), bg="white")
        self.font_name_label.pack()

        # Rastrear cursor
        self.master.bind("<Motion>", self.track_cursor)

        self.text_modified = False

    def update_preview(self, *args):
        """Actualiza la previsualización de todas las fuentes."""
        text = self.entry.get()
        if text:
            self.text_modified = True
        else:
            self.text_modified = False

        for label_text, label_preview, font_name in self.preview_labels:
            modified_text = text
            
            # Aplicar formato de iniciales
            if self.iniciales_var.get():
                if font_name not in ["Madina", "The California", "Darleston", 
                                    "Vladimir Script", "Kaufmann BT",
                                    "Retro Signature", "Elegant DEMO", 
                                    "Southland", "Kunstler Script"]:
                    modified_text = modified_text.replace(" ", "")
            else:
                modified_text = text

            # Aplicar capitalización
            if self.capitalizacion_var.get():
                if font_name in ["Madina", "The California", "Darleston", 
                                "Vladimir Script", "Kaufmann BT",
                                "Retro Signature", "Elegant DEMO", 
                                "Southland", "Kunstler Script"]:
                    modified_text = " ".join(word.capitalize() 
                                           for word in modified_text.split())
            
            label_preview.config(text=modified_text)
            label_text.config(text="") if text else label_text.config(text=font_name)

    def show_font_name_window(self, font_name):
        """Muestra ventana flotante con nombre de fuente."""
        if self.text_modified:
            self.font_name_window.deiconify()  
            self.font_name_label.config(text=font_name)

    def hide_font_name_window(self, event):
        """Oculta ventana flotante."""
        self.font_name_window.withdraw()  

    def track_cursor(self, event):
        """Rastrea posición del cursor para ventana flotante."""
        x, y = event.x_root, event.y_root
        widget = event.widget.winfo_containing(x, y)
        if widget in [label for _, label, _ in self.preview_labels]:
            self.font_name_window.geometry(f"+{x + 20}+{y + 20}")

    def zoom(self, event):
        """Maneja el zoom con la rueda del mouse."""
        if self.text_modified:
            scale = 1.1 if event.delta > 0 else 0.9
            for label_text, label_preview, font_name in self.preview_labels:
                current_font = tkfont.Font(font=label_preview['font'])
                new_size = int(current_font.actual()['size'] * scale)
                
                # Limitar tamaño entre 10 y 100
                new_size = min(max(new_size, 10), 100)
                
                label_preview.configure(font=(font_name, new_size))


def main():
    """Función principal."""
    root = tk.Tk()
    app = FontPreviewApp(root)
    root.bind("<MouseWheel>", app.zoom)
    root.mainloop()


if __name__ == "__main__":
    main()