"""
Esquema TerminusDB: Plataforma Educativa LMS Web3 (Estilo Netflix)
Integración con Estándares CASE (JSON-LD)

Requisitos previos (Instalar en tu máquina o servidor):
pip install terminusdb-client
"""

import os
from terminusdb_client.woqlschema import DocumentTemplate, LexicalKey
from terminusdb_client import WOQLClient

# ==========================================
# 1. EL ESTÁNDAR CASE (Competency Nodes)
# ==========================================
class CASENode(DocumentTemplate):
    """
    Representa un nodo oficial del estándar CASE (Ej. Nivel de Taxonomía de Bloom).
    Esto es el "Lexicón de Competencias" interoperable en JSON-LD.
    """
    _schema_name = "CASE_Node"
    _key = LexicalKey("uri_identifier")
    
    # El URI global que identifica esta competencia (ej. https://casenetwork.imsglobal.org/.../123)
    uri_identifier: str
    
    # Nombre humano de la competencia (ej. "Analizar estados financieros")
    title: str
    
    # Descripción detallada de lo que el alumno debe dominar
    description: str

    # (Opcional) Nivel de Bloom o framework al que pertenece
    framework_name: str


# ==========================================
# 2. MODELO DE USUARIOS Y ROLES (White-label)
# ==========================================
class Instructor(DocumentTemplate):
    """El creador de contenido marca blanca (ej. D. Interactivo)"""
    _schema_name = "Instructor"
    _key = LexicalKey("email")
    
    name: str
    email: str
    
    # Billetera de Algorand donde recibe la partición automática de pagos
    algorand_wallet: str 


# ==========================================
# 3. CONTENIDO (El "Netflix")
# ==========================================
class Episode(DocumentTemplate):
    """Un video, lectura o evaluación (BaseX/XForms) individual."""
    _schema_name = "Episode"
    
    title: str
    video_url: str
    interactive_xform_url: str # Enlace a tu Motor BaseX
    
    # MAGIA JSON-LD: Vinculamos este episodio a UNA o VARIAS competencias oficiales CASE
    teaches_competencies: list[CASENode]


class Course(DocumentTemplate):
    """La serie o curso completo (Ej. Contabilidad para No Contadores)."""
    _schema_name = "Course"
    _key = LexicalKey("course_code")
    
    course_code: str
    title: str
    description: str
    
    # Relación de propiedad: Quién lo dicta
    author: Instructor
    
    # Relación estructural: Qué capítulos tiene ordenados
    episodes: list[Episode]
    
    # Configuración de Marca Blanca
    tenant_domain: str # ej. "datosinteractivos.es"
    price_algo: float  # Precio en Algorand


# ==========================================
# 4. FUNCIÓN PARA SUBIR EL ESQUEMA AL DROPLET
# ==========================================
def deploy_schema_to_digitalocean():
    """Conecta a tu TerminusDB en DigitalOcean e inserta este modelo JSON-LD"""
    
    # TODO: Configura estas variables con los datos de tu Droplet
    DO_TERMINUSDB_URL = "http://TU_IP_O_DOMINIO:6363/"
    TEAM = "admin"
    PROJECT = "LMS_CyberCPA"
    
    try:
        # Se asume que el token o contraseña está en variables de entorno o aquí directamente
        client = WOQLClient(DO_TERMINUSDB_URL)
        client.connect(user="admin", team=TEAM, key="root") 
        
        # Crear la base de datos si no existe
        if PROJECT not in client.get_all_databases():
            client.create_database(PROJECT, team=TEAM, description="Base de Datos Grafo para Netflix LMS")
            print(f"Base de datos {PROJECT} creada exitosamente.")
            
        else:
            client.db(PROJECT)
            print(f"Conectado a la base de datos {PROJECT}.")
            
        # Inyectar las clases (Ontología JSON-LD) a la base de datos
        schema_classes = [CASENode, Instructor, Episode, Course]
        client.insert_document(schema_classes, graph_type="schema", commit_msg="Inicializando Modelos CASE y LMS")
        print("¡Esquema de datos desplegado correctamente en DigitalOcean!")
        
    except Exception as e:
        print(f"Error conectando a TerminusDB: {e}")

if __name__ == "__main__":
    # Solo descomentar si quieres ejecutar la conexión
    # deploy_schema_to_digitalocean()
    pass
