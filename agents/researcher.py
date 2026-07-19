from config import llm


def researcher(topic, search_results):

    prompt = f"""
You are an AI Research Expert.

Topic:
{topic}

Search Results:
{search_results}

Write a professional research report.

Include:

1. Introduction
2. Important Concepts
3. Latest Developments
4. Advantages
5. Challenges
6. Future Scope
7. Conclusion

Write in easy English with proper headings.
"""

    response = llm.invoke(prompt)

    # If response has .content
    if hasattr(response, "content"):

        content = response.content

        # If Gemini returns list
        if isinstance(content, list):

            final_text = ""

            for item in content:

                if isinstance(item, dict):

                    if item.get("type") == "text":
                        final_text += item.get("text", "")

            return final_text

        # If Gemini returns normal string
        return content

    return str(response)