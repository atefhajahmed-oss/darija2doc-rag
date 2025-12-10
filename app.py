#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import gradio as gr
import sys
import os

# Ajouter utils au path
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from text_processor import TextProcessor
from medical_generator import MedicalGenerator
from audio_manager import AudioManager

class Darija2Doc:
    def __init__(self):
        print("🚀 Initialisation du système médical avec audio...")
        self.text_processor = TextProcessor()
        self.medical_generator = MedicalGenerator(self.text_processor)
        self.audio_manager = AudioManager()
        print("✅ Système prêt avec module audio!")
    
    def process_text(self, text_input):
        """Traite le texte et retourne un rapport médical"""
        try:
            # Validation
            if not text_input or not isinstance(text_input, str):
                return "❌ Veuillez entrer des symptômes valides."
            
            text_input = text_input.strip()
            if len(text_input) < 3:
                return "❌ Texte trop court."
            
            print(f"📝 Traitement texte: {text_input[:50]}...")
            
            # Générer le rapport
            report = self.medical_generator.generate_report(text_input)
            
            return report
            
        except Exception as e:
            return f"❌ Erreur: {str(e)[:100]}"
    
    def process_audio(self, audio_file):
        """Traite l'audio et génère un rapport"""
        try:
            if audio_file is None:
                return "❌ Aucun fichier audio fourni."
            
            print("🎤 Début de la transcription audio...")
            
            # Transcription
            transcribed_text = self.audio_manager.transcribe_audio(audio_file)
            
            if transcribed_text.startswith("❌"):
                return f"## ❌ ERREUR AUDIO\n\n{transcribed_text}"
            
            print(f"📝 Texte transcrit: {transcribed_text}")
            
            # Traiter le texte transcrit
            return self.process_text(transcribed_text)
            
        except Exception as e:
            return f"❌ Erreur traitement audio: {str(e)[:100]}"

