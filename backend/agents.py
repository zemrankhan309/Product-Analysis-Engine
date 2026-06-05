import os
from dotenv import load_dotenv
from crewai import Agent, LLM

# Load API tokens cleanly
load_dotenv()

# We initialize an explicit LLM object to turn off the unsupported caching flag
groq_llm = LLM(
    model="groq/llama-3.1-8b-instant",
    cache_prompt=False  # <-- THIS FIXES THE 'cache_breakpoint' ERROR
)

class ProductAnalysisAgents:
    def market_research_analyst(self, product_name):
        return Agent(
            role="Market Research Analyst",
            goal=f"Analyze regional market developments, competition, and customer demographics for: {product_name}.",
            backstory=f"An expert analyst specializing in hyper-local business opportunities, identifying market gaps for {product_name}.",
            llm=groq_llm,
            verbose=True,
            allow_delegation=False
        )

    def technology_expert(self, product_name):
        return Agent(
            role="Technology Expert",
            goal=f"Assess technological requirements, framework feasibilities, and infrastructure needs for: {product_name}.",
            backstory=f"A veteran systems architect and hardware specialist who breaks down technical barriers to scale implementations of {product_name}.",
            llm=groq_llm,
            verbose=True,
            allow_delegation=False
        )

    def business_consultant(self, product_name):
        return Agent(
            role="Business Consultant",
            goal=f"Develop execution frameworks, financial protections, and go-to-market strategies for: {product_name}.",
            backstory=f"A seasoned corporate strategist and consultant with a track record of transforming technical reports into highly profitable companies.",
            llm=groq_llm,
            verbose=True,
            allow_delegation=False
        )