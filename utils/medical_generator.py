# medical_generator.py - VERSION SIMPLE SANS POURCENTAGES
from rag_medical import MedicalRAGSystem

class MedicalGenerator:
    def __init__(self, text_processor):
        print("🔄 Initialisation du générateur de rapports IA...")
        self.text_processor = text_processor
        self.rag_system = MedicalRAGSystem()
        print("✅ Générateur IA RAG prêt!")
    
    def generate_report(self, user_text):
        """Génère un rapport médical avec IA RAG"""
        try:
            print(f"\n{'='*60}")
            print(f"🤖 GÉNÉRATION DU RAPPORT")
            print(f"{'='*60}")
            print(f"📥 Texte utilisateur: '{user_text}'")
            
            # 1. Traiter le texte
            processed_data = self.text_processor.process(user_text)
            print(f"📤 Traduction: '{processed_data['translated']}'")
            print(f"🔍 Symptômes détectés: {processed_data['symptoms']}")
            
            # 2. Recherche RAG
            similar_cases = []
            if processed_data["translated"] and not processed_data["translated"].startswith("Erreur"):
                rag_query = f"{processed_data['translated']} {' '.join(processed_data['symptoms'])}"
                similar_cases = self.rag_system.search_simple_cases(rag_query, k=3)
                print(f"🤖 Cas similaires: {len(similar_cases)}")
            
            # 3. Construire le rapport
            report = self._build_report(user_text, processed_data, similar_cases)
            
            print(f"\n✅ Rapport généré")
            return report
            
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return self._error_report(str(e))
    
    def _build_report(self, original_text, processed_data, similar_cases):
        """Construit le rapport médical"""
        
        # Formatage des symptômes
        symptoms_list = processed_data['symptoms']
        if symptoms_list:
            symptoms_text = '\n'.join([f"- {symptom}" for symptom in symptoms_list])
        else:
            symptoms_text = "Aucun symptôme spécifique détecté"
        
        # Construction du rapport
        report = f"""# RAPPORT MÉDICAL

## Description du patient

**Symptômes décrits (Darija) :**  
{original_text}

**Traduction en français :**  
{processed_data['translated']}

**Symptômes détectés :**  
{symptoms_text}

"""
        
        # Section des correspondances
        if similar_cases:
            report += "\n## Correspondances médicales\n\n"
            
            for i, case in enumerate(similar_cases, 1):
                # Niveau d'urgence
                if case["urgency"] == "high":
                    niveau = "🔴 NIVEAU ÉLEVÉ"
                elif case["urgency"] == "medium":
                    niveau = "🟡 NIVEAU MODÉRÉ"
                else:
                    niveau = "🟢 NIVEAU FAIBLE"
                
                report += f"""### {i}. {case['diagnostic']} {case['icon']}

**Niveau d'urgence :** {niveau}
**Symptômes associés :** {', '.join(case['symptoms'])}
**Conseils :**  
{case['advice']}

"""
            
            # Recommandation
            report += "\n**Recommandation :**\n\n"
            
            urgences = [case["urgency"] for case in similar_cases]
            if "high" in urgences:
                report += "🔴 **Consultation urgente recommandée**\n- Contactez les urgences (190)\n- Consultez rapidement un médecin\n"
            elif "medium" in urgences:
                report += "🟡 **Consultation recommandée**\n- Prenez rendez-vous avec votre médecin\n- Surveillez vos symptômes\n"
            else:
                report += "🟢 **Surveillance à domicile**\n- Repos et hydratation\n- Consultez si les symptômes persistent\n"
        
        else:
            report += """\n## Aucune correspondance spécifique

**Conseil général :**  
- Consultez votre médecin pour un diagnostic précis  
- Surveillez l'évolution de vos symptômes  
- En cas d'aggravation, contactez un professionnel de santé  

"""
        
        # Pied de page
        report += """

---
*Document généré automatiquement - Aide au diagnostic*  
*Ne remplace pas une consultation médicale professionnelle*
"""
        
        return report
    
    def _error_report(self, error_message):
        """Génère un rapport d'erreur"""
        return f"""# ❌ ERREUR

Une erreur est survenue lors de la génération du rapport.

**Détails :** {error_message[:100]}

**Veuillez :**
1. Vérifier votre saisie
2. Réessayer avec des termes simples
3. Consulter directement un médecin si nécessaire

---
*Système Darija2Doc*
"""