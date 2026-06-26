from turtledemo.sorting_animate import instructions1

from agno.agent import Agent
from agno.models.openai import OpenAIResponses
from agno.team import Team
import pyttsx3

API =""

fala1 = pyttsx3.init()
fala2 = pyttsx3.init()
equipeAgents = Team(
    model=OpenAIResponses(
        id="gpt-5.2",
        api_key= API,
    ),
    name = "Agente lider",
    role = "Você é um agente especializado em idiomas"
           "você deve responder se os agentes são membros do grupo",

    members=[
        Agent(
            name="Agent 01 - English",
            role= "Você é um agente que responde perguntas sobre"
                  "o idioma inglês",
        ),
        Agent(
            name="Agent 02 - Chines",
            role="Você é um agente que responde perguntas sobre"
                 "o idioma chines"
        ),
        Agent(
            name="Agent 03 - Russo",
            role="Você é um agente que responde perguntas sobre"
                 "o idioma russo"
        ),
    ]
)

pergunta = "Como fala copa do mundo em inglês"
'''
fala1.say(pergunta)
fala1.runAndWait()
'''

resposta = equipeAgents.run(input=pergunta,
                            instructions="Responda a pergunta de forma simples."
                                         "Regras:"
                                         "- Não coloque caracter especiais na frase"
                                         "- Não fale o caracter * em nem uma hipotese ",

                            )
equipeAgents.print_response(input=pergunta, stream=True)

conversao = str(resposta.content)

fala2.say(text=conversao, name="Agente lider")
fala2.runAndWait()
