# 🏥 Darija2Doc RAG - Assistant Médical Intelligent

## 📋 Description
Assistant médical intelligent basé sur l'IA qui comprend le dialecte marocain (Darija) et génère des rapports médicaux détaillés. Utilise RAG (Retrieval-Augmented Generation) avec embeddings sémantiques pour des réponses précises.

## ✨ Fonctionnalités
- 💬 **Chat Médical Texte** : Entrez vos symptômes en Darija ou en français
- 🎤 **Consultation Vocale** : Enregistrez vos symptômes vocalement
- 🤖 **IA Avancée** : RAG avec sentence-transformers et FAISS
- 📊 **Rapports Détaillés** : Diagnostics possibles, traitements recommandés, durée de traitement
- 🎨 **Interface Moderne** : Design professionnel avec Gradio

## 🛠️ Technologies
- **Gradio** : Interface web interactive
- **Sentence-Transformers** : Embeddings sémantiques (all-MiniLM-L6-v2)
- **FAISS** : Recherche vectorielle rapide
- **PyTorch** : Framework d'apprentissage profond
- **SpeechRecognition** : Transcription audio
- **Sounddevice** : Capture audio

## 📦 Installation

### Prérequis
- Python 3.8+
- pip

### Étapes

1. **Cloner le repository**
```bash
git clone https://github.com/VOTRE_USERNAME/darija2doc-rag.git
cd darija2doc-rag
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Lancer l'application**
```bash
python app.py
```

L'application sera accessible sur `http://localhost:7860`

## 🚀 Déploiement

### Option 1: Gradio Share (Simple et Rapide)
```bash
# L'app est déjà configurée avec share=True
python app.py
# Un lien public https://xxxxx.gradio.live sera généré (valide 72h)
```

### Option 2: Hugging Face Spaces (Recommandé)
1. Créez un compte sur [Hugging Face](https://huggingface.co)
2. Créez un nouveau Space (Type: Gradio)
3. Uploadez les fichiers ou connectez votre repo GitHub
4. URL permanente et gratuite !

### Option 3: Vercel
```bash
npm install -g vercel
vercel login
vercel --prod
```
⚠️ Note: Les fonctionnalités audio ne fonctionneront pas sur Vercel

## 📁 Structure du Projet
```
darija2doc-rag/
├── app.py                      # Application principale Gradio
├── requirements.txt            # Dépendances Python
├── knowledge/
│   └── medical_cases.json      # Base de connaissances médicales
├── utils/
│   ├── __init__.py
│   ├── audio_manager.py        # Gestion de l'audio
│   ├── medical_generator.py    # Génération de rapports
│   ├── rag_medical.py          # Système RAG
│   └── text_processor.py       # Traitement du texte Darija
├── vercel.json                 # Config Vercel
└── .vercelignore              # Fichiers ignorés par Vercel
```

## 💡 Utilisation

### Chat Texte
1. Ouvrez l'onglet "💬 Chat Médical"
2. Entrez vos symptômes en Darija ou français
   - Exemple: "عندي صداع و حمى" (J'ai mal à la tête et de la fièvre)
3. Cliquez sur "Générer le Rapport"
4. Consultez le rapport médical détaillé

### Consultation Vocale
1. Ouvrez l'onglet "🎤 Consultation Vocale"
2. Cliquez sur le microphone pour enregistrer
3. Décrivez vos symptômes vocalement
4. Le système transcrit et génère automatiquement un rapport

## 🎯 Exemples de Requêtes
- "عندي الم في البطن" (J'ai mal au ventre)
- "حس بواحد الصداع قوي" (Je ressens un fort mal de tête)
- "كنسعل و عندي حرارة" (Je tousse et j'ai de la fièvre)
- "عندي وجع فالظهر" (J'ai mal au dos)

## ⚠️ Avertissement
Cet assistant est un outil d'information uniquement et ne remplace pas une consultation médicale professionnelle. Consultez toujours un médecin qualifié pour un diagnostic et un traitement appropriés.

## 📄 Licence
MIT License

## 👨‍💻 Auteur
Votre Nom

## 🤝 Contribution
Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou soumettre une pull request.

## 📧 Contact
Pour toute question, contactez : votre.email@example.com
