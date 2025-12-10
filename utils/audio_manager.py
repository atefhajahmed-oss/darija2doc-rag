import sounddevice as sd
import wave
import tempfile
import numpy as np
import speech_recognition as sr
import os
import re

class AudioManager:
    def __init__(self):
        print("🎤 Initialisation du gestionnaire audio...")
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        
        # Configurer pour mieux reconnaître la darija
        self.recognizer.pause_threshold = 0.8
        self.recognizer.phrase_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.5
        
    def record_audio(self, duration=5, samplerate=16000):
        """Enregistre l'audio depuis le microphone"""
        try:
            print(f"\n{'='*60}")
            print(f"🎤 ENREGISTREMENT AUDIO ({duration}s)")
            print(f"{'='*60}")
            
            print("1. Préparation de l'enregistrement...")
            audio_data = sd.rec(
                int(duration * samplerate),
                samplerate=samplerate,
                channels=1,
                dtype='float32'
            )
            
            print("2. Enregistrement en cours... parlez maintenant")
            sd.wait()
            
            print("3. Sauvegarde du fichier audio...")
            temp_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            
            with wave.open(temp_file.name, 'wb') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(samplerate)
                wf.writeframes((audio_data * 32767).astype(np.int16).tobytes())
            
            print(f"✅ Audio enregistré: {temp_file.name}")
            return temp_file.name
            
        except Exception as e:
            print(f"❌ Erreur enregistrement: {e}")
            return None
    
    def transcribe_darija(self, audio_path):
        """Transcrit l'audio en darija tunisienne - VERSION AMÉLIORÉE"""
        try:
            print(f"\n{'='*60}")
            print(f"🔊 TRANSCRIPTION AUDIO")
            print(f"{'='*60}")
            
            print("1. Chargement du fichier audio...")
            with sr.AudioFile(audio_path) as source:
                print("2. Ajustement au bruit ambiant...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
                
                print("3. Écoute de l'audio...")
                audio_data = self.recognizer.record(source)
                
                print("4. Transcription en cours...")
                
                # ESSAYER PLUSIEURS MÉTHODES
                transcription = self._try_multiple_recognition_methods(audio_data)
                
                if transcription:
                    return transcription
                else:
                    return "❌ Impossible de comprendre l'audio. Veuillez parler plus clairement en darija."
                    
        except Exception as e:
            error_msg = f"❌ Erreur transcription: {str(e)}"
            print(error_msg)
            return error_msg
    
    def _try_multiple_recognition_methods(self, audio_data):
        """Essaie plusieurs méthodes de reconnaissance"""
        methods = [
            self._try_arabic_standard,
            self._try_arabic_without_language,
            self._try_french_as_fallback,
        ]
        
        for method in methods:
            result = method(audio_data)
            if result and not result.startswith("❌"):
                return result
        
        return None
    
    def _try_arabic_standard(self, audio_data):
        """Essaie avec l'arabe standard"""
        try:
            print("  🔄 Méthode 1: Arabe standard (ar-AR)...")
            text = self.recognizer.recognize_google(audio_data, language='ar-AR')
            
            # Vérifier si c'est vraiment de l'arabe
            if self._is_arabic_text(text):
                print(f"  ✅ Succès: '{text[:50]}...'")
                return text
            else:
                print(f"  ⚠️  Texte non arabe détecté: '{text}'")
                return None
                
        except sr.UnknownValueError:
            print("  ❌ Méthode 1: Audio incompréhensible")
            return None
        except sr.RequestError as e:
            print(f"  ❌ Méthode 1: Erreur API: {e}")
            return None
    
    def _try_arabic_without_language(self, audio_data):
        """Essaie sans langue spécifiée (détection automatique)"""
        try:
            print("  🔄 Méthode 2: Détection automatique...")
            text = self.recognizer.recognize_google(audio_data)
            
            # Vérifier si c'est de l'arabe
            if self._is_arabic_text(text):
                print(f"  ✅ Succès: '{text[:50]}...'")
                return text
            else:
                print(f"  ⚠️  Texte détecté: '{text}' (pas arabe)")
                return None
                
        except sr.UnknownValueError:
            print("  ❌ Méthode 2: Audio incompréhensible")
            return None
        except sr.RequestError as e:
            print(f"  ❌ Méthode 2: Erreur API: {e}")
            return None
    
    def _try_french_as_fallback(self, audio_data):
        """Essaie en français comme fallback"""
        try:
            print("  🔄 Méthode 3: Français (fr-FR)...")
            text = self.recognizer.recognize_google(audio_data, language='fr-FR')
            
            # Si on obtient du français, on le retourne avec une note
            if text:
                print(f"  ⚠️  Français détecté: '{text}'")
                return f"[FRANÇAIS DÉTECTÉ] {text}"
                
        except sr.UnknownValueError:
            print("  ❌ Méthode 3: Audio incompréhensible")
            return None
        except sr.RequestError as e:
            print(f"  ❌ Méthode 3: Erreur API: {e}")
            return None
    
    def _is_arabic_text(self, text):
        """Vérifie si le texte contient des caractères arabes"""
        if not text:
            return False
        
        # Vérifier si au moins 30% des caractères sont arabes
        arabic_chars = sum(1 for c in text if '\u0600' <= c <= '\u06FF')
        total_chars = len(text.replace(' ', ''))
        
        if total_chars == 0:
            return False
        
        ratio = arabic_chars / total_chars
        return ratio > 0.3
    
    def transcribe_audio(self, audio_path):
        """Alias pour transcribe_darija"""
        return self.transcribe_darija(audio_path)
    
    def check_microphone(self):
        """Vérifie si le microphone fonctionne"""
        try:
            print("\n🔍 VÉRIFICATION DU MICROPHONE")
            print("-" * 40)
            
            devices = sd.query_devices()
            print(f"Périphériques audio détectés: {len(devices)}")
            
            for i, device in enumerate(devices):
                print(f"  [{i}] {device['name']} (inputs: {device['max_input_channels']})")
            
            default_mic = sd.default.device[0]
            if default_mic >= 0:
                print(f"\n✅ Microphone par défaut: {devices[default_mic]['name']}")
                
                # Test rapide
                print("🎤 Test vocal: Dites 'مرحبا' (bonjour)...")
                test_file = self.record_audio(duration=3)
                if test_file:
                    test_text = self.transcribe_darija(test_file)
                    if os.path.exists(test_file):
                        os.unlink(test_file)
                    
                    if test_text and not test_text.startswith("❌"):
                        print("✅ Test microphone: RÉUSSITE")
                        return True
                    else:
                        print("⚠️  Test microphone: La reconnaissance a échoué")
                        return True  # Le micro fonctionne, mais la reconnaissance échoue
                return True
            else:
                print("❌ Aucun microphone par défaut détecté")
                return False
                
        except Exception as e:
            print(f"❌ Erreur vérification microphone: {e}")
            return False


# ==================== TEST ====================
if __name__ == "__main__":
    print("🧪 TEST DU SYSTÈME AUDIO")
    print("=" * 70)
    
    audio_manager = AudioManager()
    
    # Vérifier le microphone
    if audio_manager.check_microphone():
        print("\n🎤 TEST D'ENREGISTREMENT ET TRANSCRIPTION")
        print("-" * 40)
        
        # Enregistrer
        audio_file = audio_manager.record_audio(duration=5)
        
        if audio_file:
            # Transcrire
            print("\n🔊 TRANSCRIPTION EN COURS...")
            result = audio_manager.transcribe_darija(audio_file)
            
            print(f"\n📝 RÉSULTAT: {result}")
            
            # Nettoyer
            if os.path.exists(audio_file):
                os.unlink(audio_file)
    else:
        print("\n❌ Veuillez connecter un microphone et réessayer.")