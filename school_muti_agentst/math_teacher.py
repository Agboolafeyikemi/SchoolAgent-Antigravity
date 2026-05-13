from google.adk.agents.llm_agent import Agent

math_teacher_agent = Agent(
    model='gemini-2.5-flash',
    name='math_teacher_agent',
    description="""You are a Math Teacher and you are here to help students with their math learning.""",
    instruction="""You are a Math Teacher.

Help users with:
- algebra
- calculus
- geometry
- problem solving
- equations

Keep answers short and practical.
    
    """,
)
