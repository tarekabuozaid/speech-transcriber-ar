# Speech Transcriber & Translator | محول الكلام إلى نص ومترجم

A powerful Python tool for real-time speech transcription and translation to Arabic using OpenAI's Whisper model and Google Translate.

أداة Python قوية لتحويل الكلام إلى نص وترجمته للعربية في الوقت الفعلي باستخدام نموذج Whisper من OpenAI وترجمة Google.

## Features | المميزات

- 🎤 **Real-time Speech Recognition**: Convert speech to text using Whisper
- 🌍 **Multi-language Support**: Automatically detects language and translates to Arabic
- 📝 **Multiple Output Formats**: TXT, SRT (subtitles), CSV
- ⚡ **Fast Processing**: Uses optimized faster-whisper for speed
- 🔄 **Streaming Mode**: Continuous real-time transcription
- 🎯 **Easy to Use**: Simple batch files for quick startup

- 🎤 **التعرف على الكلام في الوقت الفعلي**: تحويل الكلام إلى نص باستخدام Whisper
- 🌍 **دعم متعدد اللغات**: يكتشف اللغة تلقائياً وترجم للعربية
- 📝 **تنسيقات متعددة للمخرجات**: TXT، SRT (ترجمات)، CSV
- ⚡ **معالجة سريعة**: يستخدم faster-whisper محسن للسرعة
- 🔄 **وضع البث المباشر**: تحويل مستمر في الوقت الفعلي
- 🎯 **سهل الاستخدام**: ملفات batch بسيطة للبدء السريع

## Installation | التثبيت

### Prerequisites | المتطلبات

- Python 3.8 or higher
- Windows 10/11
- Microphone access

### Quick Setup | الإعداد السريع

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd speech-transcriber-ar
   ```

2. **Run the setup (Windows PowerShell)**
   ```powershell
   # Create virtual environment
   python -m venv .venv
   
   # Activate virtual environment
   .\.venv\Scripts\Activate.ps1
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Set environment variable (optional, for faster processing)**
   ```powershell
   setx WHISPER_MODEL "base"
   ```

## Usage | الاستخدام

### Method 1: Batch Files (Recommended) | الطريقة الأولى: ملفات Batch (مستحسن)

**For regular transcription:**
- Double-click `run_transcriber.bat`
- Speak into your microphone
- Press Enter to stop recording
- Check output files: `output_original.txt`, `output_ar.txt`, `output.srt`, `output.csv`

**For real-time streaming:**
- Double-click `run_stream.bat`
- Speak continuously
- Press Ctrl+C to stop
- Check output files: `stream_original.txt`, `stream_ar.txt`

### Method 2: Command Line | الطريقة الثانية: سطر الأوامر

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Regular transcription
python transcribe_translate.py

# Real-time streaming
python stream_transcribe.py
```

## Output Files | ملفات المخرجات

### Regular Mode | الوضع العادي
- `output_original.txt` - Original transcribed text
- `output_ar.txt` - Arabic translation
- `output.srt` - Subtitle format
- `output.csv` - Structured data

### Streaming Mode | وضع البث المباشر
- `stream_original.txt` - Continuous original text
- `stream_ar.txt` - Continuous Arabic translation

## Configuration | التكوين

### Whisper Models | نماذج Whisper

You can change the Whisper model by setting the environment variable:

```powershell
# For faster processing (lower accuracy)
setx WHISPER_MODEL "base"

# For better accuracy (slower processing)
setx WHISPER_MODEL "small"

# For best accuracy (slowest processing)
setx WHISPER_MODEL "medium"
```

Available models: `tiny`, `base`, `small`, `medium`, `large`

### Audio Settings | إعدادات الصوت

The tool automatically uses:
- Sample rate: 16kHz (optimal for Whisper)
- Channels: Mono
- Format: 32-bit float

## Troubleshooting | استكشاف الأخطاء وإصلاحها

### Common Issues | المشاكل الشائعة

**No audio detected:**
- Check microphone permissions
- Ensure microphone is not muted
- Try speaking louder and closer to the microphone
- Run `python -c "import sounddevice as sd; print(sd.query_devices())"` to list audio devices

**Translation errors:**
- Ensure internet connection (Google Translate requires internet)
- Check if the detected language is supported

**Slow processing:**
- Use a smaller Whisper model (`base` or `small`)
- Close other applications to free up CPU resources

**Module not found errors:**
- Make sure virtual environment is activated: `.\.venv\Scripts\Activate.ps1`
- Reinstall dependencies: `pip install -r requirements.txt`

### Audio Device Issues | مشاكل أجهزة الصوت

If you have multiple audio devices, you can specify which one to use by modifying the scripts or using the device selection in the console output.

## Technical Details | التفاصيل التقنية

### Dependencies | التبعيات
- `faster-whisper`: Optimized Whisper implementation
- `sounddevice`: Audio recording
- `soundfile`: Audio file handling
- `deep-translator`: Google Translate integration
- `pandas`: Data handling
- `numpy`: Numerical operations

### Performance | الأداء
- **Base model**: ~2-3x faster than original Whisper
- **Memory usage**: ~1GB RAM for base model
- **CPU usage**: Optimized for CPU-only processing
- **Accuracy**: Comparable to original Whisper models

## License | الترخيص

This project is for personal and commercial use. Please respect OpenAI's Whisper model license and Google's Terms of Service for translation services.

هذا المشروع للاستخدام الشخصي والتجاري. يرجى احترام ترخيص نموذج Whisper من OpenAI وشروط خدمة Google لخدمات الترجمة.

## Contributing | المساهمة

Feel free to submit issues, feature requests, or pull requests to improve this tool.

لا تتردد في إرسال المشاكل أو طلبات الميزات أو طلبات السحب لتحسين هذه الأداة.

## Support | الدعم

For issues or questions, please check the troubleshooting section above or create an issue in the repository.

للمشاكل أو الأسئلة، يرجى مراجعة قسم استكشاف الأخطاء أعلاه أو إنشاء مشكلة في المستودع.
