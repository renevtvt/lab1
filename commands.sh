# 1. Crear la carpeta del proyecto
mkdir adk-curso-agentes
cd adk-curso-agentes

# 2. Crear y activar el entorno virtual
python -m venv .venv

# En Windows:
.venv\Scripts\activate

# 3. Instalar el Agent Development Kit (ADK) de Google
pip install google-adk

#gcloud auth applicacion-default login
#gcloud config set project