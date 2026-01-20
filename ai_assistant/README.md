# Libero FPGA AI Asistan - Kurulum Kılavuzu

## 🤖 Ne Yapar?

Bu sistem Libero SoC dökümanlarını kullanarak size yardımcı olan bir AI asistan oluşturur.

**Örnek sorular:**
- "MIV_RV32 RISC-V processor nasıl kullanılır?"
- "AXI4 ve AHB bus protokolleri arasındaki fark nedir?"
- "HDMI TX IP'yi nasıl konfigüre ederim?"
- "FOC motor control için hangi IP'leri kullanmalıyım?"

## 📦 Kurulum

### Adım 1: Python Kütüphanelerini Yükleyin

```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
pip install openai PyPDF2 chromadb tiktoken python-dotenv
```

### Adım 2: .env Dosyası Oluşturun (GÜVENLİ YOL)

```powershell
# .env dosyası oluşturun
New-Item -ItemType File -Path .env -Force

# İçine API key'inizi yazın (Notepad ile açın)
notepad .env
```

**.env dosyasının içeriği:**
```
OPENAI_API_KEY=sk-your-api-key-here
```

**ÖNEMLİ:** `.env` dosyasını asla GitHub'a yüklemeyin!

### Adım 3: .gitignore'a Ekleyin

```powershell
# .gitignore dosyasına ekleyin
Add-Content -Path ..\.gitignore -Value "`n# AI Assistant`nai_assistant/.env`nai_assistant/libero_vectordb/"
```

## 🚀 Kullanım

### İlk Kurulum (Bir Kere)

```powershell
python setup_libero_ai.py
```

Menüden **"1. Dökümanları indexle"** seçin. Bu işlem:
- Tüm PDF'leri okur (~100 PDF)
- Text'leri parçalara böler (chunking)
- Embedding'ler oluşturur
- Vector database'e kaydeder
- **Süre:** 15-30 dakika
- **Maliyet:** ~$0.50-1.00 (tek seferlik)

### Chat Modu

```powershell
python setup_libero_ai.py
```

Menüden **"2. Chat modunu başlat"** seçin.

**Örnek kullanım:**
```
👤 Siz: MIV_RV32 nedir?
🤖 AI: MIV_RV32, Microchip'in PolarFire FPGA'lar için geliştirdiği 
       RISC-V tabanlı soft-core processor'dır. RV32IMC instruction 
       set'ini destekler...
📚 Kaynaklar: MIV_RV32 v3.1 User Guide.pdf

👤 Siz: AHB ve AXI farkı?
🤖 AI: AHB (Advanced High-performance Bus) ve AXI4 (Advanced eXtensible 
       Interface) arasındaki temel farklar:
       1. Bandwidth: AXI4 daha yüksek...
```

## 💰 Maliyet Tahmini

| İşlem | Token | Maliyet (GPT-4) | Maliyet (GPT-3.5) |
|-------|-------|-----------------|-------------------|
| İlk indexleme | ~100K | $1.00 | $0.10 |
| Tek soru | ~2K | $0.02 | $0.002 |
| Chat (10 soru) | ~20K | $0.20 | $0.02 |

**İpucu:** `gpt-3.5-turbo` kullanarak maliyeti 10x düşürebilirsiniz.

## 🔧 Ayarlar

### Model Değiştirme

`setup_libero_ai.py` dosyasında 152. satır:

```python
# GPT-4 (daha doğru ama pahalı)
model="gpt-4-turbo-preview"

# GPT-3.5 (hızlı ve ucuz)
model="gpt-3.5-turbo"
```

### Chunk Boyutu Ayarlama

`setup_libero_ai.py` dosyasında 64. satır:

```python
# Daha küçük chunk = daha hassas arama
chunk_size=1000

# Daha büyük chunk = daha fazla context
chunk_size=2000
```

## 📊 Sistem Mimarisi

```
┌─────────────────┐
│  PDF Dökümanlar │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Text Extraction│ (PyPDF2)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Chunking      │ (1000 token/chunk)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Embeddings    │ (ChromaDB auto)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Vector DB      │ (Lokal - ./libero_vectordb/)
└────────┬────────┘
         │
         ▼
    ┌─────────┐
    │  Soru   │
    └────┬────┘
         │
         ▼
┌─────────────────┐
│ Similarity      │ (Top 3 ilgili chunk)
│ Search          │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  GPT-4 API      │ (Context + Soru)
└────────┬────────┘
         │
         ▼
    ┌─────────┐
    │ Cevap   │
    └─────────┘
```

## 🛡️ Güvenlik

✅ **DOĞRU:**
- `.env` dosyasında API key saklamak
- `.gitignore`'a `.env` eklemek
- Environment variable kullanmak

❌ **YANLIŞ:**
- API key'i kod içine yazmak
- GitHub'a push etmek
- Chat'te paylaşmak

## 🐛 Sorun Giderme

### "ModuleNotFoundError: No module named 'openai'"

```powershell
pip install openai PyPDF2 chromadb tiktoken python-dotenv
```

### "OpenAI API key bulunamadı"

`.env` dosyasını kontrol edin:
```powershell
Get-Content .env
```

Şöyle görünmeli:
```
OPENAI_API_KEY=sk-...
```

### "Rate limit exceeded"

OpenAI API limitini aştınız. Çözümler:
1. Birkaç dakika bekleyin
2. Paid plan'e geçin
3. `gpt-3.5-turbo` kullanın

### PDF okuma hatası

Bazı PDF'ler korumalı olabilir:
```python
# setup_libero_ai.py içinde loglara bakın
# Hangi PDF'lerin atlandığını gösterir
```

## 🚀 Gelişmiş Kullanım

### Sadece Belirli Kategorileri İndexle

```python
# RISC-V dökümanları
assistant.index_documents("official_docs/RISC-V/**/*.pdf")

# Video IP dökümanları
assistant.index_documents("official_docs/Video_IP/**/*.pdf")
```

### Batch Soru Sorma

```python
questions = [
    "MIV_RV32 nedir?",
    "AXI4 protokolü nasıl çalışır?",
    "HDMI TX konfigürasyonu?"
]

for q in questions:
    result = assistant.ask(q)
    print(f"S: {q}")
    print(f"C: {result['answer']}\n")
```

### API Kullanımı (Programatik)

```python
from setup_libero_ai import LiberoAIAssistant

# Asistanı oluştur
assistant = LiberoAIAssistant("./official_docs")

# Soru sor
result = assistant.ask("CoreGPIO nasıl kullanılır?")

# Cevap
print(result['answer'])
print(f"Kaynaklar: {result['sources']}")
```

## 📚 Alternatif: Local LLM (ÜCRETSİZ)

Eğer OpenAI kullanmak istemiyorsanız:

### Ollama Kurulumu (Ücretsiz, Offline)

```powershell
# Ollama'yı indirin: https://ollama.ai

# Llama 2 modelini yükleyin
ollama pull llama2

# Python'da kullanın
pip install langchain
```

**Avantajları:**
- Tamamen ücretsiz
- Offline çalışır
- Privacy (verileriniz dışarı çıkmaz)

**Dezavantajları:**
- Daha yavaş
- GPU gerektirir (önerilir)
- Cevap kalitesi GPT-4'ten düşük

## 📞 Destek

**Sorularınız için:**
- GitHub Issues
- Microchip Forum: https://www.microchip.com/forums/f512.aspx
- OpenAI Docs: https://platform.openai.com/docs

---

**Hazırlayan:** GitHub Copilot  
**Tarih:** 17 Ocak 2026  
**Versiyon:** 1.0
