import ollama

PROMPT = """
Generate an ideal Dockerfile for {language} using best practices.
Return only the Dockerfile, without a description.
Include:
- Base image
- Installing dependencies
- Setting the working directory
- Adding source code
- Running the application
"""

def generate_dockerfile(language):
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "user",
                "content": PROMPT.format(language=language),
            }
        ],
    )
    return response["message"]["content"]

if __name__ == "__main__":
    language = input("Enter the programming language: ")
    dockerfile = generate_dockerfile(language)
    print("\nGenerated Dockerfile:\n")
    print(dockerfile)
