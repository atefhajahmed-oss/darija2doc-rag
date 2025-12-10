# Darija2Doc RAG - Déploiement sur Vercel

## 📋 Étapes de déploiement

### 1. Préparer le projet
Les fichiers de configuration ont été créés :
- `vercel.json` : Configuration Vercel
- `.vercelignore` : Fichiers à ignorer
- `requirements.txt` : Dépendances mises à jour

### 2. Installer Vercel CLI
```bash
npm install -g vercel
```

### 3. Déployer sur Vercel

**Option A : Via le terminal**
```bash
cd c:\Users\atef\Desktop\wetransfer_darija2doc-rag_2025-12-10_1720\darija2doc-rag
vercel login
vercel --prod
```

**Option B : Via le site Vercel**
1. Allez sur https://vercel.com
2. Connectez-vous avec GitHub/GitLab/Bitbucket
3. Importez votre projet
4. Vercel détectera automatiquement les configurations

### 4. Configuration des variables (si nécessaire)
Dans le dashboard Vercel, ajoutez les variables d'environnement si vous en avez.

## ⚠️ Note importante
**Limitation des fonctionnalités audio sur Vercel:**
- La fonction de transcription audio (microphone) ne fonctionnera pas sur Vercel car elle nécessite `pyaudio` qui requiert des dépendances système natives
- Le chat texte fonctionnera parfaitement
- Pour l'audio, considérez plutôt :
  - **Railway** (supporte mieux les dépendances système)
  - **Hugging Face Spaces** (recommandé pour Gradio)
  - **Google Cloud Run** ou **AWS Lambda**

## 🚀 Alternative recommandée : Hugging Face Spaces

```bash
# Créer un compte sur https://huggingface.co
# Créer un nouveau Space (Gradio)
# Pousser votre code directement
```

Hugging Face Spaces est gratuit et parfaitement adapté pour Gradio avec toutes les fonctionnalités.
