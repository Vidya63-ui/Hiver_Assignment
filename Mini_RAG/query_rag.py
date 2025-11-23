"""
Script to query the RAG system with specific questions
"""

from rag_system import MiniRAG
import json
import sys

# Set UTF-8 encoding for Windows compatibility
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def print_results(result: dict):
    """Pretty print query results"""
    print("\n" + "="*80)
    print(f"QUERY: {result['query']}")
    print("="*80)
    
    print("\nRETRIEVED ARTICLES:")
    print("-" * 80)
    for i, article in enumerate(result['retrieved_articles'], 1):
        print(f"\n{i}. {article['title']}")
        print(f"   File: {article['filename']}")
        print(f"   Similarity Score: {article['similarity_score']:.4f}")
    
    print("\n\nGENERATED ANSWER:")
    print("-" * 80)
    print(result['answer'])
    
    print("\n\nCONFIDENCE SCORE:")
    print("-" * 80)
    print(f"{result['confidence_score']:.4f} ({result['confidence_score']*100:.2f}%)")
    print("\n" + "="*80 + "\n")


def main():
    # Initialize RAG system
    print("Initializing RAG system...")
    rag = MiniRAG(kb_folder="kb_articles")
    
    # Load KB articles and create embeddings
    rag.load_kb_articles()
    rag.create_embeddings()
    
    # Save embeddings for future use
    rag.save_embeddings()
    
    # Query 1: "How do I configure automations in Hiver?"
    print("\n" + "="*80)
    print("QUERY 1: How do I configure automations in Hiver?")
    print("="*80)
    result1 = rag.query("How do I configure automations in Hiver?", top_k=3)
    print_results(result1)
    
    # Query 2: "Why is CSAT not appearing?"
    print("\n" + "="*80)
    print("QUERY 2: Why is CSAT not appearing?")
    print("="*80)
    result2 = rag.query("Why is CSAT not appearing?", top_k=3)
    print_results(result2)
    
    # Save results to JSON file
    results = {
        'query_1': result1,
        'query_2': result2
    }
    
    with open('rag_results.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print("Results saved to rag_results.json")
    
    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Query 1 Confidence: {result1['confidence_score']:.4f} ({result1['confidence_score']*100:.2f}%)")
    print(f"Query 2 Confidence: {result2['confidence_score']:.4f} ({result2['confidence_score']*100:.2f}%)")
    print("="*80)


if __name__ == "__main__":
    main()

