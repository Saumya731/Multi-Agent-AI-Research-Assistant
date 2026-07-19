from config import llm


def summarizer(research_report):

    prompt = f"""
You are an AI Summarizer.

Summarize the following research report.

Rules:

1. Maximum 10 bullet points.
2. Easy English.
3. Mention only important information.
4. Keep it concise.

Research Report:

{research_report}
"""

    response = llm.invoke(prompt)

    if hasattr(response, "content"):

        content = response.content

        if isinstance(content, list):

            final_text = ""

            for item in content:

                if isinstance(item, dict):

                    if item.get("type") == "text":
                        final_text += item.get("text", "")

            return final_text

        return content

    return str(response)