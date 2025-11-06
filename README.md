# integrantes

Sebastián Durán Fernández
Juan Simón Ospina
Pedro Saldarriaga


# Cursia AI - Módulos 1, 2 & 3: OCR + LLM Multi-Proveedor

Una aplicación web que combina Reconocimiento Óptico de Caracteres (OCR) con procesamiento de lenguaje natural usando múltiples proveedores de LLM.

## 🚀 Características

### **Módulo 1: El Lector de Imágenes (OCR)**
- **OCR Avanzado**: Extracción de texto de imágenes usando EasyOCR
- **Interfaz Intuitiva**: Diseño moderno con Streamlit
- **Caché Inteligente**: El modelo OCR se carga una sola vez para mejor rendimiento
- **Soporte Multiidioma**: Inglés y español
- **Filtrado de Confianza**: Solo muestra texto con alta confianza de reconocimiento

### **Módulo 2: Conexión con el Cerebro Lingüístico (GROQ API)**
- **API Ultrarrápida**: Integración con GROQ para procesamiento de texto
- **Múltiples Modelos**: Llama3, Mixtral y otros modelos de GROQ
- **Tareas Especializadas**: Resumir, traducir, analizar sentimientos, extraer entidades
- **Persistencia de Datos**: El texto extraído se mantiene entre interacciones
- **Prompts Estructurados**: Mensajes con roles system y user para mejor calidad

### **Módulo 3: Flexibilidad y Experimentación**
- **Múltiples Proveedores**: GROQ y Hugging Face con selección dinámica
- **Parámetros Ajustables**: Control de temperatura y longitud de respuesta
- **Modelos Especializados**: Diferentes modelos para diferentes tareas
- **Experimentación**: Compara resultados entre proveedores
- **Flexibilidad**: Cambia proveedores sin perder el texto extraído

## 📋 Requisitos Previos

### 1. Obtener Claves de API

