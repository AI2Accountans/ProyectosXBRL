# CyberCPA / LMS NetFlix Educativo

## Resumen del Proyecto
Este documento guarda la sesión de arquitectura para la construcción de una plataforma educativa "Marca Blanca" estilo Netflix, enfocada en la gestión de conocimiento corporativo. 

## Stack Tecnológico y Arquitectura
1. **Frontend (PWA):** Interfaz basada en Progressive Web Apps (basado en el prototipo actual de `datosinteractivos.es`). Capacidad Multi-Tenant para que diferentes instructores puedan tener su propia academia con su propio branding.
2. **Backend / Base de Datos Principal (TerminusDB):** Base de datos de grafos alojada en DigitalOcean. Es el núcleo del sistema, ya que está construida nativamente sobre JSON-LD.
3. **Capa Interactiva (BaseX + XForms):** Motor XML en DigitalOcean encargado de manejar las evaluaciones dinámicas complejas, ramificaciones de exámenes y captura de datos estructurados para auditorías (CPA interactivo).
4. **Monetización Web3 (Algorand):** Contratos inteligentes integrados con Wallets (Pera Wallet/MyAlgo) para desbloquear cursos pagando en ALGO/USDCa. Permite el reparto automático de ingresos entre los instructores y la plataforma matriz.

## La Ventaja Competitiva: Estándares CASE (JSON-LD)
Para asegurar que la plataforma es interoperable y cumple con estándares mundiales de educación, la jerarquía de los cursos (ej. "Contabilidad para no contadores") se vincula a **Estándares CASE** (ej. Taxonomía de Bloom) usando el repositorio oficial `casenetwork.imsglobal.org`. 
* TerminusDB asume un rol protagónico aquí, al ser capaz de almacenar directamente la ontología JSON-LD de las competencias, y permitir grafos como:
`[Usuario] -> APROBÓ -> [Formulario BaseX] -> DEMUESTRA COMPETENCIA -> [Nodo CASE Json-LD]`.

## Archivos en esta Vía
- `terminus_case_schema.py`: El script inicial en Python usando `terminusdb_client` para inyectar este modelo de datos (Cursos, Nodos CASE, Episodios, Instructores) en la base de datos de TerminusDB del Droplet de DigitalOcean.

## Siguientes Pasos (Para retomar)
* Desplegar el esquema ejecutando el script de Python hacia Digital Ocean.
* Iniciar el diseño UI de la PWA conectando las llamadas HTTP hacia la base de datos.
* Modelar el primer curso oficial integrando el formulario XForms con el Episodio en TerminusDB.
