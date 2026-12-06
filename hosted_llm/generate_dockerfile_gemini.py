import os
from google import genai

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

PROMPT = """Generate an ideal Dockerfile for {language} using best practices.
Include:
- A base image
- Dependency installation
- A working directory
- Source code
- The command to run the application

Return only the Dockerfile, without explanation.
"""

def generate_dockerfile(language: str) -> str:
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=PROMPT.format(language=language),
    )
    return response.text or ""

if __name__ == "__main__":
    language = input("Enter the programming language: ").strip()
    dockerfile = generate_dockerfile(language)
    print("\nGenerated Dockerfile:\n")
    print(dockerfile)
