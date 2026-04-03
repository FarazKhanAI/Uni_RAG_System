# UET Mardan University Rules Q&A System

A RAG (Retrieval-Augmented Generation) based question-answering system that allows students and faculty to ask natural language questions about university rules, policies, admission criteria, fee structure, and examinations. The system retrieves relevant information from the university prospectus PDF and generates accurate answers using Mistral AI.

## Features

- **Natural language Q&A** – Ask questions like "What is the admission criteria?" or "What is the late fee policy?"
- **Context‑aware answers** – Uses a vector database (ChromaDB) to retrieve the most relevant text chunks.
- **Chat memory** – Remembers the conversation history (up to 40 messages).
- **Irrelevant question filtering** – Rejects off‑topic questions (sports, weather, etc.) politely.
- **Web interface** – Clean, chat‑style UI built with Streamlit.
- **New chat button** – Reset the conversation at any time.

## Tech Stack

| Component | Technology |
|-----------|------------|
| LLM & Embeddings | Mistral AI (mistral-large-latest, mistral-embed) |
| Vector Database | ChromaDB |
| Orchestration | LangChain |
| UI | Streamlit |
| Language | Python 3.11 |

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/uet-rules-qa.git
cd uet-rules-qa
```

### 2. Create and activate Conda environment
```bash
conda create -n uet_qa python=3.11 -y
conda activate uet_qa
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up API keys
Create a `.env` file in the project root with your Mistral API key:
```
MISTRAL_API_KEY=your_mistral_api_key_here
```

### 5. Build the vector database (run once)
Place your university prospectus PDF as `UG-Porspectus-2024-25.pdf` in the project folder, then run:
```bash
python createDB.py
```
This will split the PDF into chunks, generate embeddings, and store them in `chroma_db/`.

### 6. Launch the application
```bash
streamlit run UIcode.py
```
The app will open in your default browser at `http://localhost:8501`.

## Project Structure

```
.
├── createDB.py            # Builds ChromaDB from the PDF
├── code.py                # Core logic (retrieval + LLM + memory)
├── UIcode.py              # Streamlit user interface
├── requirements.txt       # Python dependencies
├── .env                   # API keys (ignored by git)
├── chroma_db/             # Vector database (ignored)
├── UG-Porspectus-2024-25.pdf
└── README.md
```

## Usage

- Type your question in the chat input box.
- The system will search the prospectus and provide an answer along with the source chunks.
- Use the **New Chat** button in the sidebar to clear the conversation history.
- The assistant only answers questions related to university rules; off‑topic questions will be politely rejected.

## Example Questions

- *What is the minimum attendance required for exams?*
- *How is merit calculated for admission?*
- *What is the late fee submission policy?*
- *How many semesters are there in the BS program?*

## Customization

- **Chunk size & overlap** – Edit `createDB.py` (default: `chunk_size=1500`, `overlap=300`).
- **Number of retrieved chunks** – Change `k` in `code.py` (default: `k=6`).
- **LLM model** – Replace `mistral-large-latest` with `mistral-small-latest` for faster responses.

## Troubleshooting

- **`MISTRAL_API_KEY not found`** – Ensure `.env` exists and contains the key.
- **ChromaDB telemetry warnings** – Set environment variable `CHROMA_TELEMETRY=False` or ignore (harmless).
- **No answers found** – The PDF may not contain that information; try rephrasing the question.

## License

This project is for academic use as part of a BS AI research proposal.

## Authors

Faraz Khan -  University of Engineering and Applied Sciences, Swat (UEAS)
