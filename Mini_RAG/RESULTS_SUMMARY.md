# Mini-RAG System Results Summary

## System Overview

The Mini-RAG system successfully retrieves relevant Knowledge Base articles and generates answers with confidence scores for user queries.

## Query Results

### Query 1: "How do I configure automations in Hiver?"

**Retrieved Articles:**
1. **02_automation_troubleshooting** (Similarity: 0.7534)
2. **01_automation_setup** (Similarity: 0.7264)
3. **05_email_assignment** (Similarity: 0.5798)

**Answer:**
The system retrieved the automation troubleshooting guide as the top result, which includes information about configuring automations. The setup article (01_automation_setup) was also retrieved as the second result, providing step-by-step configuration instructions.

**Confidence Score:** 0.7333 (73.33%)

**Analysis:**
- Both automation-related articles were successfully retrieved
- The system correctly identified relevant content about automation configuration
- The troubleshooting article ranked slightly higher due to semantic similarity, but the setup article is also included

---

### Query 2: "Why is CSAT not appearing?"

**Retrieved Articles:**
1. **04_csat_not_appearing** (Similarity: 0.5897)
2. **03_csat_setup** (Similarity: 0.4972)
3. **07_analytics_dashboard** (Similarity: 0.2700)

**Answer:**
The system correctly retrieved the dedicated troubleshooting article for CSAT not appearing, which provides comprehensive troubleshooting steps including:
- CSAT not enabled
- No surveys sent
- Surveys not completed
- Dashboard filter issues
- Data sync delays
- Configuration issues

**Confidence Score:** 0.5485 (54.85%)

**Analysis:**
- The most relevant article (04_csat_not_appearing) was correctly identified
- Related articles (CSAT setup and analytics dashboard) were also retrieved
- The answer provides actionable troubleshooting steps

---

## System Performance

### Strengths
1. **Accurate Retrieval**: Both queries successfully retrieved the most relevant articles
2. **Semantic Understanding**: The embedding model correctly understands query intent
3. **Comprehensive Answers**: Full article content is provided for context
4. **Confidence Scoring**: Provides transparency about answer quality

### Technical Details
- **Embedding Model**: `all-MiniLM-L6-v2` (384 dimensions)
- **Similarity Metric**: Cosine similarity
- **Retrieval**: Top-3 articles per query
- **Answer Generation**: Extractive (full article content)

### Confidence Score Calculation
The confidence score is calculated as:
- 70% weight on maximum similarity score
- 30% weight on average similarity score of retrieved articles

This provides a balanced measure of how well the retrieved articles match the query.

## Files Generated

1. **rag_results.json**: Complete query results in JSON format
2. **embeddings.pkl**: Cached embeddings for faster subsequent runs
3. **RESULTS_SUMMARY.md**: This summary document

## Usage

To run the system:
```bash
python query_rag.py
```

To process email datasets:
```bash
python process_datasets.py
```

