# Mini-RAG System for Knowledge Base Answering

A simple Retrieval-Augmented Generation (RAG) system for answering questions based on Knowledge Base articles.

## Features

- **Embedding-based Retrieval**: Uses sentence transformers for semantic search
- **Answer Generation**: Generates answers from retrieved articles
- **Confidence Scoring**: Provides confidence scores for each answer
- **Open-source Embeddings**: Uses `all-MiniLM-L6-v2` model (no API keys required)

## Project Structure

```
Mini_RAG/
├── kb_articles/          # Knowledge Base articles (10 articles)
├── datasets/             # Email datasets (small and large)
│   ├── small_datasets.csv
│   └── large_datasets.csv
├── rag_system.py         # Main RAG system implementation
├── query_rag.py          # Script to run queries
├── process_datasets.py   # Script to analyze email datasets
├── requirements.txt      # Python dependencies
├── RESULTS_SUMMARY.md    # Results summary
└── README.md            # This file
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

**If you encounter installation errors**, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for solutions.

**Alternative (CPU-only, smaller download):**
```bash
# Install CPU-only PyTorch first (much smaller)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
# Then install other packages
pip install -r requirements-cpu.txt
```

2. Ensure KB articles are in the `kb_articles/` folder (already included)

## Usage

Run the query script to test the two required queries:

```bash
python query_rag.py
```

This will:
- Load all KB articles
- Create embeddings
- Query: "How do I configure automations in Hiver?"
- Query: "Why is CSAT not appearing?"
- Display results with retrieved articles, answers, and confidence scores
- Save results to `rag_results.json`

## Output Format

For each query, the system provides:
- **Retrieved Articles**: Top-k most relevant articles with similarity scores
- **Generated Answer**: Answer synthesized from retrieved articles
- **Confidence Score**: Numerical confidence (0-1) based on retrieval similarity

## Knowledge Base Articles

The system includes 10 KB articles covering:
1. Automation Setup
2. Automation Troubleshooting
3. CSAT Setup
4. CSAT Not Appearing (troubleshooting)
5. Email Assignment
6. Tagging System
7. Analytics Dashboard
8. Workflow Rules
9. SLA Management
10. Common Issues Troubleshooting

## Customization

### Using OpenAI for Answer Generation

To use OpenAI API for better answer generation, modify `query_rag.py`:

```python
result = rag.query("your question", top_k=3, use_llm=True)
```

You'll need to set your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key"
```

### Adjusting Retrieval

Change the number of retrieved articles:
```python
result = rag.query("your question", top_k=5)  # Retrieve top 5 articles
```

## Technical Details

- **Embedding Model**: `all-MiniLM-L6-v2` (384 dimensions)
- **Similarity Metric**: Cosine similarity
- **Confidence Calculation**: Weighted average of max and mean similarity scores

## Email Datasets

The project includes two email datasets:
- **small_datasets.csv**: 12 email records
- **large_datasets.csv**: 60 email records

Each dataset contains:
- `email_id`: Unique identifier
- `customer_id`: Customer identifier
- `subject`: Email subject
- `body`: Email body content
- `tag`: Issue/topic tag

To analyze the datasets:
```bash
python process_datasets.py
```

## Notes

- First run will download the embedding model (~80MB)
- Embeddings are cached in `embeddings.pkl` for faster subsequent runs
- The system uses extractive answer generation by default (no API calls needed)
- Results are saved to `rag_results.json` for programmatic access

