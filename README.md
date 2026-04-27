# Project 7: Medical Note Structuring Assistant

An AI-powered tool for structuring unstructured clinical notes into standardized formats. Perfect for healthcare professionals, clinics, and medical documentation.

## Screenshot

![MedicalNote](MedicalNote.png)

## Features

- **Symptoms Extraction**: Identifies patient symptoms from notes
- **Diagnosis Suggestions**: Provides potential diagnoses based on symptoms
- **Medication Recommendations**: Suggests medications and treatments
- **Follow-up Instructions**: Generates follow-up care plans
- **Batch Processing**: Handles multiple notes via CSV upload
- **Structured Output**: JSON format for EMR integration
- **Consistent Schema**: Standardized format for downstream systems
- **Local Processing**: All analysis runs locally using Ollama LLMs - no external API dependencies

## Architecture

### Backend Components

1. **Medical Note Structurer** (`backend/main.py`)
   - Transforms unstructured medical notes
   - Extracts patient information
   - Organizes into standardized sections

2. **Clinical Data Extractor** (`backend/main.py`)
   - Chief complaint analysis
   - History of present illness
   - Assessment and plan generation

### Frontend Components

1. **Streamlit UI** (`frontend/app.py`)
   - User interface for note input
   - Results display and visualization
   - Export functionality

2. **Reusable Components** (`frontend/components.py`)
   - Modular UI elements
   - Consistent styling and layout

## Installation

### Prerequisites

- Python 3.8 or higher
- Ollama installed and running (for local LLM inference)

### Setup Steps

1. **Navigate to the project directory**:
   ```bash
   cd SchoolOfAI/Official/soai-07-medical-notes
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install and start Ollama** (if not already installed):
   ```bash
   # Install Ollama from https://ollama.com
   # Pull a model (llama2 is recommended)
   ollama pull llama2
   # Start Ollama service
   ollama serve
   ```

## Running the Application

### Backend API

1. **Start the FastAPI backend**:
   ```bash
   uvicorn backend.main:app --reload
   ```

2. **Access the API**: Navigate to `http://localhost:8000` for API documentation

### Frontend UI

1. **Start the Streamlit application** (in a new terminal):
   ```bash
   streamlit run frontend/app.py
   ```

2. **Open your browser**: Navigate to `http://localhost:8501`

## Usage

### 1. Input Medical Notes

- Paste unstructured clinical notes in the text area
- Or upload a CSV file with multiple notes
- Include patient information, symptoms, and observations

### 2. Structure Notes

- Click "Structure" to process the notes
- Wait for the AI to extract key information
- View the structured output

### 3. Review Results

- **Patient Information**: Extracted demographics and history
- **Chief Complaint**: Primary reason for visit
- **Assessment**: Clinical evaluation and diagnosis suggestions
- **Plan**: Treatment recommendations and follow-up instructions

### 4. Export Results

- Copy structured notes for EMR integration
- Export as JSON for downstream systems
- Save for future reference

## Workflow

```
Upload Notes → Backend API → Ollama LLM → Extract Information → Display Results
     ↓               ↓            ↓                ↓                  ↓
  Paste text     FastAPI      Call model      Extract symptoms,   Show to
  or CSV        endpoint     with prompt   diagnosis, plan    user
```

## Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root:

```env
OLLAMA_MODEL=llama2
OLLAMA_API_URL=http://localhost:11434/api/generate
```

### Ollama Models

The system supports any Ollama model. Recommended models:
- `llama2` - Good balance of speed and accuracy for medical analysis (default)

## Project Structure

```
soai-07-medical-notes/
├── backend/
│   └── main.py                  # FastAPI backend
├── frontend/
│   ├── app.py                    # Streamlit UI
│   └── components.py             # Reusable UI components
├── requirements.txt              # Python dependencies
└── README.md                   # This file
```

## Dependencies

- `fastapi` - Web API framework
- `uvicorn` - ASGI server
- `streamlit` - Web UI framework
- `pandas` - Data processing
- `requests` - HTTP client for Ollama API
- `python-dateutil` - Date/time parsing

## Troubleshooting

### Ollama Connection Issues

If you see connection errors:
1. Verify Ollama is running: `ollama list`
2. Check the API URL: `curl http://localhost:11434/api/generate`
3. Ensure the model is pulled: `ollama pull llama2`

### Backend API Issues

If the backend isn't responding:
1. Verify uvicorn is running: `ps aux | grep uvicorn`
2. Check the port isn't in use: `lsof -i :8000`
3. Review backend logs for errors

### Frontend Connection Issues

If the frontend can't connect to the backend:
1. Verify both services are running
2. Check the API URL in frontend/app.py
3. Ensure CORS is configured correctly

### Structuring Issues

If medical notes aren't being structured properly:
1. Check that the input notes are complete
2. Verify the LLM model is appropriate for medical analysis
3. Review the prompts in backend/main.py
4. Try with more specific or detailed notes

### CSV Upload Issues

If CSV upload isn't working:
1. Verify the CSV format matches expectations
2. Check that pandas is reading the file correctly
3. Review the upload functionality in the frontend

### Slow Performance

For faster processing:
1. Reduce note length if possible
2. Increase Ollama's GPU resources if available
3. Process notes individually rather than in batches

## Use Cases

- **Clinical Documentation**: Structure unstructured notes for EMR systems
- **Medical Research**: Extract key information from clinical notes
- **Patient Care**: Organize patient information for follow-up
- **Quality Assurance**: Standardize medical documentation
- **Training Data**: Create structured datasets from clinical notes

## Important Notes

- ⚠️ **Educational / prototype use only — not a certified medical device**
- All processing happens locally - no data is sent to external servers
- Analysis quality depends on the completeness of the notes
- Medical suggestions are AI-generated and should be reviewed by qualified healthcare professionals
- This tool provides structure but not medical advice
- Always verify AI-generated content with clinical guidelines

## License

This project is part of the School of AI curriculum.
