"""
Backend API for Medical Note Structuring Assistant using LLaMA 2 via Ollama.

This FastAPI application accepts unstructured medical notes and transforms
them into organized, standardized formats including patient information,
chief complaint, history of present illness, assessment, and plan sections.
"""

from fastapi import FastAPI, Form, UploadFile, File
import pandas as pd
import requests
import json

app = FastAPI()
OLLAMA_TIMEOUT_SECONDS = 1800

OLLAMA_API_URL = "http://localhost:11434/api/generate"


def read_ollama_stream(response: requests.Response) -> str:
    """Read Ollama's streamed NDJSON chunks into one response string."""
    chunks = []
    for line in response.iter_lines(decode_unicode=True):
        if not line:
            continue
        data = json.loads(line)
        chunks.append(data.get("response", ""))
        if data.get("done"):
            break
    return "".join(chunks).strip()


def call_ollama(payload: dict) -> str:
    """Call Ollama with streaming enabled so long local generations stay alive."""
    streamed_payload = {**payload, "stream": True}
    with requests.post(
        OLLAMA_API_URL,
        json=streamed_payload,
        timeout=(10, OLLAMA_TIMEOUT_SECONDS),
        stream=True,
    ) as response:
        response.raise_for_status()
        return read_ollama_stream(response)

@app.post("/structure/")
def structure_note(text: str = Form(...)):
    """
    Transform unstructured medical notes into a standardized format.

    Uses LLaMA 2 to parse raw medical notes and organize them into
    standard clinical documentation sections.

    Args:
        text: Unstructured medical note text (from HTML form data)

    Returns:
        A dictionary containing the structured medical note
    """
    # Construct a detailed prompt requesting specific clinical sections
    # This ensures the LLM outputs a consistently organized medical note
    # with Patient Info, CC, HPI, Assessment, and Plan sections
    prompt = (
        "Transform this medical note into a structured format with these sections:\n"
        "1. Patient Information\n"
        "2. Chief Complaint (CC)\n"
        "3. History of Present Illness (HPI)\n"
        "4. Assessment\n"
        "5. Plan\n\n"
        f"Raw Note:\n{text}"
    )

    # Send the unstructured note to Ollama for processing.
    # The helper streams chunks from Ollama, then returns one complete note.
    result = call_ollama({
        "model": "llama2",  # LLaMA 2 for medical note structuring
        "prompt": prompt,   # Formatted prompt with sections requested
    })

    # Return the structured note to the frontend.
    return {"structured_note": result}

@app.post("/structure_csv/")
async def structure_csv(file: UploadFile = File(...)):
    """
    Process multiple medical notes from a CSV file.

    Reads a CSV file containing unstructured medical notes and
    processes each one into structured format.

    Args:
        file: A CSV file containing medical notes

    Returns:
        A dictionary with all structured notes
    """
    # Read the uploaded CSV file contents
    contents = await file.read()
    
    # Use io.BytesIO to read from the loaded memory bytes
    import io
    df = pd.read_csv(io.BytesIO(contents))

    # Initialize a list to store structured notes
    results = []

    # Process each note in the CSV file
    for _, row in df.iterrows():
        # Extract the note text from either 'note' or 'text' column
        # Fallback to converting entire row to string if neither found
        note = row.get('note', row.get('text', str(row)))

        # Send each note to Ollama for structuring.
        structured = call_ollama({
            "model": "llama2",  # LLaMA 2 for structuring
            "prompt": f"Structure this medical note: {note}",  # Concise prompt for batch
        })

        # Append the original and structured notes to results.
        results.append({
            "original": note,          # Original unstructured note
            "structured": structured,  # AI-structured output
        })

    # Return all structured notes for display on the frontend
    return {"results": results}
