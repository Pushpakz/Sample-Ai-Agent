import ollama

def generate_summary(data, software_name):
    prompt = f"""
    Give structured information about {software_name}:

    - Overview
    - Features
    - Use Cases
    - Latest Updates

    Data:
    {data}
    """

    response = ollama.chat(
        model='llama3',
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response['message']['content']