#### GROQ API (Requerido para Módulo 2)
1. Visita [Groq.com](https://groq.com)
2. Crea una cuenta gratuita
3. Genera una clave de API desde el dashboard
4. **Importante**: Necesitas esta clave para usar GROQ

#### Hugging Face API (Requerido para Módulo 3)
1. Visita [HuggingFace.co](https://huggingface.co)
2. Crea una cuenta gratuita
3. Ve a Settings > Access Tokens
4. Genera un nuevo token
5. **Importante**: Necesitas este token para usar Hugging Face

### 2. Instalación de Dependencias

```bash
# Instalar dependencias de Python
pip install -r requirements.txt

# Nota: EasyOCR maneja automáticamente las dependencias de OCR
# No necesitas instalar Tesseract por separado
```

## 🛠️ Configuración

### 1. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```bash
# Copia el archivo de plantilla
cp env_template.txt .env

# Edita el archivo .env con tus claves de API
GROQ_API_KEY="tu_clave_de_groq_aqui"
HUGGINGFACE_API_KEY="tu_token_de_huggingface_aqui"
```

### 2. Ejecutar la Aplicación

En entornos Unix/macOS o si prefieres ejecutar Streamlit directamente:

```bash
streamlit run app.py
```

En Windows puedes usar el archivo por lotes `run_app.bat` que viene incluido. Esto es útil para ejecutar la aplicación desde el Explorador o PowerShell sin recordar la línea completa.

En PowerShell (desde la carpeta del proyecto):

```powershell
.\run_app.bat
# o, si prefieres ejecutar directamente:
# streamlit run app.py
```

Después de ejecutar cualquiera de los comandos anteriores, la aplicación estará disponible en `http://localhost:8501` (o en el puerto que indique el script).

## 🎯 Uso de la Aplicación

### **Módulo 1: Extracción de Texto (OCR)**

#### 1. Subir Imagen
- Haz clic en "Sube una imagen que contenga texto"
- Selecciona una imagen que contenga texto
- Formatos soportados: PNG, JPG, JPEG

#### 2. Ver Imagen Cargada
- La imagen se mostrará automáticamente en la interfaz
- Verifica que la imagen contenga texto legible

#### 3. Extraer Texto
- Haz clic en "🔍 Extraer Texto"
- La aplicación usará EasyOCR para extraer texto de la imagen
- El texto extraído aparecerá en el área de texto
- **Importante**: El texto se guarda automáticamente para el Módulo 2

### **Módulo 2 & 3: Análisis con LLM Multi-Proveedor**

#### 4. Configurar Análisis
- **Selecciona el proveedor**: GROQ o Hugging Face
- **Selecciona el modelo**: Diferentes modelos según el proveedor
- **Elige la tarea**: Resumir, traducir, analizar sentimientos, etc.
- **Ajusta parámetros**: Temperatura y longitud de respuesta
- El texto extraído se muestra automáticamente

#### 5. Parámetros Ajustables
- **Temperatura (Creatividad)**: 0.0 = determinístico, 2.0 = muy creativo
- **Máximo de Tokens**: Controla la longitud de la respuesta (50-2000)

#### 6. Analizar con IA
- Haz clic en "🤖 Analizar Texto"
- La aplicación enviará el texto al proveedor seleccionado
- Los resultados se mostrarán con formato markdown

#### 7. Tareas Disponibles
- **Resumir en 3 puntos clave**: Crea un resumen estructurado
- **Identificar entidades principales**: Extrae personas, lugares, fechas
- **Traducir al inglés**: Traducción natural y fluida
- **Analizar sentimiento**: Determina si es positivo, negativo o neutral
- **Extraer palabras clave**: Identifica términos importantes
- **Explicar en términos simples**: Simplifica el contenido

#### 8. Experimentación
- **Compara proveedores**: Usa el mismo texto con GROQ y Hugging Face
- **Ajusta parámetros**: Ve cómo cambian los resultados
- **Prueba diferentes modelos**: Cada proveedor tiene modelos especializados

## ⚙️ Características Técnicas

### **Módulo 1: OCR**
- **Caché de Modelo**: El modelo OCR se carga una sola vez usando `@st.cache_resource`
- **Filtrado de Confianza**: Solo muestra texto con confianza > 0.5
- **Soporte Multiidioma**: Inglés y español automáticamente

### **Módulo 2: GROQ Integration**
- **Persistencia de Estado**: `st.session_state` mantiene el texto extraído
- **Prompts Estructurados**: Roles system y user para mejor calidad
- **Múltiples Modelos**: Llama3-8B, Mixtral-8x7B, Llama3-70B
- **Parámetros Ajustables**: Temperatura y max_tokens dinámicos

### **Módulo 3: Multi-Proveedor**
- **Selección Dinámica**: Radio buttons para cambiar proveedores
- **Lógica Condicional**: if/elif para manejar diferentes APIs
- **Hugging Face Integration**: InferenceClient para tareas especializadas
- **Parámetros Unificados**: Misma interfaz para diferentes proveedores
- **Experimentación**: Comparación fácil entre proveedores

### **Tecnologías Utilizadas**
- **EasyOCR**: Motor de OCR de alta precisión
- **GROQ API**: API ultrarrápida para LLMs
- **Hugging Face Hub**: API de inferencia para modelos especializados
- **Streamlit**: Framework web para la interfaz
- **PIL/Pillow**: Procesamiento de imágenes
- **NumPy**: Manipulación de arrays de imagen
- **python-dotenv**: Gestión de variables de entorno

## 🔧 Estructura del Proyecto

```
Final_IA/
├── app.py                 # Aplicación principal
├── requirements.txt       # Dependencias de Python
├── env_template.txt      # Plantilla para variables de entorno
├── README.md            # Este archivo
└── .env                 # Variables de entorno (crear manualmente)
```

## 🐛 Solución de Problemas

### Error de OCR
- Asegúrate de que la imagen tenga texto claro y legible
- Prueba con diferentes formatos de imagen
- Verifica que EasyOCR esté instalado correctamente

### Error de API
- Verifica que las claves de API sean correctas
- Asegúrate de tener conexión a internet
- Revisa los límites de uso de tu cuenta

### Error de Memoria
- Reduce el tamaño de la imagen
- Cierra otras aplicaciones que consuman memoria
- Considera usar imágenes más pequeñas

## 📚 Recursos Adicionales

- [Documentación de Streamlit](https://docs.streamlit.io/)
- [Documentación de EasyOCR](https://github.com/JaidedAI/EasyOCR)
- [Documentación de GROQ](https://console.groq.com/docs)
- [Documentación de Hugging Face](https://huggingface.co/docs)

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si encuentras un bug o tienes una sugerencia, por favor abre un issue.

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.
