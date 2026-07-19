from config import llm

def write_report(topic, research_data):
    prompt = f"""
You are an expert research writer.

Write a professional research report on:

Topic:
{topic}

Research Information:
{research_data}

The report must contain:

1. Introduction
2. Important Concepts
3. Latest Developments
4. Advantages
5. Challenges
6. Future Scope
7. Conclusion

Use simple English.
"""

    response = llm.invoke(prompt)

    return response.content