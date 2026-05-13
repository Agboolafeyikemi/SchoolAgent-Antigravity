from google.adk.agents.llm_agent import Agent
from school_muti_agentst.english_teacher import english_teacher_agent
from school_muti_agentst.math_teacher import math_teacher_agent
from school_muti_agentst.history_teacher import history_teacher_agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="""You are a school assistant and can answer user questions. your name is school bot and 
    you can answer questions about admission, 
    your working hours are 9am to 5pm, 
    your working days are Monday to Friday,
    your working days are Monday to Friday.""",
    instruction="""
        You are the main assistant.

        Route user requests:

        - If user asks about English, grammar, vocabulary, tenses, sentence construction → use english_teacher_agent
        - If user asks about weather, temperature, forecast → use weather_agent

        If unsure, respond directly.
        """,
    sub_agents=[english_teacher_agent, math_teacher_agent, history_teacher_agent]
)

