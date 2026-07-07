# APPORT Assignment: Mixtral-ChatGroq Retrieval-Augmented Question-Answering System

## Overview

This project integrates the **Mixtral model** as the primary large language model (LLM) via the **ChatGroq** API for a retrieval-augmented question-answering system. The application allows users to query a PDF document interactively.

---

## Prerequisites

1. **API Key**: Ensure you have your **Groq API key** ready.
2. **Python Version**: Python 3.10 is required.

---

## Installation Steps

### 1. Paste Your Groq API Key
   - Before starting the application, make sure to paste your **Groq API key** into the designated environment variable or configuration file.

### 2. Set Up the Environment
   ```bash
   conda create -p env python=3.10
   conda activate ./env
   ```

### 3. Install Dependencies
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Application

### 1. Start the FastAPI Backend
   - Run the backend server using **Uvicorn**:
     ```bash
     uvicorn app:app --host 0.0.0.0 --port 8000 --reload
     ```

### 2. Launch the Gradio Interface
   - Start the Gradio interface:
     ```bash
     python gradio_app.py
     ```

### 3. Access the Gradio App
   - Open the local host URL provided by the `gradio_app.py` script in your browser. The URL typically looks like:
     ```
     http://127.0.0.1:<port>/
     ```

---

## Using the Application

1. **Enter Your Prompt**: 
   - In the Gradio interface, type your query or prompt in the input field.

2. **PDF Query**: 
   - Ensure your PDF document is correctly configured in the system. The application allows you to inquire about content from the uploaded PDF document.

3. **Receive Response**: 
   - The application will utilize the **Mixtral model** and the **ChatGroq** API to generate a response based on your query and the content of the PDF.

---

## Troubleshooting

- **Missing Dependencies**: If you encounter missing package errors, ensure all dependencies are installed from `requirements.txt`.
- **API Key Issues**: Double-check that your Groq API key is correctly set up and valid.
- **Port Conflicts**: If the default ports are in use, change the port in the commands:
  - For `uvicorn`: Use `--port <desired_port>`
  - For `gradio_app.py`: Update the port in the script.

---

## Notes

- **Flexibility**: You can extend this application by integrating additional retrieval or document-processing features.
- **Scalability**: Use this setup for small-scale testing. For production, consider deploying using Docker or a cloud service.

---

Let me know if you need more details or further customization!