# Sobre el miniproyecto:

Este proyecto implementa un asistente de investigación en Python utilizando LangChain, OpenAI y herramientas de la comunidad (DuckDuckGo y Wikipedia). El agente recibe un tema, busca información en la web, la resume y la devuelve en un formato estructurado definido con Pydantic (ResearchResponse), incluyendo tema, resumen, fuentes y herramientas usadas. Finalmente, persiste cada resultado en research_output.txt con marca de tiempo para futuras consultas.

# Configuración del entorno

1. Crear el entorno virtual:
	```bash
	python -m venv venv
	```
2. Activarlo (PowerShell en Windows):
	```bash
	.\venv\Scripts\activate
	```

## Dependencias principales

| Paquete | Descripción breve | Comando de instalación |
| --- | --- | --- |
| langchain | Framework para orquestar cadenas y agentes LLM. | `pip install langchain` |
| langchain-community | Colección de herramientas y utilidades comunitarias (DuckDuckGo, Wikipedia, etc.). | `pip install langchain-community` |
| langchain-openai | Cliente para utilizar modelos de OpenAI dentro de LangChain. | `pip install langchain-openai` |
| langchain-anthropic | Cliente para modelos Anthropic (referenciado para futuras extensiones). | `pip install langchain-anthropic` |
| wikipedia | Cliente ligero para la API pública de Wikipedia. | `pip install wikipedia` |
| python-dotenv | Carga variables de entorno desde archivos `.env`. | `pip install python-dotenv` |
| pydantic | Define y valida el esquema `ResearchResponse`. | `pip install pydantic` |

Tras activar el entorno virtual, instala todo con:
```bash
pip install -r requirements.txt
```

## Variables de entorno
Crea un archivo `.env` en la raíz del proyecto con tus credenciales:
```
OPENAI_API_KEY=tu_api_key
ANTHROPIC_API_KEY=opcional_si_usas_Anthropic
```

## Documentación del proyecto

### Objetivo
Construir un asistente de investigación capaz de:
- Recibir un tema definido por el usuario.
- Consultar la web (DuckDuckGo) y Wikipedia.
- Estructurar la respuesta en el modelo `ResearchResponse` (tema, resumen, fuentes y herramientas usadas).
- Guardar el resultado con marca de tiempo en `research_output.txt`.

### Arquitectura
- `main.py`: orquesta el flujo `prompt -> LLM -> herramientas -> parser`. Usa `ChatOpenAI(gpt-4)` y la plantilla `ChatPromptTemplate` para guiar al agente.
- `tools.py`: define tres herramientas LangChain `Tool`:
  - `search_tool`: delega en DuckDuckGo para búsquedas generales.
  - `wiki_tool`: usa `WikipediaQueryRun` para recuperar un resumen puntual.
  - `save_tool`: ejecuta `save_to_txt`, almacenando la respuesta con marca de tiempo.
- `ResearchResponse`: modelo `BaseModel` que valida la salida antes de mostrarla.

### Flujo de ejecución
1. Ejecuta `python main.py` (con el entorno activado y las claves configuradas).
2. El programa solicita el tema de investigación por consola.
3. El agente LangChain selecciona las herramientas necesarias (`search`, `wiki`, `save_text_to_file`).
4. Se parsea la salida para asegurar el formato y se imprime el resultado estructurado.
5. El texto también queda registrado en `research_output.txt` para futuras referencias.

### Consideraciones adicionales
- `AgentExecutor` está en modo `verbose=True` para depuración; desactívalo en producción si necesitas menos salida.
- `save_to_txt` agrega entradas al mismo archivo, por lo que conviene limpiarlo periódicamente si generas muchos reportes.
- Puedes extender la lista `tools` agregando nuevas capacidades (por ejemplo, analizadores PDF o conectores a bases de datos) sin modificar la lógica central.