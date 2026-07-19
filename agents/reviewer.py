from config import llm

def reviewer(report):

    prompt = f"""
You are a professional research paper reviewer.

Review the following research report.

Correct:

1. Grammar mistakes
2. Spelling mistakes
3. Repeated sentences
4. Formatting
5. Improve readability
6. Improve professionalism

Do not change the meaning.

Report:

{report}
"""

    response = llm.invoke(prompt)

    return response.content