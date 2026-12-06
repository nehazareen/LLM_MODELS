🚀# Ollama Project

A collection of Python examples that generate Dockerfiles with AI language
models. The project includes one example for a local Ollama model and one for
Google Gemini.

## Examples

### Local LLM with Ollama

The script in `local_LLM/generate_Dockerfile.py` uses the Ollama Python client
and the `llama3.2:1b` model to generate a Dockerfile for a supplied programming
language.

### Hosted LLM with Google Gemini

The script in `generate_dockerfile_gemini.py` uses the Google Gen AI SDK and
Gemini to generate a Dockerfile for a supplied programming language. The default
model is `gemini-2.5-flash`, and it can be changed with `GEMINI_MODEL`.

## Prerequisites

- Python 3.10 or newer
- Ollama, when using the local example
- A Google AI API key, when using the hosted Gemini example

## Setup

From the project root, create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the dependencies for the local Ollama example:

```bash
pip install -r local_LLM/requirements.txt
```

Install the Google Gen AI SDK for the Gemini example:

```bash
pip install google-genai
```

### Configure Ollama

Install Ollama and start it, then pull the model used by the local example:

```bash
ollama pull llama3.2:1b
```

### Configure Gemini

Set the Google API key in your environment:

```bash
export GOOGLE_API_KEY="your-api-key"
```

Optionally select a different Gemini model:

```bash
export GEMINI_MODEL="gemini-2.5-flash"
```

## Usage

Generate a Dockerfile with Ollama:

```bash
python local_LLM/generate_Dockerfile.py
```

Enter a programming language when prompted, for example:

```text
Enter the programming language: Python
```

Generate a Dockerfile with Gemini:

```bash
python generate_dockerfile_gemini.py
```

Each script prints the generated Dockerfile to standard output.

## Project Structure

```text
.
|-- generate_dockerfile_gemini.py
|-- hosted_llm/
|-- local_LLM/
|   |-- generate_Dockerfile.py
|   `-- requirements.txt
`-- README.md
```
