#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Real-time Speech Transcription and Translation Tool
تطبيق تحويل الكلام إلى نص وترجمته للعربية في الوقت الفعلي

This script continuously records audio in 5-second chunks, transcribes each chunk
using Whisper, and translates the result to Arabic in real-time.
"""

import os
import sys
import time
import signal
import threading
import sounddevice as sd
import soundfile as sf
import numpy as np
from faster_whisper import WhisperModel
from deep_translator import GoogleTranslator
from datetime import datetime

# Configuration
SAMPLE_RATE = 16000  # Whisper works best with 16kHz
CHANNELS = 1  # Mono
CHUNK_DURATION = 5  # Process every 5 seconds
WHISPER_MODEL = os.getenv('WHISPER_MODEL', 'base')  # Use 'base' for faster processing

class StreamTranscriber:
    def __init__(self):
        """Initialize the stream transcriber"""
        self.running = False
        self.detected_language = None
        self.language_detected = False
        
        print("🔄 Loading Whisper model for streaming...")
        try:
            self.model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")
            print(f"✅ Whisper model '{WHISPER_MODEL}' loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading Whisper model: {e}")
            sys.exit(1)
        
        self.translator = GoogleTranslator(source='auto', target='ar')
        
        # Initialize output files
        self.original_file = open("stream_original.txt", "w", encoding="utf-8")
        self.arabic_file = open("stream_ar.txt", "w", encoding="utf-8")
        
        # Write headers
        self.original_file.write(f"Real-time Transcription Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.original_file.write("=" * 60 + "\n\n")
        
        self.arabic_file.write(f"Real-time Translation Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.arabic_file.write("=" * 60 + "\n\n")
        
        # Setup signal handler for graceful shutdown
        signal.signal(signal.SIGINT, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle Ctrl+C gracefully"""
        print("\n🛑 Stopping stream transcription...")
        self.running = False
    
    def list_audio_devices(self):
        """List available audio devices"""
        print("\n🎤 Available audio devices:")
        devices = sd.query_devices()
        for i, device in enumerate(devices):
            if device['max_input_channels'] > 0:
                print(f"  {i}: {device['name']} (Input channels: {device['max_input_channels']})")
    
    def record_chunk(self, duration=CHUNK_DURATION):
        """Record a chunk of audio"""
        try:
            audio_data = sd.rec(
                int(duration * SAMPLE_RATE), 
                samplerate=SAMPLE_RATE, 
                channels=CHANNELS,
                dtype=np.float32
            )
            sd.wait()  # Wait until recording is finished
            return audio_data.flatten()
        except Exception as e:
            print(f"❌ Error recording chunk: {e}")
            return None
    
    def transcribe_chunk(self, audio_data):
        """Transcribe a single audio chunk"""
        if audio_data is None or len(audio_data) == 0:
            return None, None
        
        try:
            # Save temporary audio file
            temp_file = f"temp_chunk_{int(time.time())}.wav"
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
            print(f"❌ Error transcribing chunk: {e}")
            return None, None
    
    def translate_text(self, text, source_lang=None):
        """Translate text to Arabic"""
        if not text or text.strip() == "":
            return ""
        
        try:
            if source_lang and source_lang != 'ar':
                translator = GoogleTranslator(source=source_lang, target='ar')
            else:
                translator = self.translator
                
            translated = translator.translate(text)
            return translated
        except Exception as e:
            return f"[Translation Error: {e}]"
    
    def process_chunk(self, chunk_number, audio_data):
        """Process a single audio chunk"""
        # Transcribe
        original_text, detected_lang = self.transcribe_chunk(audio_data)
        
        if original_text and len(original_text.strip()) > 0:
            # Set detected language on first successful detection
            if not self.language_detected and detected_lang:
                self.detected_language = detected_lang
                self.language_detected = True
                print(f"🌍 Language detected: {detected_lang}")
            
            # Translate
            translated_text = self.translate_text(original_text, detected_lang)
            
            # Format timestamp
            timestamp = datetime.now().strftime("%H:%M:%S")
            
            # Print to console
            print(f"[{timestamp}] ORIGINAL  ->  {original_text}")
            print(f"[{timestamp}] ARABIC    ->  {translated_text}")
            print("-" * 80)
            
            # Save to files
            self.original_file.write(f"[{timestamp}] {original_text}\n")
            self.original_file.flush()
            
            self.arabic_file.write(f"[{timestamp}] {translated_text}\n")
            self.arabic_file.flush()
    
    def start_streaming(self):
        """Start the streaming transcription process"""
        print(f"\n🎙️  Starting real-time transcription...")
        print(f"   Processing {CHUNK_DURATION}-second chunks")
        print("   Press Ctrl+C to stop")
        print("=" * 60)
        
        self.running = True
        chunk_number = 0
        
        try:
            while self.running:
                chunk_number += 1
                print(f"\n🔄 Recording chunk {chunk_number}...")
                
                # Record chunk
                audio_data = self.record_chunk()
                
                if audio_data is not None:
                    # Process chunk in a separate thread to avoid blocking
                    thread = threading.Thread(
                        target=self.process_chunk, 
                        args=(chunk_number, audio_data)
                    )
                    thread.daemon = True
                    thread.start()
                
                # Small delay to prevent overwhelming the system
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\n🛑 Interrupted by user")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("\n🧹 Cleaning up...")
        
        # Close files
        if hasattr(self, 'original_file'):
            self.original_file.write(f"\nStream ended: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            self.original_file.close()
        
        if hasattr(self, 'arabic_file'):
            self.arabic_file.write(f"\nStream ended: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            self.arabic_file.close()
        
        # Clean up any remaining temp files
        import glob
        temp_files = glob.glob("temp_chunk_*.wav")
        for temp_file in temp_files:
            try:
                os.remove(temp_file)
            except:
                pass
        
        print("✅ Cleanup completed!")
        print("📄 Results saved to:")
        print("   📄 stream_original.txt")
        print("   📄 stream_ar.txt")

def main():
    """Main function"""
    print("🎤 Real-time Speech Transcription and Translation Tool")
    print("=" * 60)
    
    # Initialize transcriber
    transcriber = StreamTranscriber()
    
    # List audio devices
    transcriber.list_audio_devices()
    
    # Start streaming
    transcriber.start_streaming()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)
