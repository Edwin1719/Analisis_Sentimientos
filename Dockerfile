# Usar imagen base oficial de Python
FROM python:3.9-slim

# Información del mantenedor
LABEL maintainer="Edwin Quintero Alzate <egqa1975@gmail.com>"
LABEL description="Análisis de Sentimientos Mejorado - Aplicación Streamlit"
LABEL version="2.0.0"

# Configurar variables de entorno
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Copiar archivos de requirements primero (para aprovechar cache de Docker)
COPY requirements.txt .

# Instalar dependencias de Python
RUN pip install --no-cache-dir -r requirements.txt

# Descargar modelos de TextBlob
RUN python -c "import textblob; textblob.download_corpora()" && \
    python -c "import nltk; nltk.download('punkt')"

# Copiar el resto de la aplicación
COPY . .

# Crear directorios necesarios
RUN mkdir -p .streamlit models_cache torch_cache exports logs

# Exponer puerto
EXPOSE 8501

# Verificar instalación
RUN python -c "import streamlit; import pandas; import transformers; print('Dependencies OK')"

# Comando para ejecutar la aplicación
CMD ["streamlit", "run", "App_Mejorado.py", "--server.port=8501", "--server.address=0.0.0.0"]

# Healthcheck
HEALTHCHECK --interval=30s --timeout=30s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1