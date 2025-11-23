"""
Mini-RAG System for Knowledge Base Answering
Uses embeddings for retrieval and generates answers with confidence scores
"""

import os
import json
import numpy as np
from typing import List, Dict, Tuple
from pathlib import Path
import pickle

try:
    from sentence_transformers import SentenceTransformer
    from sklearn.metrics.pairwise import cosine_similarity
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call(["pip", "install", "sentence-transformers", "scikit-learn"])
    from sentence_transformers import SentenceTransformer
    from sklearn.metrics.pairwise import cosine_similarity


class MiniRAG:
    def __init__(self, kb_folder: str = "kb_articles", model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the RAG system
        
        Args:
            kb_folder: Path to folder containing KB articles
            model_name: Name of the sentence transformer model
        """
        self.kb_folder = kb_folder
        self.model_name = model_name
        self.encoder = SentenceTransformer(model_name)
        self.articles = []
        self.embeddings = None
        self.article_metadata = []
        
    def load_kb_articles(self) -> List[Dict]:
        """Load all KB articles from the folder"""
        articles = []
        kb_path = Path(self.kb_folder)
        
        if not kb_path.exists():
            raise FileNotFoundError(f"KB folder not found: {self.kb_folder}")
        
        # Load all markdown files
        for file_path in sorted(kb_path.glob("*.md")):
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                articles.append({
                    'title': file_path.stem,
                    'filename': file_path.name,
                    'content': content,
                    'path': str(file_path)
                })
        
        self.articles = articles
        print(f"Loaded {len(articles)} KB articles")
        return articles
    
    def create_embeddings(self):
        """Create embeddings for all KB articles"""
        if not self.articles:
            self.load_kb_articles()
        
        print("Creating embeddings...")
        # Create embeddings for each article
        texts = []
        for article in self.articles:
            # Use title + content for embedding
            text = f"{article['title']}\n{article['content']}"
            texts.append(text)
        
        # Generate embeddings
        self.embeddings = self.encoder.encode(texts, show_progress_bar=True)
        print(f"Created embeddings of shape: {self.embeddings.shape}")
    
    def retrieve_articles(self, query: str, top_k: int = 3) -> List[Tuple[Dict, float]]:
        """
        Retrieve top-k most relevant articles for a query
        
        Args:
            query: User query string
            top_k: Number of articles to retrieve
            
        Returns:
            List of tuples (article_dict, similarity_score)
        """
        if self.embeddings is None:
            self.create_embeddings()
        
        # Encode query
        query_embedding = self.encoder.encode([query], show_progress_bar=False)
        
        # Calculate cosine similarity
        similarities = cosine_similarity(query_embedding, self.embeddings)[0]
        
        # Get top-k indices
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        # Return articles with similarity scores
        results = []
        for idx in top_indices:
            results.append((self.articles[idx], float(similarities[idx])))
        
        return results
    
    def generate_answer(self, query: str, retrieved_articles: List[Tuple[Dict, float]], 
                       use_llm: bool = False) -> Tuple[str, float]:
        """
        Generate answer from retrieved articles
        
        Args:
            query: User query
            retrieved_articles: List of (article, similarity_score) tuples
            use_llm: Whether to use LLM for answer generation (requires OpenAI API)
            
        Returns:
            Tuple of (answer, confidence_score)
        """
        if not retrieved_articles:
            return "No relevant articles found.", 0.0
        
        # Calculate confidence score based on similarity scores
        max_similarity = max(score for _, score in retrieved_articles)
        avg_similarity = np.mean([score for _, score in retrieved_articles])
        confidence = float((max_similarity * 0.7 + avg_similarity * 0.3))
        
        if use_llm:
            # Use OpenAI API for answer generation
            try:
                import openai
                # Combine retrieved articles
                context = "\n\n".join([
                    f"Article: {article['title']}\n{article['content']}"
                    for article, _ in retrieved_articles
                ])
                
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant that answers questions based on the provided knowledge base articles."},
                        {"role": "user", "content": f"Based on the following articles, answer this question: {query}\n\nArticles:\n{context}"}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                answer = response.choices[0].message.content
                return answer, confidence
            except Exception as e:
                print(f"LLM generation failed: {e}. Using extractive method instead.")
        
        # Extractive answer generation (fallback or default)
        # Use the most relevant article, but also incorporate information from other articles
        best_article = retrieved_articles[0][0]
        
        # Simple extractive answer - use the full content of the best matching article
        answer = f"Based on the article '{best_article['title']}':\n\n"
        answer += best_article['content']
        
        # Add reference to other articles if available
        if len(retrieved_articles) > 1:
            other_articles = [art['title'] for art, _ in retrieved_articles[1:min(3, len(retrieved_articles))]]
            if other_articles:
                answer += f"\n\n---\nAdditional relevant information may be found in: {', '.join(other_articles)}"
        
        return answer, confidence
    
    def query(self, question: str, top_k: int = 3, use_llm: bool = False) -> Dict:
        """
        Complete RAG pipeline: retrieve and generate answer
        
        Args:
            question: User question
            top_k: Number of articles to retrieve
            use_llm: Whether to use LLM for answer generation
            
        Returns:
            Dictionary with retrieved_articles, answer, and confidence_score
        """
        # Retrieve relevant articles
        retrieved = self.retrieve_articles(question, top_k=top_k)
        
        # Generate answer
        answer, confidence = self.generate_answer(question, retrieved, use_llm=use_llm)
        
        return {
            'query': question,
            'retrieved_articles': [
                {
                    'title': article['title'],
                    'filename': article['filename'],
                    'similarity_score': float(score)
                }
                for article, score in retrieved
            ],
            'answer': answer,
            'confidence_score': confidence
        }
    
    def save_embeddings(self, filepath: str = "embeddings.pkl"):
        """Save embeddings to disk for faster loading"""
        if self.embeddings is None:
            self.create_embeddings()
        
        data = {
            'embeddings': self.embeddings,
            'articles': self.articles,
            'model_name': self.model_name
        }
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
        print(f"Embeddings saved to {filepath}")
    
    def load_embeddings(self, filepath: str = "embeddings.pkl"):
        """Load embeddings from disk"""
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                data = pickle.load(f)
            self.embeddings = data['embeddings']
            self.articles = data['articles']
            self.model_name = data['model_name']
            print(f"Embeddings loaded from {filepath}")
        else:
            print(f"Embeddings file not found: {filepath}. Creating new embeddings...")
            self.create_embeddings()

