from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

from langchain_core.prompts import ChatPromptTemplate # Se utiliza para crear prompts para modelos de lenguaje
from langchain_core.output_parsers import PydanticOutputParser # Se utiliza para analizar la salida de los modelos de lenguaje en objetos Pydantic   

from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

from tools import search_tool,wiki_tool,save_tool  # Importamos la herramienta de búsqueda definida en tools.py


# Qué es un objeto Pydantic?
# Pydantic es una biblioteca de validación de datos para Python que utiliza anotaciones de tipo para definir la estructura y los tipos de datos esperados en los modelos.
# Permite crear modelos de datos que validan automáticamente los datos de entrada y proporcionan una forma sencilla de trabajar con datos estructurados.

load_dotenv()  # Load environment variables from .env file

class  ResearchResponse(BaseModel): # Definimos la estructura de la respuesta esperada del modelo de lenguaje
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]   

llm = ChatOpenAI(model_name="gpt-4")
parser = PydanticOutputParser(pydantic_object=ResearchResponse) # Creamos un analizador de salida que convierte la respuesta del modelo en un objeto ResearchResponse

# Definimos el prompt Template que se utilizará para solicitar información al modelo de lenguaje
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use necessary tools to get and save the information.
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        # Placeholder para el historial de la conversación
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions()) # Creamos un prompt parcial que incluye las instrucciones de formato del analizador

# Lista de herramientas externas que el agente puede utilizar (por ahora vacía)
tools = [search_tool,wiki_tool,save_tool]

agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools  # Aquí se pueden agregar herramientas externas que el agente puede utilizar
)

# Creamos un ejecutor de agente que utilizará el agente definido anteriormente. 
# Sobre los parámetros: 
# agent: El agente que se utilizará para procesar las solicitudes.
# tools: Una lista de herramientas que el agente puede utilizar (vacía en este caso).
# verbose: Si es True, el ejecutor proporcionará información detallada sobre su funcionamiento.
agent_executor = AgentExecutor(agent=agent,tools=tools, verbose=True) 
query = input("What research paper do you want to write about? ") # Solicitamos al usuario que ingrese el tema de investigación

raw_response = agent_executor.invoke({"query": query}) # Invocamos el ejecutor del agente con una consulta específica

try:
    structured_response = parser.parse(raw_response.get("output","")) # Analizamos la salida del agente para convertirla en un objeto ResearchResponse
    print(structured_response) # Imprimimos la respuesta estructurada del agente
except Exception as e:
    print("Error parsing response ", e, "Raw response: ", raw_response)