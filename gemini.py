def summarize_document(text):
    prompt = f"""
    Summarize the following document in bullet points.

    Document:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


def generate_flashcards(text):
    prompt = f"""
    Create 10 flashcards from this document.

    Format:
    Q:
    A:

    Document:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


def generate_quiz(text):
    prompt = f"""
    Create 10 multiple choice questions with answers.

    Document:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text 