def main():
    # Initialiser
    app = Darija2Doc()
    
    # CSS personnalisé pour design chatbot dashboard
    custom_css = """
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif !important;
    }
    
    body {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .gradio-container {
        background: transparent !important;
    }
    
    /* Dashboard Header avec animation */
    .dashboard-header {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        margin-bottom: 30px;
        position: relative;
        overflow: hidden;
    }
    
    .dashboard-header::before {
        content: '🏥';
        position: absolute;
        font-size: 200px;
        opacity: 0.1;
        right: -50px;
        top: -50px;
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-20px) rotate(5deg); }
    }
    
    .main-title {
        color: white;
        font-size: 3.5em;
        font-weight: 800;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: slideInDown 0.8s ease;
    }
    
    @keyframes slideInDown {
        from { opacity: 0; transform: translateY(-30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .subtitle {
        color: #e0e7ff;
        font-size: 1.4em;
        margin-top: 10px;
        font-weight: 400;
    }
    
    .badge-container {
        display: flex;
        gap: 15px;
        justify-content: center;
        margin-top: 20px;
        flex-wrap: wrap;
    }
    
    .status-badge {
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
        padding: 10px 20px;
        border-radius: 20px;
        color: white;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        animation: fadeIn 1s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Style Chatbot */
    .chat-container {
        background: white;
        border-radius: 20px;
        box-shadow: 0 15px 50px rgba(0,0,0,0.2);
        padding: 30px;
        margin: 20px 0;
        position: relative;
    }
    
    .chat-header {
        display: flex;
        align-items: center;
        gap: 15px;
        padding-bottom: 20px;
        border-bottom: 2px solid #f0f0f0;
        margin-bottom: 20px;
    }
    
    .chat-avatar {
        width: 50px;
        height: 50px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .chat-info h3 {
        margin: 0;
        color: #2d3748;
        font-size: 1.3em;
    }
    
    .chat-info p {
        margin: 5px 0 0 0;
        color: #718096;
        font-size: 0.9em;
    }
    
    .status-online {
        width: 12px;
        height: 12px;
        background: #48bb78;
        border-radius: 50%;
        display: inline-block;
        margin-left: 10px;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    /* Input Section Style */
    .input-box {
        background: linear-gradient(135deg, #f6f8fb 0%, #e9ecef 100%);
        padding: 30px;
        border-radius: 15px;
        border: 2px dashed #cbd5e0;
        transition: all 0.3s ease;
    }
    
    .input-box:hover {
        border-color: #667eea;
        transform: translateY(-2px);
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.2);
    }
    
    /* Message bubbles style */
    .message-user {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 20px 20px 5px 20px;
        margin: 10px 0;
        max-width: 80%;
        float: right;
        clear: both;
        box-shadow: 0 3px 10px rgba(102, 126, 234, 0.3);
    }
    
    .message-bot {
        background: #f7fafc;
        color: #2d3748;
        padding: 15px 20px;
        border-radius: 20px 20px 20px 5px;
        margin: 10px 0;
        max-width: 80%;
        float: left;
        clear: both;
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    
    /* Buttons Style */
    button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        padding: 15px 30px !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        font-size: 1.1em !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
    }
    
    button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.6) !important;
    }
    
    /* Quick Reply Buttons */
    .quick-reply {
        background: white !important;
        color: #667eea !important;
        border: 2px solid #667eea !important;
        padding: 10px 20px !important;
        margin: 5px !important;
        border-radius: 25px !important;
        font-size: 0.95em !important;
        transition: all 0.2s ease !important;
    }
    
    .quick-reply:hover {
        background: #667eea !important;
        color: white !important;
        transform: scale(1.05) !important;
    }
    
    /* Info Cards */
    .info-card {
        background: linear-gradient(135deg, #fff5f5 0%, #fed7d7 100%);
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #fc8181;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(252, 129, 129, 0.2);
    }
    
    .success-card {
        background: linear-gradient(135deg, #f0fff4 0%, #c6f6d5 100%);
        border-left-color: #48bb78;
        box-shadow: 0 4px 15px rgba(72, 187, 120, 0.2);
    }
    
    .warning-card {
        background: linear-gradient(135deg, #fffaf0 0%, #feebc8 100%);
        border-left-color: #ed8936;
        box-shadow: 0 4px 15px rgba(237, 137, 54, 0.2);
    }
    
    /* Textarea Enhancement */
    textarea {
        font-size: 1.1em !important;
        border: 2px solid #e2e8f0 !important;
        border-radius: 15px !important;
        padding: 15px !important;
        transition: all 0.3s ease !important;
    }
    
    textarea:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1) !important;
        transform: scale(1.01);
    }
    
    /* Output Section */
    .output-area {
        background: white;
        border-radius: 15px;
        padding: 30px;
        min-height: 500px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        position: relative;
        color: #000000 !important;
    }
    
    .output-area * {
        color: #000000 !important;
    }
    
    .output-area h1, .output-area h2, .output-area h3, .output-area h4 {
        color: #1a202c !important;
        font-weight: 700;
    }
    
    .output-area p, .output-area li, .output-area span, .output-area div {
        color: #2d3748 !important;
    }
    
    .output-area strong {
        color: #000000 !important;
        font-weight: 700;
    }
    
    /* Loading Animation */
    .loading {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid #f3f3f3;
        border-top: 3px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Feature Cards */
    .feature-card {
        background: white;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
        cursor: pointer;
        border: 2px solid transparent;
    }
    
    .feature-card:hover {
        border-color: #667eea;
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .feature-icon {
        font-size: 3em;
        margin-bottom: 15px;
        display: block;
    }
    
    /* Stats Dashboard */
    .stats-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 20px;
        margin: 20px 0;
    }
    
    .stat-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    .stat-number {
        font-size: 2.5em;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Footer */
    .footer-premium {
        background: linear-gradient(135deg, #2d3748 0%, #1a202c 100%);
        color: white;
        padding: 30px;
        border-radius: 20px;
        margin-top: 30px;
        text-align: center;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }
    
    .emergency-alert {
        background: linear-gradient(135deg, #fc8181 0%, #f56565 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        font-weight: 700;
        font-size: 1.2em;
        text-align: center;
        animation: pulse-alert 2s ease-in-out infinite;
        box-shadow: 0 5px 20px rgba(245, 101, 101, 0.4);
    }
    
    @keyframes pulse-alert {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.02); }
    }
    """
    
    # Interface Gradio avec design chatbot dashboard
    with gr.Blocks(title="FERML_IA - Assistant Médical Intelligent") as demo:
        
        # Dashboard Header avec emojis et animations
        gr.HTML("""
            <div class="dashboard-header">
                <h1 class="main-title">🏥 FERML_IA Medical Assistant</h1>
                <p class="subtitle">✨ Intelligence Artificielle Médicale Avancée ✨</p>
                <div class="badge-container">
                    <span class="status-badge">🤖 IA Active</span>
                    <span class="status-badge">🔒 100% Sécurisé</span>
                    <span class="status-badge">⚡ Réponse Instantanée</span>
                    <span class="status-badge">🌍 Multilingue</span>
                </div>
            </div>
        """)
        
        # Stats Dashboard
        gr.HTML("""
            <div class="stats-container">
                <div class="stat-card">
                    <div class="stat-number">24/7</div>
                    <p style="color: #718096; margin: 5px 0;">⏰ Disponibilité</p>
                </div>
                <div class="stat-card">
                    <div class="stat-number">99%</div>
                    <p style="color: #718096; margin: 5px 0;">🎯 Précision</p>
                </div>
                <div class="stat-card">
                    <div class="stat-number">50+</div>
                    <p style="color: #718096; margin: 5px 0;">🏥 Cas Médicaux</p>
                </div>
                <div class="stat-card">
                    <div class="stat-number">2</div>
                    <p style="color: #718096; margin: 5px 0;">🌐 Langues</p>
                </div>
            </div>
        """)
        
        # Onglets avec style chatbot
        with gr.Tabs():
            
            # Onglet 1: Mode Texte - Style Chatbot
            with gr.TabItem("💬 Chat Médical", elem_id="chat-tab"):
                with gr.Row():
                    with gr.Column(scale=1):
                        # Chat Header
                        gr.HTML("""
                            <div class="chat-header">
                                <div class="chat-avatar">🤖</div>
                                <div class="chat-info">
                                    <h3>Dr. FERML AI <span class="status-online"></span></h3>
                                    <p>💚 En ligne - Prêt à vous aider</p>
                                </div>
                            </div>
                        """)
                        
                        gr.HTML("""
                            <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); 
                                        padding: 20px; border-radius: 15px; margin: 15px 0;
                                        border-left: 4px solid #0284c7;">
                                <h3 style="margin: 0 0 10px 0; color: #0c4a6e;">
                                    👋 Bienvenue dans votre consultation virtuelle!
                                </h3>
                                <p style="margin: 5px 0; color: #075985;">
                                    🩺 Je suis votre assistant médical IA
                                </p>
                                <p style="margin: 5px 0; color: #075985;">
                                    💬 Décrivez-moi vos symptômes en détail
                                </p>
                            </div>
                        """)
                        
                        # Input Box
                        gr.Markdown("### 📝 Décrivez vos symptômes")
                        text_input = gr.Textbox(
                            label="",
                            placeholder="💬 Exemple: عندي الم في البطن و حمى منذ يومين...\n✍️ Exemple: J'ai mal à l'estomac et de la fièvre depuis 2 jours...",
                            lines=5,
                            max_lines=10,
                            elem_classes="input-box"
                        )
                        
                        text_btn = gr.Button(
                            "🚀 Analyser mes symptômes",
                            variant="primary",
                            size="lg"
                        )
                        
                        # Quick Replies avec emojis
                        gr.HTML("""
                            <div style="margin: 20px 0;">
                                <h4 style="color: #2d3748; margin-bottom: 15px;">
                                    ⚡ Réponses Rapides - Cliquez pour utiliser
                                </h4>
                            </div>
                        """)
                        
                        with gr.Row():
                            btn1 = gr.Button("🤢 Mal au ventre", size="sm", elem_classes="quick-reply")
                            btn2 = gr.Button("🤕 Maux de tête", size="sm", elem_classes="quick-reply")
                        with gr.Row():
                            btn3 = gr.Button("😷 Fièvre et toux", size="sm", elem_classes="quick-reply")
                            btn4 = gr.Button("😵 Vertiges", size="sm", elem_classes="quick-reply")
                        
                        btn1.click(lambda: "عندي وجيعه في كرشي", outputs=text_input)
                        btn2.click(lambda: "راسي يوجع بزاف", outputs=text_input)
                        btn3.click(lambda: "عندي سخانه و كحه", outputs=text_input)
                        btn4.click(lambda: "عندي دوخه", outputs=text_input)
                        
                        # Info Card
                        gr.HTML("""
                            <div class="success-card" style="margin-top: 20px;">
                                <h4 style="margin: 0 0 10px 0; color: #22543d;">
                                    💡 Conseils pour une meilleure analyse
                                </h4>
                                <ul style="margin: 5px 0; padding-left: 20px; color: #2f855a;">
                                    <li>📍 Décrivez précisément vos symptômes</li>
                                    <li>⏰ Mentionnez la durée des symptômes</li>
                                    <li>🌡️ Indiquez l'intensité (légère/modérée/sévère)</li>
                                    <li>💊 Mentionnez tout traitement en cours</li>
                                </ul>
                            </div>
                        """)
                    
                    with gr.Column(scale=2):
                        # Chat Output Section
                        gr.HTML("""
                            <div class="chat-header">
                                <div class="chat-avatar">📋</div>
                                <div class="chat-info">
                                    <h3>Rapport Médical Détaillé</h3>
                                    <p>🔍 Analyse IA en temps réel</p>
                                </div>
                            </div>
                        """)
                        
                        text_output = gr.Markdown(
                            value="""
                            <div style="text-align: center; padding: 80px 40px; color: #a0aec0;">
                                <div style="font-size: 4em; margin-bottom: 20px;">🩺</div>
                                <h2 style="color: #2d3748; margin-bottom: 15px;">En attente de votre consultation</h2>
                                <p style="font-size: 1.1em; line-height: 1.6;">
                                    💬 Décrivez vos symptômes dans le chat<br>
                                    🚀 Cliquez sur "Analyser" pour obtenir un diagnostic<br>
                                    📊 Recevez un rapport médical détaillé instantanément
                                </p>
                                <div style="margin-top: 30px; padding: 20px; background: #f7fafc; border-radius: 10px; display: inline-block;">
                                    <p style="margin: 0; color: #4a5568;">⏱️ Temps d'analyse moyen: <strong style="color: #667eea;">2-3 secondes</strong></p>
                                </div>
                            </div>
                            """,
                            elem_classes="output-area"
                        )
                
                text_btn.click(app.process_text, text_input, text_output)
            
            # Onglet 2: Mode Audio
            with gr.TabItem("🎤 Consultation Vocale", elem_id="audio-tab"):
                with gr.Row():
                    with gr.Column(scale=1):
                        # Audio Header
                        gr.HTML("""
                            <div class="chat-header">
                                <div class="chat-avatar">🎙️</div>
                                <div class="chat-info">
                                    <h3>Assistant Vocal IA <span class="status-online"></span></h3>
                                    <p>🔊 Parlez naturellement en Darija</p>
                                </div>
                            </div>
                        """)
                        
                        gr.HTML("""
                            <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); 
                                        padding: 25px; border-radius: 15px; margin: 15px 0;
                                        border-left: 4px solid #f59e0b; text-align: center;">
                                <div style="font-size: 3em; margin-bottom: 10px;">🎤</div>
                                <h3 style="margin: 0 0 10px 0; color: #92400e;">
                                    Consultation Vocale Activée
                                </h3>
                                <p style="margin: 5px 0; color: #b45309;">
                                    Cliquez sur le micro et parlez clairement
                                </p>
                            </div>
                        """)
                        
                        gr.Markdown("### 🎙️ Enregistrement vocal")
                        audio_input = gr.Audio(
                            sources=["microphone"],
                            type="filepath",
                            label="Appuyez pour parler"
                        )
                        
                        audio_btn = gr.Button(
                            "🎯 Transcrire et Analyser",
                            variant="primary",
                            size="lg"
                        )
                        
                        # Audio Tips
                        gr.HTML("""
                            <div class="info-card" style="margin-top: 20px;">
                                <h4 style="margin: 0 0 15px 0; color: #c53030;">
                                    🎯 Guide d'utilisation audio
                                </h4>
                                <div style="background: white; padding: 15px; border-radius: 10px; margin: 10px 0;">
                                    <p style="margin: 8px 0; color: #2d3748; display: flex; align-items: center; gap: 10px;">
                                        <span style="font-size: 1.5em;">🎤</span>
                                        <strong>Étape 1:</strong> Cliquez sur le micro
                                    </p>
                                    <p style="margin: 8px 0; color: #2d3748; display: flex; align-items: center; gap: 10px;">
                                        <span style="font-size: 1.5em;">🗣️</span>
                                        <strong>Étape 2:</strong> Parlez clairement (3-10 sec)
                                    </p>
                                    <p style="margin: 8px 0; color: #2d3748; display: flex; align-items: center; gap: 10px;">
                                        <span style="font-size: 1.5em;">⏸️</span>
                                        <strong>Étape 3:</strong> Arrêtez l'enregistrement
                                    </p>
                                    <p style="margin: 8px 0; color: #2d3748; display: flex; align-items: center; gap: 10px;">
                                        <span style="font-size: 1.5em;">🚀</span>
                                        <strong>Étape 4:</strong> Cliquez sur "Transcrire"
                                    </p>
                                </div>
                            </div>
                        """)
                        
                        gr.HTML("""
                            <div class="warning-card" style="margin-top: 15px;">
                                <h4 style="margin: 0 0 10px 0; color: #c05621;">⚠️ Points importants</h4>
                                <ul style="margin: 5px 0; padding-left: 20px; color: #9c4221;">
                                    <li>🌐 Connexion Internet requise</li>
                                    <li>🔇 Évitez les bruits de fond</li>
                                    <li>🎯 Parlez distinctement</li>
                                    <li>🔒 Données sécurisées et privées</li>
                                </ul>
                            </div>
                        """)
                    
                    with gr.Column(scale=2):
                        # Audio Output
                        gr.HTML("""
                            <div class="chat-header">
                                <div class="chat-avatar">📊</div>
                                <div class="chat-info">
                                    <h3>Résultat de l'Analyse Vocale</h3>
                                    <p>🎙️ Transcription + Diagnostic IA</p>
                                </div>
                            </div>
                        """)
                        
                        audio_output = gr.Markdown(
                            value="""
                            <div style="text-align: center; padding: 80px 40px; color: #a0aec0;">
                                <div style="font-size: 4em; margin-bottom: 20px;">🎤</div>
                                <h2 style="color: #2d3748; margin-bottom: 15px;">Prêt pour votre consultation vocale</h2>
                                <p style="font-size: 1.1em; line-height: 1.6;">
                                    🎙️ Enregistrez votre message vocal<br>
                                    🤖 L'IA transcrira et analysera automatiquement<br>
                                    📋 Obtenez un diagnostic détaillé en quelques secondes
                                </p>
                                <div style="margin-top: 30px;">
                                    <div style="display: inline-block; background: #ebf8ff; padding: 15px 30px; border-radius: 10px; margin: 10px;">
                                        <p style="margin: 0; color: #2c5282;">
                                            <span style="font-size: 1.5em;">🗣️</span><br>
                                            <strong>Parlez naturellement</strong><br>
                                            en Darija
                                        </p>
                                    </div>
                                    <div style="display: inline-block; background: #f0fff4; padding: 15px 30px; border-radius: 10px; margin: 10px;">
                                        <p style="margin: 0; color: #22543d;">
                                            <span style="font-size: 1.5em;">⚡</span><br>
                                            <strong>Analyse rapide</strong><br>
                                            2-5 secondes
                                        </p>
                                    </div>
                                </div>
                            </div>
                            """,
                            elem_classes="output-area"
                        )
                
                audio_btn.click(app.process_audio, audio_input, audio_output)
        
        # Footer Premium avec emojis
        gr.HTML("""
            <div class="footer-premium">
                <div class="emergency-alert" style="margin-bottom: 20px;">
                    🚨 URGENCE MÉDICALE: COMPOSEZ LE 190 IMMÉDIATEMENT 🚨
                </div>
                
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin: 20px 0;">
                    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px;">
                        <div style="font-size: 2em; margin-bottom: 10px;">⚕️</div>
                        <h4 style="margin: 5px 0;">Aide au Diagnostic</h4>
                        <p style="font-size: 0.9em; opacity: 0.8;">Assistance médicale IA</p>
                    </div>
                    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px;">
                        <div style="font-size: 2em; margin-bottom: 10px;">🔒</div>
                        <h4 style="margin: 5px 0;">100% Confidentiel</h4>
                        <p style="font-size: 0.9em; opacity: 0.8;">Vos données sont protégées</p>
                    </div>
                    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px;">
                        <div style="font-size: 2em; margin-bottom: 10px;">⚡</div>
                        <h4 style="margin: 5px 0;">Disponible 24/7</h4>
                        <p style="font-size: 0.9em; opacity: 0.8;">À votre service H24</p>
                    </div>
                </div>
                
                <div style="margin-top: 25px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.2);">
                    <p style="margin: 5px 0; opacity: 0.7;">⚠️ Cet outil est une aide au diagnostic, pas un remplacement de consultation médicale</p>
                    <p style="margin: 15px 0 5px 0; opacity: 0.6;">© 2025 FERML_IA • Propulsé par l'Intelligence Artificielle 🤖</p>
                </div>
            </div>
        """)
        
    
    print("🌐 Création d'un lien public...")
    print("🎤 Testez le mode audio avec: 'عندي الم في البطن'")
    demo.launch(share=True, css=custom_css)

if __name__ == "__main__":
    main()