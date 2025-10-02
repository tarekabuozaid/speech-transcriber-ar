# 🎤 Speech Transcriber & Translator | محول الكلام إلى نص ومترجم

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/tarekabuozaid/speech-transcriber-ar.svg)](https://github.com/tarekabuozaid/speech-transcriber-ar)
[![GitHub Issues](https://img.shields.io/github/issues/tarekabuozaid/speech-transcriber-ar.svg)](https://github.com/tarekabuozaid/speech-transcriber-ar/issues)

A powerful Python tool for real-time speech transcription and translation to Arabic using OpenAI's Whisper model and Google Translate.

أداة Python قوية لتحويل الكلام إلى نص وترجمته للعربية في الوقت الفعلي باستخدام نموذج Whisper من OpenAI وترجمة Google.

## ✨ Features | المميزات

- 🎤 **Real-time Speech Recognition**: Convert speech to text using Whisper
- 🌍 **Multi-language Support**: Automatically detects language and translates to Arabic
- 📝 **Multiple Output Formats**: TXT, SRT (subtitles), CSV
- ⚡ **Fast Processing**: Uses optimized faster-whisper for speed
- 🔄 **Streaming Mode**: Continuous real-time transcription
- 🎯 **Easy to Use**: Simple batch files for quick startup
- 🖥️ **Cross-platform**: Works on Windows, macOS, and Linux

- 🎤 **التعرف على الكلام في الوقت الفعلي**: تحويل الكلام إلى نص باستخدام Whisper
- 🌍 **دعم متعدد اللغات**: يكتشف اللغة تلقائياً وترجم للعربية
- 📝 **تنسيقات متعددة للمخرجات**: TXT، SRT (ترجمات)، CSV
- ⚡ **معالجة سريعة**: يستخدم faster-whisper محسن للسرعة
- 🔄 **وضع البث المباشر**: تحويل مستمر في الوقت الفعلي
- 🎯 **سهل الاستخدام**: ملفات batch بسيطة للبدء السريع
- 🖥️ **متعدد المنصات**: يعمل على Windows و macOS و Linux

## 🚀 Quick Start | البدء السريع

### Windows (Recommended) | Windows (مستحسن)

1. **Download and extract the project**
   ```bash
   git clone https://github.com/tarekabuozaid/speech-transcriber-ar.git
   cd speech-transcriber-ar
   ```

2. **Run setup script**
   ```powershell
   # Create virtual environment
   python -m venv .venv
   
   # Activate virtual environment
   .\.venv\Scripts\Activate.ps1
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Start using (Double-click)**
   - **Regular transcription**: Double-click `run_transcriber.bat`
   - **Real-time streaming**: Double-click `run_stream.bat`

### Linux/macOS | Linux/macOS

```bash
# Clone repository
git clone https://github.com/tarekabuozaid/speech-transcriber-ar.git
cd speech-transcriber-ar

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
python transcribe_translate.py        # Regular mode
python stream_transcribe.py          # Streaming mode
```

## 📖 Usage Examples | أمثلة الاستخدام

### Regular Transcription | الترجمة العادية

```python
# Run the main script
python transcribe_translate.py

# Output files created:
# - output_original.txt  (Original text)
# - output_ar.txt       (Arabic translation)
# - output.srt          (Subtitle format)
# - output.csv          (Structured data)
```

### Real-time Streaming | البث المباشر

```python
# Run streaming script
python stream_transcribe.py

# Continuous output:
# [12:34:56] ORIGINAL  ->  Hello, how are you?
# [12:34:56] ARABIC    ->  مرحبا، كيف حالك؟
```

## ⚙️ Configuration | التكوين

### Whisper Models | نماذج Whisper

```bash
# For faster processing (lower accuracy)
export WHISPER_MODEL="base"

# For better accuracy (slower processing)
export WHISPER_MODEL="small"

# For best accuracy (slowest processing)
export WHISPER_MODEL="medium"
```

Available models: `tiny`, `base`, `small`, `medium`, `large`

### Audio Settings | إعدادات الصوت

The tool automatically uses:
- **Sample rate**: 16kHz (optimal for Whisper)
- **Channels**: Mono
- **Format**: 32-bit float

## 📁 Project Structure | هيكل المشروع

```
speech-transcriber-ar/
├── transcribe_translate.py    # Main transcription script
├── stream_transcribe.py       # Real-time streaming script
├── requirements.txt           # Python dependencies
├── run_transcriber.bat        # Windows batch file (regular)
├── run_stream.bat            # Windows batch file (streaming)
├── README.md                 # This file
├── .gitignore               # Git ignore rules
└── .github/
    └── workflows/
        └── lint.yml         # GitHub Actions CI
```

## 🔧 Dependencies | التبعيات

- **faster-whisper**: Optimized Whisper implementation
- **sounddevice**: Audio recording
- **soundfile**: Audio file handling
- **deep-translator**: Google Translate integration
- **pandas**: Data handling
- **numpy**: Numerical operations

## 🐛 Troubleshooting | استكشاف الأخطاء وإصلاحها

### Common Issues | المشاكل الشائعة

**No audio detected:**
```bash
# Check microphone permissions
# Ensure microphone is not muted
# Try speaking louder and closer to the microphone
python -c "import sounddevice as sd; print(sd.query_devices())"
```

**Translation errors:**
- Ensure internet connection (Google Translate requires internet)
- Check if the detected language is supported

**Slow processing:**
- Use a smaller Whisper model (`base` or `small`)
- Close other applications to free up CPU resources

**Module not found errors:**
```bash
# Make sure virtual environment is activated
source .venv/bin/activate  # Linux/macOS
.\.venv\Scripts\Activate.ps1  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

## 📊 Performance | الأداء

| Model | Speed | Accuracy | Memory | Use Case |
|-------|-------|----------|--------|----------|
| `tiny` | ⚡⚡⚡ | ⭐⭐ | 1GB | Quick testing |
| `base` | ⚡⚡ | ⭐⭐⭐ | 1GB | **Recommended** |
| `small` | ⚡ | ⭐⭐⭐⭐ | 2GB | Better accuracy |
| `medium` | 🐌 | ⭐⭐⭐⭐⭐ | 5GB | Best quality |

## 🤝 Contributing | المساهمة

We welcome contributions! Please feel free to submit issues, feature requests, or pull requests.

نرحب بالمساهمات! لا تتردد في إرسال المشاكل أو طلبات الميزات أو طلبات السحب.

### Development Setup | إعداد التطوير

```bash
# Fork and clone the repository
git clone https://github.com/YOUR_USERNAME/speech-transcriber-ar.git
cd speech-transcriber-ar

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or
.\.venv\Scripts\Activate.ps1  # Windows

# Install development dependencies
pip install -r requirements.txt
pip install flake8 black pytest

# Run tests
flake8 .
black --check .
```

## 📄 License | الترخيص

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

هذا المشروع مرخص تحت رخصة MIT - راجع ملف [LICENSE](LICENSE) للتفاصيل.

## 🙏 Acknowledgments | شكر وتقدير

- [OpenAI Whisper](https://github.com/openai/whisper) for the amazing speech recognition model
- [faster-whisper](https://github.com/guillaumekln/faster-whisper) for the optimized implementation
- [Google Translate](https://translate.google.com) for translation services
- [deep-translator](https://github.com/nidhaloff/deep-translator) for the Python translation library

## 📞 Support | الدعم

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/tarekabuozaid/speech-transcriber-ar/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/tarekabuozaid/speech-transcriber-ar/discussions)
- 📧 **Contact**: [tarekabuozaid@github.com](mailto:tarekabuozaid@github.com)

---

<div align="center">

**⭐ If you find this project helpful, please give it a star! ⭐**

**⭐ إذا وجدت هذا المشروع مفيداً، يرجى إعطاؤه نجمة! ⭐**

Made with ❤️ by [Tarek Abu Ozaid](https://github.com/tarekabuozaid)

</div>