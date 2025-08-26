# Financial Document Analyzer

## Project Overview

A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents built with CrewAI.

## Getting Started

### 1\. Install Required Libraries

```sh
pip install -r requirements.txt
```

### 2\. Set up your LLM

This project uses a local LLM with Ollama. You can replace it with any other LLM provider supported by CrewAI.

  - **Download Ollama**: [https://ollama.com/](https://ollama.com/)
  - **Download a model**: `ollama run llama2`

### 3\. Run the Application

```sh
uvicorn main:app --reload
```

The application will be running at `http://localhost:8000`.

## API Documentation

### Analyze Financial Document

  - **Endpoint**: `/analyze`
  - **Method**: `POST`
  - **Description**: Analyzes a financial document (PDF) and provides comprehensive investment recommendations.
  - **Request Body**: `multipart/form-data`
      - `file`: The financial document in PDF format.
      - `query` (optional): A specific query for the analysis. Defaults to "Analyze this financial document for investment insights".
  - **Response**: A JSON object containing the analysis result.

**Example using cURL:**

```sh
curl -X POST "http://localhost:8000/analyze" \
-H "Content-Type: multipart/form-data" \
-F "file=@/path/to/your/document.pdf" \
-F "query=What are the key risks and investment opportunities in this document?"
```

## Bugs Found and Fixed

Here's a list of the bugs and inefficiencies I found and how I fixed them:

### 1\. Deterministic Bugs

  - **`requirements.txt`**:

      - **Bug**: Missing necessary packages like `uvicorn`, `python-dotenv`, `pypdf`, and `python-multipart`.
      - **Fix**: Added all the required packages to `requirements.txt`.
      - **Bug**: Outdated versions of `crewai` and `crewai-tools`.
      - **Fix**: Updated the packages to their latest stable versions.

  - **`tools.py`**:

      - **Bug**: `FinancialDocumentTool.read_data_tool` was an `async` function without using `await`.
      - **Fix**: Changed it to a regular synchronous function.
      - **Bug**: The code used a `Pdf` class which was not defined or imported.
      - **Fix**: Replaced it with `PdfReader` from the `pypdf` library.
      - **Bug**: The `InvestmentTool` and `RiskTool` were not implemented and returned placeholder strings.
      - **Fix**: Implemented basic functionality for these tools.

  - **`agents.py`**:

      - **Bug**: The `llm` variable was not defined or initialized.
      - **Fix**: Added code to initialize the LLM using `Ollama`.
      - **Bug**: The tools were passed as class methods instead of instances.
      - **Fix**: Changed `FinancialDocumentTool.read_data_tool` to `FinancialDocumentTool()`.

  - **`main.py`**:

      - **Bug**: The `run_crew` function had a hardcoded file path in its signature.
      - **Fix**: Removed the hardcoded path and passed the file path from the endpoint.
      - **Bug**: The crew was not using all the defined agents and tasks.
      - **Fix**: Expanded the crew to include all the agents and tasks in a sequential process.
      - **Bug**: The error handling for file cleanup was silent.
      - **Fix**: Added a print statement to log cleanup errors.

### 2\. Inefficient Prompts

  - **`agents.py` and `task.py`**:
      - **Bug**: The prompts, backstories, and goals for the agents were poorly written, unprofessional, and designed to produce bad results.
      - **Fix**: Rewrote all the prompts to be clear, professional, and goal-oriented. This ensures that the AI agents perform their tasks effectively.
      - **Bug**: The task descriptions and expected outputs were vague and unhelpful.
      - **Fix**: Rewrote the task descriptions to be specific and the expected outputs to be clear and measurable.

## Bonus Points (Future Improvements)

  - **Queue Worker Model**: To handle concurrent requests, you can integrate a task queue like Celery with Redis. This will allow the API to accept multiple requests and process them in the background, improving scalability and user experience.
  - **Database Integration**: You can use a database like PostgreSQL or MongoDB to store the analysis results, user data, and other relevant information. This will allow you to build more advanced features like historical analysis and user-specific recommendations.
