# 🎨 Font Preview - Visualizador de Tipografías

Aplicación de escritorio para previsualizar texto en múltiples tipografías simultáneamente. Ideal para diseñadores gráficos, desarrolladores web y cualquier persona que necesite comparar fuentes rápidamente.

## ✨ Características

- 📝 **Preview en tiempo real** - Visualiza tu texto en 30 tipografías diferentes simultáneamente
- 🔤 **Opciones de formato** - Capitalización automática e iniciales
- 🔍 **Zoom dinámico** - Ajusta el tamaño de todas las fuentes con la rueda del mouse
- 🎯 **Interfaz intuitiva** - Diseño limpio y fácil de usar
- 💡 **Tooltip informativo** - Muestra el nombre de la fuente al pasar el cursor
- 📐 **Cuadrícula organizada** - 3 columnas x 10 filas para fácil comparación

## 🎯 Fuentes Incluidas

La aplicación previsualiza las siguientes 30 tipografías:

### Fuentes Sans-Serif
- Arial
- Berlin Sans FB
- Agency FB
- Impact
- Unispace

### Fuentes Serif
- Times New Roman
- Rockwell
- Elephant

### Fuentes Decorativas
- Ravie
- Magneto
- Forte
- WALTER
- BEST Kids
- Cartoon Fun
- Ethnocentric Rg
- VCR OSD Mono

### Fuentes Script/Cursivas
- Madina
- The California
- Darleston
- Vladimir Script
- Kaufmann BT
- Retro Signature
- Elegant DEMO
- Southland
- Kunstler Script
- Mistral
- Ink Free
- Typo Round
- Old English Text MT
- Wonder Night

## 🚀 Instalación

### Requisitos

- Python 3.8 o superior
- Tkinter (incluido con Python en la mayoría de sistemas)

### Clonar el repositorio

```bash
git clone https://github.com/EmmanuelChavezMtz/font-preview-app.git
cd font-preview-app
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

**Nota:** Tkinter generalmente viene preinstalado con Python. Si no lo tienes:

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
```

**Linux (Fedora):**
```bash
sudo dnf install python3-tkinter
```

**macOS y Windows:** Tkinter viene incluido con Python.

## 💻 Uso

### Ejecutar la aplicación

```bash
python font_preview.py
```

### Cómo usar

1. **Escribir texto**: Ingresa el texto que deseas previsualizar en el campo de entrada
2. **Ver previews**: El texto aparecerá automáticamente en todas las tipografías
3. **Opciones de formato**:
   - **Capitalización**: Convierte la primera letra de cada palabra a mayúscula (solo fuentes cursivas)
   - **Iniciales**: Elimina espacios entre palabras (excepto fuentes cursivas)
4. **Zoom**: Usa la rueda del mouse para aumentar/reducir el tamaño de las fuentes
5. **Info de fuente**: Pasa el cursor sobre cualquier preview para ver el nombre de la fuente

## 📦 Compilar a Ejecutable (Opcional)

Si deseas crear un archivo `.exe` (Windows) o ejecutable independiente:

### Instalar PyInstaller

```bash
pip install pyinstaller
```

### Compilar

```bash
pyinstaller --onefile --windowed --icon=assets/icon.ico font_preview.py
```

El ejecutable se generará en la carpeta `dist/`.

### Opciones de compilación

- `--onefile`: Crea un solo archivo ejecutable
- `--windowed`: No muestra consola (solo GUI)
- `--icon=assets/icon.ico`: Usa el ícono personalizado
- `--name "Font Preview"`: Nombre personalizado del ejecutable

## 📁 Estructura del Proyecto

```
font-preview-app/
├── font_preview.py      # Código principal de la aplicación
├── assets/
│   └── icon.ico         # Ícono de la aplicación
├── requirements.txt     # Dependencias del proyecto
└──  README.md           # Este archivo
```

## 🎨 Capturas de Pantalla

![Font Preview](screenshots/app-preview.png)

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+** - Lenguaje de programación
- **Tkinter** - Framework para GUI
- **PyInstaller** - Para compilar a ejecutable (opcional)

## 🔧 Personalización

### Agregar Nuevas Fuentes

Edita `font_preview.py` y modifica la lista `self.font_list`:

```python
self.font_list = [
    "Arial", 
    "Tu Nueva Fuente",  # Agregar aquí
    # ... más fuentes
]
```

### Ajustar Tamaños

Modifica el diccionario `self.font_sizes`:

```python
self.font_sizes = {
    "Tu Nueva Fuente": 36,  # Tamaño personalizado
    # ... más tamaños
}
```

## 🐛 Solución de Problemas

### La aplicación no inicia

**Problema**: Error al importar tkinter  
**Solución**: Instala tkinter según tu sistema operativo (ver sección Instalación)

### Algunas fuentes no se muestran

**Problema**: Fuentes no disponibles en el sistema  
**Solución**: Instala las fuentes faltantes o coméntalas en `self.font_list`

### El zoom no funciona

**Problema**: La rueda del mouse no responde  
**Solución**: Asegúrate de haber ingresado texto en el campo de entrada

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar este proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## 🌟 Agradecimientos

- Inspirado en las necesidades de diseñadores gráficos y desarrolladores web
- Gracias a la comunidad de Python por las excelentes herramientas

## 📮 Contacto

Si tienes preguntas o sugerencias, no dudes en abrir un issue en GitHub.

---

**¡Disfruta previsualizando tipografías! 🎨**