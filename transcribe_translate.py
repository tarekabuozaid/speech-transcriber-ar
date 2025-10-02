#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Speech Transcription and Translation Tool
تطبيق تحويل الكلام إلى نص وترجمته للعربية

This script records audio from microphone, transcribes it using Whisper,
and translates the result to Arabic using Google Translate.
"""

import os
import sys
import time
import sounddevice as sd
import soundfile as sf
import numpy as np
from faster_whisper import WhisperModel
from deep_translator import GoogleTranslator
import pandas as pd
from datetime import datetime

# Configuration
SAMPLE_RATE = 16000  # Whisper works best with 16kHz
CHANNELS = 1  # Mono
DURATION = 30  # Maximum recording duration in seconds
WHISPER_MODEL = os.getenv('WHISPER_MODEL', 'base')  # Use 'base' for faster processing

class SpeechTranscriber:
    def __init__(self):
        """Initialize the transcriber with Whisper model"""
        print("🔄 Loading Whisper model...")
        try:
            self.model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")
            print(f"✅ Whisper model '{WHISPER_MODEL}' loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading Whisper model: {e}")
            sys.exit(1)
        
        self.translator = GoogleTranslator(source='auto', target='ar')
        
    def list_audio_devices(self):
        """List available audio devices"""
        print("\n🎤 Available audio devices:")
        devices = sd.query_devices()
        for i, device in enumerate(devices):
            if device['max_input_channels'] > 0:
                print(f"  {i}: {device['name']} (Input channels: {device['max_input_channels']})")
    
    def record_audio(self, duration=None):
        """Record audio from microphone"""
        if duration is None:
            duration = DURATION
            
        print(f"\n🎙️  Recording for {duration} seconds...")
        print("   Speak now! (Press Ctrl+C to stop early)")
        
        try:
            # Record audio
            audio_data = sd.rec(
                int(duration * SAMPLE_RATE), 
                samplerate=SAMPLE_RATE, 
                channels=CHANNELS,
                dtype=np.float32
            )
            sd.wait()  # Wait until recording is finished
            
            print("✅ Recording completed!")
            return audio_data.flatten()
            
        except KeyboardInterrupt:
            print("\n⏹️  Recording stopped by user")
            return None
        except Exception as e:
            print(f"❌ Error during recording: {e}")
            return None
    
    def transcribe_audio(self, audio_data):
        """Transcribe audio using Whisper"""
        if audio_data is None or len(audio_data) == 0:
            return None, None
            
        print("🔄 Transcribing audio...")
        try:
            # Save temporary audio file
            temp_file = "temp_audio.wav"
            sf.write(temp_file, audio_data, SAMPLE_RATE)
            
            # Transcribe
            segments, info = self.model.transcribe(temp_file, language=None)
            
            # Combine all segments
            full_text = ""
            for segment in segments:
                full_text += segment.text + " "
            
            # Clean up temp file
            if os.path.exists(temp_file):
                os.remove(temp_file)
            
            detected_language = info.language if info else "unknown"
            return full_text.strip(), detected_language
            
        except Exception as e:
            print(f"❌ Error during transcription: {e}")
            return None, None
    
    def translate_text(self, text, source_lang=None):
        """Translate text to Arabic"""
        if not text or text.strip() == "":
            return ""
            
        print("🔄 Translating to Arabic...")
        try:
            if source_lang and source_lang != 'ar':
                translator = GoogleTranslator(source=source_lang, target='ar')
            else:
                translator = self.translator
                
            translated = translator.translate(text)
            return translated
        except Exception as e:
            print(f"❌ Error during translation: {e}")
            return f"[Translation Error: {e}]"
    
    def save_results(self, original_text, translated_text, detected_lang):
        """Save results to multiple formats"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save original text
        with open("output_original.txt", "w", encoding="utf-8") as f:
            f.write(f"Language: {detected_lang}\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Original Text:\n{original_text}\n")
        
        # Save Arabic translation
        with open("output_ar.txt", "w", encoding="utf-8") as f:
            f.write(f"Language: {detected_lang}\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Arabic Translation:\n{translated_text}\n")
        
        # Save SRT subtitle format
        with open("output.srt", "w", encoding="utf-8") as f:
            f.write("1\n")
            f.write("00:00:00,000 --> 00:00:05,000\n")
            f.write(f"{original_text}\n\n")
            f.write("2\n")
            f.write("00:00:05,000 --> 00:00:10,000\n")
            f.write(f"{translated_text}\n")
        
        # Save CSV format
        df = pd.DataFrame({
            'timestamp': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
            'detected_language': [detected_lang],
            'original_text': [original_text],
            'arabic_translation': [translated_text]
        })
        df.to_csv("output.csv", index=False, encoding="utf-8")
        
        print("✅ Results saved to:")
        print("   📄 output_original.txt")
        print("   📄 output_ar.txt") 
        print("   📄 output.srt")
        print("   📄 output.csv")

def main():
    """Main function"""
    print("🎤 Speech Transcription and Translation Tool")
    print("=" * 50)
    
    # Initialize transcriber
    transcriber = SpeechTranscriber()
    
    # List audio devices
    transcriber.list_audio_devices()
    
    # Get recording duration from user
    try:
        duration_input = input(f"\n⏱️  Enter recording duration in seconds (default: {DURATION}): ").strip()
        duration = int(duration_input) if duration_input else DURATION
    except ValueError:
        duration = DURATION
        print(f"Invalid input, using default duration: {duration} seconds")
    
    # Record audio
    audio_data = transcriber.record_audio(duration)
    
    if audio_data is not None:
        # Transcribe
        original_text, detected_lang = transcriber.transcribe_audio(audio_data)
        
        if original_text:
            print(f"\n📝 Detected Language: {detected_lang}")
            print(f"📝 Original Text: {original_text}")
            
            # Translate
            translated_text = transcriber.translate_text(original_text, detected_lang)
            print(f"🌍 Arabic Translation: {translated_text}")
            
            # Save results
            transcriber.save_results(original_text, translated_text, detected_lang)
            
        else:
            print("❌ No speech detected or transcription failed")
    else:
        print("❌ Recording failed")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)
