# rag_medical.py - VERSION IA AVEC FILTRAGE

import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
from typing import List, Dict

class MedicalRAGSystem:
    def __init__(self):
        print("🔄 Chargement du modèle d'embedding...")
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
        self.knowledge_base = self._create_knowledge_base()
        self.index = self._build_index()
        print("✅ Système IA avec filtrage initialisé!")
    
    def _create_knowledge_base(self):
        """Base de connaissances avec tagging de symptômes"""
        return [
            {
                "id": 1,
                "symptoms": ["mal de tête", "céphalée", "vertiges", "nausées",],
                "primary_symptoms": ["mal de tête", "céphalée"],  # Symptômes PRINCIPAUX
                "embedding_text": "migraine céphalée mal de tête vertiges nausées photophobie",
                "diagnostic": "Migraine/Céphalée", 
                "advice": """1. Reposez-vous dans un endroit calme et sombre
2. Hydratez-vous abondamment
3. Évitez les écrans et lumières vives
4. Appliquez une compresse froide sur le front
5. Consultez si les douleurs persistent""",
                "urgency": "medium",
                "icon": "🤕"
            },
            {
                "id": 2,
                "symptoms": ["fièvre", "toux", "fatigue", "frissons", "gorge irritée"],
                "primary_symptoms": ["fièvre", "toux"],  # Symptômes PRINCIPAUX
                "embedding_text": "grippe syndrome grippal fièvre toux fatigue frissons",
                "diagnostic": "Syndrome grippal", 
                "advice": """1. Repos au lit et hydratation
2. Paracétamol pour la fièvre
3. Mesurez votre température régulièrement
4. Consultez si fièvre > 39°C""",
                "urgency": "low",
                "icon": "🤒"
            },
            {
                "id": 3,
                "symptoms": ["douleur abdominale", "douleur ventre", "nausées", "vomissements", "diarrhée"],
                "primary_symptoms": ["douleur abdominale", "douleur ventre"],  # Symptômes PRINCIPAUX
                "embedding_text": "troubles digestifs douleur abdominale ventre nausées vomissements diarrhée",
                "diagnostic": "Troubles digestifs",
                "advice": """1. Diète hydrique pendant 24h
2. Repos digestif
3. Alimentation légère ensuite
4. Consultez en cas de déshydratation""",
                "urgency": "medium",
                "icon": "🤢"
            },
            {
                "id": 4,
                "symptoms": ["douleur thoracique", "essoufflement", "difficulté respiratoire"],
                "primary_symptoms": ["douleur thoracique", "essoufflement"],  # Symptômes PRINCIPAUX
                "embedding_text": "urgence cardiaque douleur thoracique poitrine essoufflement respiration difficulté",
                "diagnostic": "URGENCE - Consultation immédiate",
                "advice": "APPEL URGENCES 190 IMMÉDIAT\nNe conduisez pas vous-même\nRestez calme",
                "urgency": "high",
                "icon": "🚨"
            },
        {
                "id": 5,
                "symptoms": ["douleur dorsale", "mal de dos", "douleur lombaire"],
                "primary_symptoms": ["douleur dorsale", "mal de dos"],
                "embedding_text": "mal de dos douleur dorsale lombaire lombalgie",
                "diagnostic": "Mal de dos / Lombalgie", 
                "advice": """1. Repos relatif et évitez les mouvements brusques
2. Appliquez du chaud sur la zone douloureuse
3. Évitez de porter des charges lourdes
4. Faites des étirements doux
5. Consultez si la douleur persiste""",
                "urgency": "medium",
                "icon": "🦴"
            }
        ]
    
    def _build_index(self):
        """Construit l'index FAISS à partir des textes d'embedding"""
        texts = [case["embedding_text"] for case in self.knowledge_base]
        
        if texts:
            embeddings = self.embedder.encode(texts)
            index = faiss.IndexFlatL2(embeddings.shape[1])
            index.add(np.array(embeddings))
            return index
        return None
    
    def search_with_symptom_filter(self, query: str, user_symptoms: List[str], k: int = 3, similarity_threshold: float = 0.2):
        """
        Recherche IA + filtrage par symptômes
        
        Args:
            query: Texte de l'utilisateur
            user_symptoms: Liste des symptômes détectés
            k: Nombre maximum de résultats
            similarity_threshold: Seuil de similarité minimum
        """
        print(f"🔍 Recherche IA avec filtrage - Symptômes: {user_symptoms}")
        
        if not self.index or not user_symptoms:
            return []
        
        try:
            # 1. Recherche sémantique avec IA
            query_embedding = self.embedder.encode([query])
            distances, indices = self.index.search(query_embedding, len(self.knowledge_base))
            
            # 2. Filtrer par symptômes
            filtered_results = []
            
            for i, idx in enumerate(indices[0]):
                if idx >= len(self.knowledge_base):
                    continue
                    
                case = self.knowledge_base[idx].copy()
                case_symptoms = case["symptoms"]
                case_primary = case.get("primary_symptoms", case_symptoms)
                
                # Calculer la similarité sémantique (convertir distance en score)
                distance = distances[0][i]
                semantic_score = 1.0 / (1.0 + distance)  # Convert distance to similarity score
                
                # Calculer l'overlap des symptômes
                common_symptoms = set(user_symptoms).intersection(set(case_symptoms))
                common_primary = set(user_symptoms).intersection(set(case_primary))
                
                # Score basé sur les symptômes
                if user_symptoms:
                    symptom_score = len(common_symptoms) / len(user_symptoms)
                else:
                    symptom_score = 0
                
                # Score bonus pour les symptômes principaux
                primary_score = len(common_primary) * 0.3
                
                # Score total combiné
                total_score = (semantic_score * 0.4) + (symptom_score * 0.4) + (primary_score * 0.2)
                
                print(f"  Cas: {case['diagnostic']}")
                print(f"    Score sémantique: {semantic_score:.2f}")
                print(f"    Score symptômes: {symptom_score:.2f}")
                print(f"    Symptômes communs: {common_symptoms}")
                print(f"    Score total: {total_score:.2f}")
                
                # Filtrer par seuil
                if total_score >= similarity_threshold or len(common_primary) > 0:
                    case["total_score"] = total_score
                    case["semantic_score"] = semantic_score
                    case["symptom_score"] = symptom_score
                    case["common_symptoms"] = list(common_symptoms)
                    case["common_primary"] = list(common_primary)
                    filtered_results.append(case)
            
            # 3. Trier par score total
            filtered_results.sort(key=lambda x: x["total_score"], reverse=True)
            
            # 4. Limiter aux k meilleurs
            final_results = filtered_results[:k]
            
            print(f"📊 Résultats après filtrage: {len(final_results)} cas")
            return final_results
            
        except Exception as e:
            print(f"❌ Erreur recherche: {e}")
            return []
    
    # Méthode de compatibilité
    def search_simple_cases(self, query, user_symptoms=None, k=3):
        """Alias pour compatibilité avec votre code existant"""
        if user_symptoms is None:
            # Extraire les symptômes de la query si non fournis
            user_symptoms = []
            query_lower = query.lower()
            symptom_keywords = {
                "mal de tête": ["mal de tête", "céphalée", "migraine", "tête"],
                "fièvre": ["fièvre", "chaud", "température"],
                "toux": ["toux", "tousser"],
                "vertiges": ["vertiges", "vertige", "étourdissement"],
                "nausées": ["nausées", "nausée"],
                "douleur abdominale": ["ventre", "abdomen", "estomac", "bide"]
            }
            
            for symptom, keywords in symptom_keywords.items():
                if any(keyword in query_lower for keyword in keywords):
                    user_symptoms.append(symptom)
        
        return self.search_with_symptom_filter(query, user_symptoms, k)