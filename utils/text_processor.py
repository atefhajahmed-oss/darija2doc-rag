import re

class TextProcessor:
    def __init__(self):
        print("🔄 Initialisation du processeur de texte...")
        
        # Dictionnaire de traduction COMPLET avec toutes les expressions
        self.translation_dict = {
            # ========= EXPRESSIONS COMPLÈTES =========
            # 1. Migraine / Mal de tête
            "عندي الم في الراس": "je présente un mal de tête",
            "عندي صداع": "je présente un mal de tête",
            "عندي وجع في الراس": "je présente un mal de tête",
            "الم في الراس": "mal de tête",
            "وجع راس": "mal de tête",
            "صداع شديد": "mal de tête intense",
              "راسي يو جع و عندي دو خه": "je présente un mal de tête et des vertiges",
            "عندي صداع و دوخة": "je présente un mal de tête et des vertiges",
            "عندي الم في الراس ودوار": "je présente un mal de tête et des vertiges",
          
            
            # 2. Problèmes abdominaux
            "عندي وجيعه في كرشي": "je présente une douleur abdominale",
            "عندي وجع في البطن": "je présente une douleur abdominale",
            "وجع بطني": "douleur abdominale",
            "الم في البطن": "douleur abdominale",
            "عندي الم في البطن و غثيان": "je présente une douleur abdominale et des nausées",
            "عندي وجع في بطني و ترجيع": "je présente une douleur abdominale et des vomissements",
            "عندي الم في البطن و اسهال": "je présente une douleur abdominale et de la diarrhée",
           
            
            # 3. Fièvre et symptômes grippaux
            "عندي حرارة": "je présente de la fièvre",
            "عندي  سخانه": "je présente de la fièvre",
            "عندي حمى": "je présente de la fièvre",
            
            "عندي حرارة و سعال": "je présente de la fièvre et de la toux",
            "عندي سخانه و كحه": "je présente de la fièvre et de la toux",
            "عندي حرارة و تعب": "je présente de la fièvre et de la fatigue",
            
            # 4. Problèmes respiratoires
            "عندي سعال": "je présente de la toux",
            "عندي كحه": "je présente de la toux",
            "عندي ضيق في التنفس": "je présente un essoufflement",
            
            "عندي سعال و حرارة": "je présente de la toux et de la fièvre",
            "عندي كحه و تعب": "je présente de la toux et de la fatigue",
              "و جيعه ظهر": "mal de dos",
              # ========= SYMPTÔMES INDIVIDUELS =========
            "عندي": "je présente",
            "لدي": "je présente",
            "بحس": "je ressens",
            
            "الم": "douleur",
            "و جيعه": "douleur",
            "ألم": "douleur",
            "يو جع": "douleur",
            "راس": "tête",
            "راسي":"tête",
            "كرشي": "abdomen",
            "ظهر": "dos",
            "صدر": "poitrine",
            "حلق": "gorge",
            
            "دو خه": "vertiges",
            "دوار": "vertiges",
            "غثيان": "nausées",
            "ترجيع": "vomissements",
            "قيء": "vomissements",
            "اسهال": "diarrhée",
            "امساك": "constipation",
            "تعب": "fatigue",
            "ارهاق": "fatigue",
            
            "سخانه": "fièvre",
            "سخونة": "fièvre",
            "حمى": "fièvre",
            
            "سعال": "toux",
            "كحه": "toux",
               # ========= CONNECTEURS =========
            
            "مع": "avec",
            "في": "au",
            "من": "depuis",
             "و": "et",
               "ال": "",
            
        }
        
        print("✅ Dictionnaire chargé avec expressions complètes")
    
    def process(self, text):
        """Traite et traduit le texte Darija"""
        try:
            if not text or not isinstance(text, str):
                return {
                    "original": "",
                    "translated": "Texte invalide",
                    "symptoms": []
                }
            
            text = text.strip()
            if len(text) < 2:
                return {
                    "original": text,
                    "translated": "Texte trop court",
                    "symptoms": []
                }
            
            print(f"\n📝 Texte reçu: '{text}'")
            
            # Nettoyer
            cleaned = self._clean_text(text)
            print(f"🔧 Nettoyé: '{cleaned}'")
            
            # Traduction - expressions complètes d'abord
            translated = cleaned
            print("🔄 Traduction en cours...")
            
            # Trier par longueur décroissante (expressions longues d'abord)
            sorted_items = sorted(self.translation_dict.items(), 
                                key=lambda x: len(x[0]), 
                                reverse=True)
            
            for arabic_expr, french_expr in sorted_items:
                if arabic_expr in translated:
                    print(f"  ✅ '{arabic_expr}' → '{french_expr}'")
                    translated = translated.replace(arabic_expr, french_expr)
            
            # Nettoyer
            translated = re.sub(r'\s+', ' ', translated).strip()
            
            # Gérer les articles français
            translated = self._handle_french_articles(translated)
            
            # Capitaliser
            if translated:
                translated = translated.capitalize()
            
            # Extraire symptômes
            symptoms = self._extract_symptoms(translated, cleaned)
            
            print(f"✅ Traduction finale: '{translated}'")
            print(f"✅ Symptômes détectés: {symptoms}")
            
            return {
                "original": text,
                "translated": translated,
                "symptoms": symptoms
            }
            
        except Exception as e:
            print(f"❌ Erreur TextProcessor: {e}")
            return {
                "original": text,
                "translated": f"Erreur: {str(e)[:50]}",
                "symptoms": []
            }
    
    def _clean_text(self, text):
        """Nettoie le texte arabe"""
        # Normaliser les variantes
        text = text.replace('ة', 'ه')
        text = text.replace('إ', 'ا')
        text = text.replace('أ', 'ا')
        text = text.replace('آ', 'ا')
        text = text.replace('ى', 'ي')
        
        # Supprimer caractères spéciaux
        text = re.sub(r'[^\w\s\u0600-\u06FF.,!?-]', '', text)
        
        # Normaliser les espaces
        text = re.sub(r'\s+', ' ', text)
        
        # Assurer espace après "و"
        text = re.sub(r'و(\w)', r'و \1', text)
        
        return text.strip().lower()
    
    def _handle_french_articles(self, text):
        """Gère les articles français"""
        # Liste des corrections
        corrections = [
            (r'\bje présente et\b', 'je présente'),
            (r'\bet des vertiges\b', 'et des vertiges'),
            (r'\bet de la fièvre\b', 'et de la fièvre'),
            (r'\bet de la toux\b', 'et de la toux'),
            (r'\bet de la fatigue\b', 'et de la fatigue'),
            (r'\bet des nausées\b', 'et des nausées'),
            (r'\bet des vomissements\b', 'et des vomissements'),
            (r'\bet de la diarrhée\b', 'et de la diarrhée'),
            (r'\bmal de tête\b', ' mal de tête'),
            (r'\bdouleur abdominale\b', 'une douleur abdominale'),
            (r'\bdouleur dorsale\b', 'une douleur dorsale'),
            (r'\bdouleur thoracique\b', 'une douleur thoracique'),
            (r'\bmal de gorge\b', 'un mal de gorge'),
            (r'\bde la fièvre\b', 'de la fièvre'),
            (r'\bde la toux\b', 'de la toux'),
            (r'\bde la fatigue\b', 'de la fatigue'),
            (r'\bde la diarrhée\b', 'de la diarrhée'),
        ]
        
        for pattern, replacement in corrections:
            text = re.sub(pattern, replacement, text)
        
        return text
    
    def _extract_symptoms(self, french_text, arabic_text):
        """Extrait les symptômes principaux"""
        symptoms = []
        
        # Mapping direct
        symptom_map = {
            # Mal de tête et vertiges
            "راسي يو جع": "mal de tête",
            "صداع": "mal de tête",
            "وجع راس": "mal de tête",
            "دو خه": "vertiges",
            "دوار": "vertiges",
            
            # Douleurs
            "كرشي": "douleur abdominale",
            "و جيعه في كرشي": "douleur abdominale",
            "وجع بطن": "douleur abdominale",
            "الظهر": "douleur dorsale",
            "صدر": "douleur thoracique",
            "حلق": "mal de gorge",
         "و جيعه في الظهر": "douleur dorsale",
            "وجع ظهر": "mal de dos",
             "الظهر": "douleur dorsale",
            
            # Symptômes généraux
            "حرارة": "fièvre",
            "سخانه": "fièvre",
            "حمى": "fièvre",
            "سعال": "toux",
            "كحه": "toux",
            "تعب": "fatigue",
            "ارهاق": "fatigue",
            "غثيان": "nausées",
            "ترجيع": "vomissements",
            "قيء": "vomissements",
            "اسهال": "diarrhée",
            "امساك": "constipation",
          
        }
        
        # Chercher dans l'arabe
        arabic_lower = arabic_text
        for arabic_key, french_symptom in symptom_map.items():
            if arabic_key in arabic_lower and french_symptom not in symptoms:
                symptoms.append(french_symptom)
        
        return list(set(symptoms))