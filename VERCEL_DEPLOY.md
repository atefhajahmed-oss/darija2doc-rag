# 🚀 Déploiement sur Vercel - Instructions

## Étape 1 : Connexion à Vercel
Exécutez cette commande dans le terminal :
```bash
vercel login
```
Cela ouvrira votre navigateur pour vous connecter avec votre compte (GitHub, GitLab, ou email).

## Étape 2 : Déploiement
Une fois connecté, déployez avec :
```bash
vercel --prod
```

Répondez aux questions :
- **Set up and deploy?** → Yes
- **Which scope?** → Choisissez votre compte
- **Link to existing project?** → No
- **What's your project's name?** → darija2doc-rag (ou votre choix)
- **In which directory is your code located?** → ./
- **Want to override the settings?** → No

## Étape 3 : Obtenir votre URL
Après le déploiement (2-3 minutes), vous recevrez :
- **URL de production** : `https://darija2doc-rag-xxx.vercel.app`

Cette URL sera :
✅ Publique et accessible partout
✅ HTTPS sécurisé
✅ Permanente (pas de limite de 72h comme Gradio Share)

## ⚠️ Limitation importante
**Les fonctionnalités audio (microphone) ne fonctionneront PAS sur Vercel** car `pyaudio` nécessite des dépendances système natives.

## 🎯 Solution recommandée pour l'audio
Utilisez **Hugging Face Spaces** qui supporte parfaitement Gradio avec audio :
1. Créez un compte sur https://huggingface.co
2. Créez un nouveau Space (Type: Gradio)
3. Uploadez vos fichiers ou connectez votre repo Git
4. URL gratuite et permanente avec audio fonctionnel !

## 📝 Commandes rapides
```bash
# Se connecter
vercel login

# Déployer en production
vercel --prod

# Voir les logs
vercel logs

# Lister vos déploiements
vercel list
```
