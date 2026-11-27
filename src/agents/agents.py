
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.tools.tools import web_search, scrap_url

from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

# search agent
def built_search_agent():
    return create_agent( model=llm, tools=[web_search]  )


# reader agent
def built_reader_agent():
    return create_agent( model=llm, tools=[scrap_url]  )


# writer chain    

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. write clear, structured and intsightful reports."),
    ("human", """write a detailed research report on the topic below

    Topic: {topic}
    Research Gathered: {research}

    Structure the report as:
    -Introduction
    -Key Findings (minimum 3 well-explained points)
    -Conclusion
    -Sources (list all URLS found in the research)
    Be detailed, factual and professional.
    """)
])

writer_chain = writer_prompt | llm | StrOutputParser()


# critic_chain

critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """review the research report below and evaluate it strictly:

    Research Report: {report}

    Respond in this exact format:

    Score: x/10

    Strenghts:
    - ...
    - ...
    Areas to Improve:

    One line verdict:
    ...
    """)
])

critic_chain = critic_prompt | llm | StrOutputParser()