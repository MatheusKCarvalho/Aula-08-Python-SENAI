from agno.agent import Agent
from agno.models.openai import OpenAIResponses
from agno.team import Team

API = ""
#Definição do modelo de LLM a ser usado
modeloDeLLM = OpenAIResponses(
id = "gpt-5.2",
api_key = API,
)
#Configuração da subequipes de agentes
equipeEspanhol = Team(
name = "Zorro",
model = modeloDeLLM,
description= "Especialista em línguas espanholas",
role="Coordene as respostas para espanhol da espanha,"
"espanhol da argentina e espanhol do méxico",
members =[
Agent(
name = "Agente espanhol de catalão",
role = "Responda as perguntas estritamente "
"em Espanhol de Catalão",
),
Agent(
name = "Agente espanhol da Argentina",
role = "Responda as perguntas estritamente "
"em Espanhol da Argentina",
),
Agent(
name="Agente espanho do México",
role="Responda as perguntas estritamente "
"em Espanhol do México"
)
]
)

#Time principal (Lider)
equipe = Team(
name = "Equipe multi idiomas",
model = modeloDeLLM,
role = "Você é um agente que coordena "
"uma equipe de agentes especialistas em idiomas",
instructions=[
"Analise o idioma solicitado pelo usuário,"
"Delegue a tarefa para o agente ou sub-time correspondente "
"em idiomas"
"Se o pedido for em Japonês, use o Agente Japonês,"
"Se for o pedido em Holândes, use o Agente Holândes"
"Se for o pedido em Espanhol, delegue para Zorro"
],
members = [
Agent(
name="Agente Japonês",
role = "Responda as perguntas estritamente sobre o "
"idioma Japonês"
),
Agent(
name = "Agente Holândes",
role = "Responda as perguntas estritamente sobre o "
"idioma Holândes"
),
equipeEspanhol
]
)

equipe.print_response(input="Me fale uma palavra que tem o mesmo "
"significado mas é diferente na escrita na Argentina,"
"México e na Espanha,"
"aproveita e me diz como escreve em japonês"
"e holândes", stream=True)