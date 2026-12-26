
import os
from langchain_openai import ChatOpenAI


def main():

    # Step 1: Check whether the OpenAI API key is configured
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError(
            "OPENAI_API_KEY is not configured. "
            "Please set your API key before running."
        )

    # Step 2: Initialize LangChain ChatOpenAI
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )

    # Step 3: Define the prompt
    prompt = """
    Suggest exactly 5 healthy breakfast ideas.

    Consider the following definition of healthy:
    - Include protein and dietary fibre.
    - Prefer whole grains, vegetables, fruits and nutritious ingredients.
    - Keep added sugar and unhealthy fats low.
    - Suggest balanced and practical breakfast options.

    Output requirements:
    - Provide exactly 5 ideas.
    - Use numbered format (1 to 5).
    - Each idea must be on a single line.
    - Do not include any introduction or preamble.
    - Do not include explanations.
    - Return only the 5 breakfast ideas.
    """

    # Step 4: Invoke the model
    reply = llm.invoke(prompt)

    # Assignment learning exercise:
    # Uncomment the next line to inspect the complete AIMessage object.
    # print(reply)

    # Step 5: Print only the generated response text
    print(reply.content)


if __name__ == "__main__":
    main()
