
from typing import Type

from crewai import Agent, Task, Crew, LLM
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ddgs import DDGS


# ----------------------------------
# 1. DuckDuckGo Search Tool
# ----------------------------------

class SearchInput(BaseModel):
    query: str = Field(
        description="The search query to find research information."
    )


class DuckDuckGoSearchTool(BaseTool):
    name: str = "DuckDuckGo Search"
    description: str = (
        "Search the internet for reliable and relevant "
        "information about a research topic. Returns titles, "
        "URLs, and descriptions of search results."
    )
    args_schema: Type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:

        try:
            results = DDGS().text(
                query,
                max_results=8
            )

            if not results:
                return "No search results were found."

            formatted_results = []

            for index, result in enumerate(results, start=1):

                title = result.get("title", "No title")
                url = result.get("href", "")
                body = result.get("body", "")

                formatted_results.append(
                    f"""
                    Source {index}:
                    Title: {title}
                    URL: {url}
                    Description: {body}
                    """
                )

            return "\n".join(formatted_results)

        except Exception as error:
            return f"Search error: {str(error)}"


# ----------------------------------
# 2. Create Research Agent
# ----------------------------------

def create_research_agent(api_key: str):

    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.2
    )

    search_tool = DuckDuckGoSearchTool()

    researcher = Agent(
        role="Senior AI Research Analyst",

        goal=(
            "Research the given topic using internet sources "
            "and produce an accurate, detailed, well-structured "
            "research report."
        ),

        backstory=(
            "You are an experienced research analyst. "
            "You specialize in finding reliable information, "
            "analyzing different perspectives, identifying "
            "important findings, and writing professional "
            "research reports."
        ),

        tools=[search_tool],
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=8
    )

    return researcher


# ----------------------------------
# 3. Create Research Task
# ----------------------------------

def run_research(topic: str, api_key: str):

    researcher = create_research_agent(api_key)

    research_task = Task(

        description=f"""
        Conduct comprehensive research on the following topic:

        TOPIC: {topic}

        Instructions:

        1. Understand the research topic carefully.

        2. Search the internet using DuckDuckGo.

        3. Use multiple relevant search queries to gather
           information from different sources.

        4. Prefer trustworthy sources such as:
           - Academic publications
           - Research papers
           - Government websites
           - Official organizations
           - Reputable news and technology websites

        5. Analyze the collected information critically.

        6. Do not invent facts, statistics, quotations,
           publications, or references.

        7. Clearly distinguish established facts from
           opinions, estimates, and uncertain findings.

        8. Include source URLs in the relevant sections.
           Only cite URLs returned by the search tool.

        9. Identify research gaps and limitations.

        10. Write a comprehensive research report.

        REPORT FORMAT:

        # Research Report: {topic}

        ## 1. Executive Summary

        ## 2. Introduction

        ## 3. Background

        ## 4. Detailed Research and Analysis

        ## 5. Key Findings

        ## 6. Challenges and Limitations

        ## 7. Future Opportunities

        ## 8. Conclusion

        ## 9. References

        Write in professional, clear, and understandable English.
        Avoid repeating the same information.
        """,

        expected_output=(
            "A detailed research report in Markdown format "
            "with all requested sections, evidence-based "
            "analysis, and clickable source URLs."
        ),

        agent=researcher
    )

    crew = Crew(
        agents=[researcher],
        tasks=[research_task],
        verbose=False
    )

    result = crew.kickoff()

    return str(result)
