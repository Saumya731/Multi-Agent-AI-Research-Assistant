from config import llm

def planner(query):
    prompt = f"""
You are an AI Research Planner.

Create a research plan for the following topic.

Topic:
{query}

Provide:
1. Main Objective
2. Five Research Questions
3. Five Research Subtopics
"""

    response = llm.invoke(prompt)

    content = response.content
    if isinstance(content, list):
        return content[0]["text"]
    return content