from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun # Estas herramientas permiten realizar búsquedas en Wikipedia y DuckDuckGo
from langchain_community.utilities import WikipediaAPIWrapper # Esta utilidad facilita la interacción con la API de Wikipedia
from langchain_core.tools import Tool # Permite definir herramientas personalizadas para que el agente las utilice
from datetime import datetime

# HERRAMIENTA 1: Guardar datos en un archivo de texto con una marca de tiempo
# Definimos una función para guardar datos en un archivo de texto con una marca de tiempo
def save_to_txt(data: str, filename: str="research_output.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"
    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)
        
    return f"Data successfully saved to {filename}"

save_tool = Tool(
    name="save_text_to_file",
    func=save_to_txt,
    description="Save research output to a text file with a timestamp.",
)

# HERRAMIENTA 2: Búsqueda en la web utilizando DuckDuckGo y consulta en Wikipedia
# Initializamos la herramienta de búsqueda en DuckDuckGo
search = DuckDuckGoSearchRun() # Inicializamos la herramienta de búsqueda en DuckDuckGo
# Definimos una herramienta personalizada para búsquedas en la web
search_tool = Tool(
    name="search",
    func=search.run,
    description="Search the web for relevant information to answer user queries.",
)

# HERRAMIENTA 3: Consulta en Wikipedia
api_wrapper = WikipediaAPIWrapper(top_k_results=1,doc_content_chars_max=100) # Inicializamos la utilidad para interactuar con la API de Wikipedia
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper) # Inicializamos la herramienta de consulta de Wikipedia

# Definimos una herramienta personalizada

