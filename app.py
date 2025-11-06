import streamlit as st
import os
from dotenv import load_dotenv
from PIL import Image
import easyocr
import numpy as np
from groq import Groq
from huggingface_hub import InferenceClient

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Taller IA: OCR + LLM",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for branding
st.markdown("""
<style>
    .main-header {
        font-family: 'Neulis Sans', sans-serif;
        color: #1e3a8a;
        text-align: center;
        margin-bottom: 2rem;
    }
    .brand-logo {
        font-size: 2.5rem;
        font-weight: bold;
    }
    .curs {
        color: #000000;
    }
    .ia {
        color: #3b82f6;
    }
    .stButton > button {
        background-color: #3b82f6;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: 500;
    }
    .stButton > button:hover {
        background-color: #2563eb;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <div class="brand-logo">
            <span class="curs">Curs</span><span class="ia">ia</span> AI
        </div>
        <p>Taller IA: OCR + LLM</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Main content area
    st.header("📷 Módulo 1: El Lector de Imágenes (OCR)")
    st.markdown("**Objetivo:** Construir una interfaz que reciba una imagen y muestre el texto que contiene.")
    
    # File upload section
    st.subheader("1. Cargar Imagen")
    uploaded_file = st.file_uploader(
        "Sube una imagen que contenga texto",
        type=['png', 'jpg', 'jpeg'],
        help="Selecciona una imagen con texto para extraer"
    )
    
    if uploaded_file is not None:
        # Display uploaded image
        st.subheader("2. Imagen Cargada")
        image = Image.open(uploaded_file)
        st.image(image, caption="Imagen subida", use_column_width=True)
        
        # OCR Processing
        st.subheader("3. Extracción de Texto")
        if st.button("🔍 Extraer Texto", type="primary"):
            with st.spinner("Extrayendo texto de la imagen..."):
                extracted_text = perform_ocr(uploaded_file)
                
                if extracted_text:
                    st.success("¡Texto extraído exitosamente!")
                    st.subheader("4. Texto Extraído")
                    st.text_area(
                        "Texto extraído de la imagen:", 
                        extracted_text, 
                        height=200,
                        help="Puedes copiar este texto si lo necesitas"
                    )
                    
                    # Store in session state for persistence
                    st.session_state.extracted_text = extracted_text
                else:
                    st.error("No se encontró texto en la imagen. Por favor, intenta con una imagen diferente.")
    else:
        st.info("👆 Por favor, sube una imagen para comenzar con la extracción de texto.")
    
    # Module 2 & 3: LLM Integration with Multiple Providers
    st.header("🧠 Módulo 2 & 3: Conexión con el Cerebro Lingüístico")
    st.markdown("**Objetivo:** Tomar el texto extraído y enviarlo a diferentes proveedores de LLM para realizar tareas específicas con parámetros ajustables.")
    
    # Check if we have extracted text
    if 'extracted_text' in st.session_state and st.session_state.extracted_text:
        st.subheader("5. Configuración del Análisis")
        
        # Provider selection
        st.subheader("5.1 Selección de Proveedor")
        selected_provider = st.radio(
            "Elige el proveedor de LLM:",
            ["GROQ", "Hugging Face"],
            help=("Selecciona entre opción A y opción B. "
                  "Puedes cambiar la opción usando los controles.")
        )
        
        # Create columns for better layout
        col1, col2 = st.columns(2)
        
        with col1:
            if selected_provider == "GROQ":
                # GROQ Model selection
                selected_model = st.selectbox(
                    "Selecciona el modelo de GROQ:",
                    ["llama3-8b-8192", "mixtral-8x7b-32768", "llama3-70b-8192"],
                    help="Elige el modelo de lenguaje que deseas usar"
                )
            else:
                # Hugging Face Model selection
                selected_model = st.selectbox(
                    "Selecciona el modelo de Hugging Face:",
                    ["facebook/bart-large-cnn", "google/pegasus-xsum", "microsoft/DialoGPT-medium"],
                    help="Elige el modelo de Hugging Face para la tarea"
                )
        
        with col2:
            # Task selection
            selected_task = st.selectbox(
                "Selecciona la tarea a realizar:",
                [
                    "Resumir en 3 puntos clave",
                    "Identificar las entidades principales", 
                    "Traducir al inglés",
                    "Analizar el sentimiento",
                    "Extraer palabras clave",
                    "Explicar en términos simples"
                ],
                help="Elige qué tipo de análisis quieres realizar sobre el texto"
            )
        
        # Parameter controls
        st.subheader("5.2 Parámetros del Modelo")
        param_col1, param_col2 = st.columns(2)
        
        with param_col1:
            temperature = st.slider(
                "Temperatura (Creatividad)",
                min_value=0.0,
                max_value=2.0,
                value=0.7,
                step=0.1,
                help="Controla la creatividad: 0.0 = determinístico, 2.0 = muy creativo"
            )
        
        with param_col2:
            max_tokens = st.slider(
                "Máximo de Tokens",
                min_value=50,
                max_value=2000,
                value=500,
                step=50,
                help="Controla la longitud máxima de la respuesta"
            )
        
        # Display current text
        st.subheader("6. Texto a Analizar")
        st.text_area(
            "Texto que será procesado por el LLM:",
            st.session_state.extracted_text,
            height=150,
            disabled=True,
            help="Este es el texto extraído que será enviado al modelo de lenguaje"
        )
        
        # Analyze button
        st.subheader("7. Análisis con IA")
        if st.button("🤖 Analizar Texto", type="primary"):
            if selected_provider == "GROQ":
                # GROQ Analysis
                groq_api_key = os.getenv("GROQ_API_KEY")
                
                if not groq_api_key or groq_api_key == "your_groq_api_key_here":
                    st.error("⚠️ Por favor, configura tu clave de API de GROQ en el archivo .env")
                    st.info("💡 Copia el archivo env_template.txt a .env y agrega tu clave de GROQ")
                else:
                    with st.spinner("Analizando texto con GROQ..."):
                        result = analyze_with_groq(
                            st.session_state.extracted_text,
                            selected_model,
                            selected_task,
                            groq_api_key,
                            temperature,
                            max_tokens
                        )
                        
                        if result:
                            st.success("¡Análisis completado con GROQ!")
                            st.subheader("8. Resultado del Análisis")
                            st.markdown(result)
                        else:
                            st.error("Error al procesar el texto con GROQ. Verifica tu clave de API.")
            
            else:
                # Hugging Face Analysis
                hf_api_key = os.getenv("HUGGINGFACE_API_KEY")
                
                if not hf_api_key or hf_api_key == "your_huggingface_token_here":
                    st.error("⚠️ Por favor, configura tu token de Hugging Face en el archivo .env")
                    st.info("💡 Copia el archivo env_template.txt a .env y agrega tu token de Hugging Face")
                else:
                    with st.spinner("Analizando texto con Hugging Face..."):
                        result = analyze_with_huggingface(
                            st.session_state.extracted_text,
                            selected_model,
                            selected_task,
                            hf_api_key,
                            temperature,
                            max_tokens
                        )
                        
                        if result:
                            st.success("¡Análisis completado con Hugging Face!")
                            st.subheader("8. Resultado del Análisis")
                            st.markdown(result)
                        else:
                            st.error("Error al procesar el texto con Hugging Face. Verifica tu token de API.")
    else:
        st.info("👆 Primero extrae texto de una imagen para poder analizarlo con los LLMs.")

@st.cache_resource
def load_ocr_reader():
    """Cargar el lector de EasyOCR (cached para rendimiento)"""
    return easyocr.Reader(['en', 'es'])  # Inglés y español

def perform_ocr(uploaded_file):
    """Extraer texto de imagen usando EasyOCR"""
    try:
        # Convertir archivo subido a imagen
        image = Image.open(uploaded_file)
        
        # Convertir imagen PIL a array numpy para EasyOCR
        img_array = np.array(image)
        
        # Cargar lector OCR
        reader = load_ocr_reader()
        
        # Realizar OCR
        results = reader.readtext(img_array)
        
        # Extraer texto de los resultados
        extracted_text = ""
        for (bbox, text, confidence) in results:
            if confidence > 0.5:  # Solo incluir texto con alta confianza
                extracted_text += text + " "
        
        return extracted_text.strip() if extracted_text else None
        
    except Exception as e:
        st.error(f"Error de OCR: {str(e)}")
        return None

def get_task_prompt(task):
    """Obtener el prompt específico para cada tarea"""
    prompts = {
        "Resumir en 3 puntos clave": "Resume el siguiente texto en exactamente 3 puntos clave principales. Usa formato de lista con viñetas.",
        "Identificar las entidades principales": "Identifica y lista las entidades principales (personas, lugares, organizaciones, fechas, etc.) del siguiente texto. Organiza por categorías.",
        "Traducir al inglés": "Traduce el siguiente texto al inglés de manera natural y fluida:",
        "Analizar el sentimiento": "Analiza el sentimiento del siguiente texto. Determina si es positivo, negativo o neutral y explica brevemente por qué:",
        "Extraer palabras clave": "Extrae las palabras clave más importantes del siguiente texto. Lista entre 5-10 términos clave:",
        "Explicar en términos simples": "Explica el siguiente texto en términos simples y fáciles de entender, como si se lo explicaras a un niño:"
    }
    return prompts.get(task, "Procesa el siguiente texto:")

def analyze_with_groq(text, model, task, api_key, temperature, max_tokens):
    """Analizar texto usando la API de GROQ"""
    try:
        # Inicializar cliente de GROQ
        client = Groq(api_key=api_key)
        
        # Obtener prompt específico para la tarea
        task_prompt = get_task_prompt(task)
        
        # Construir mensajes con roles system y user
        messages = [
            {
                "role": "system",
                "content": "Eres un asistente de IA experto en análisis de texto. Responde de manera clara, concisa y bien estructurada."
            },
            {
                "role": "user", 
                "content": f"{task_prompt}\n\n{text}"
            }
        ]
        
        # Realizar llamada a la API con parámetros ajustables
        response = client.chat.completions.create(
            messages=messages,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
            top_p=1,
            stream=False
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        st.error(f"Error de GROQ API: {str(e)}")
        return None

def analyze_with_huggingface(text, model, task, api_key, temperature, max_tokens):
    """Analizar texto usando la API de Hugging Face"""
    try:
        # Inicializar cliente de Hugging Face
        client = InferenceClient(token=api_key)
        
        # Mapear tareas a funciones de Hugging Face
        if task == "Resumir en 3 puntos clave":
            # Usar modelo de resumen
            result = client.summarization(text, max_length=150, min_length=30)
            return f"**Resumen:**\n\n{result[0]['summary_text']}"
        
        elif task == "Analizar el sentimiento":
            # Usar modelo de análisis de sentimientos
            result = client.sentiment_analysis(text)
            return f"**Análisis de Sentimiento:**\n\n- **Sentimiento:** {result[0]['label']}\n- **Confianza:** {result[0]['score']:.2f}"
        
        elif task == "Traducir al inglés":
            # Usar modelo de traducción
            result = client.translation(text, target_lang="en")
            return f"**Traducción al inglés:**\n\n{result}"
        
        else:
            # Para otras tareas, usar generación de texto
            task_prompt = get_task_prompt(task)
            full_prompt = f"{task_prompt}\n\n{text}\n\nRespuesta:"
            
            result = client.text_generation(
                full_prompt,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=True
            )
            
            # Extraer solo la parte generada
            generated_text = result[0]['generated_text']
            response = generated_text[len(full_prompt):].strip()
            return response if response else "No se pudo generar una respuesta."
        
    except Exception as e:
        st.error(f"Error de Hugging Face API: {str(e)}")
        return None

if __name__ == "__main__":
    main()
