# 🚀 RAG Sistemi Hızlı Başlatma Kılavuzu

## LIBERO_DOCS için RAG Sistemi (HAZIR!)

### 1. Environment Hazırla
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS
.\venv\Scripts\Activate.ps1  # Varsa kullan, yoksa oluştur
```

### 2. API Key Kontrol
```powershell
# Kontrol et
echo $env:OPENAI_API_KEY

# Yoksa ayarla
$env:OPENAI_API_KEY = "sk-proj-..."
```

### 3. RAG Agent'ı Başlat
```powershell
cd ai_assistant
python libero_agent.py
```

**Menü:**
- 1 → İnteraktif Chat Modu (ÖNERİLEN)
- 2 → Tek Soru-Cevap

### 4. Örnek Sorular

```
# Temel soru
AXI4-Lite nedir?

# Kod isteği
AXI4-Lite slave interface Verilog kodu yaz

# Döküman arama
CoreGPIO nasıl konfigüre edilir?

# Karmaşık soru
Mi-V RISC-V CPU ile AXI DDR controller bağlantısı nasıl yapılır?
```

---

## VIVADO_DOCS için RAG Sistemi (Kurulum Gerekli)

### Adım 1: Vivado Dökümanlarını İndirin

**Gerekli Minimum Set:**

1. **UG835** - Vivado TCL Command Reference
   - https://docs.xilinx.com/r/en-US/ug835-vivado-tcl-commands

2. **UG994** - IP Integrator User Guide
   - https://docs.xilinx.com/r/en-US/ug994-vivado-ip-subsystems

3. **PG057** - AXI Interconnect
   - https://docs.xilinx.com/r/en-US/pg057-axi-interconnect

4. **PG058** - FIFO Generator
   - https://docs.xilinx.com/r/en-US/pg058-fifo-generator

5. **UG585** - Zynq-7000 TRM (Zynq kullanıyorsanız)
   - https://docs.xilinx.com/r/en-US/ug585-zynq-7000-SoC-TRM

**İndirme:**
- Xilinx Documentation Portal: https://www.xilinx.com/support/documentation.html
- PDF'leri şu klasörlere yerleştirin:
  - `VIVADO_DOCS/official_docs/Design_Tools/` → UG'ler
  - `VIVADO_DOCS/official_docs/IP_Cores/` → PG'ler

### Adım 2: Indexleme Yapın

```powershell
cd C:\Users\murat\Documents\GitHub\VIVADO_DOCS
.\venv\Scripts\Activate.ps1

cd ai_assistant
python setup_vivado_ai.py
```

**Beklenen Çıktı:**
```
📚 VIVADO DÖKÜMAN İNDEXLEME
====================================
📁 XX PDF dosyası bulundu
📄 UG835.pdf
   Sayfa sayısı: XXX
   ✅ XXX chunk eklendi
...
📊 İNDEXLEME TAMAMLANDI
✅ Başarılı: XX/XX PDF
📝 Toplam chunk: XXXX
💾 Database: ./vivado_vectordb
```

### Adım 3: RAG Agent'ı Başlatın

```powershell
python vivado_agent.py
```

### Adım 4: Test Edin

```
# Vivado sorguları
AXI4-Lite nedir?
IP Integrator'da block design nasıl oluşturulur?
Zynq PS-PL communication nasıl yapılır?
```

---

## 🎯 Demo Script ile Test (Her İki Proje)

### LIBERO_DOCS Demo
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python demo.py
```

### VIVADO_DOCS Demo
```powershell
cd C:\Users\murat\Documents\GitHub\VIVADO_DOCS\ai_assistant
python demo.py
```

---

## 📊 ChromaDB Durum Kontrolü

### LIBERO_DOCS
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python
```
```python
import chromadb
client = chromadb.PersistentClient(path="./libero_vectordb")
collection = client.get_collection(name="libero_docs")
print(f"Toplam döküman chunk: {collection.count()}")
```

### VIVADO_DOCS (İndexleme sonrası)
```powershell
cd C:\Users\murat\Documents\GitHub\VIVADO_DOCS\ai_assistant
python
```
```python
import chromadb
client = chromadb.PersistentClient(path="./vivado_vectordb")
collection = client.get_collection(name="vivado_docs")
print(f"Toplam döküman chunk: {collection.count()}")
```

---

## 🔧 Sorun Giderme

### OpenAI API Key Hatası
```powershell
# .env dosyası oluştur
echo OPENAI_API_KEY=sk-proj-... > .env
```

### ChromaDB Hatası
```powershell
pip install --upgrade chromadb
```

### Import Hatası
```powershell
pip install -r requirements.txt
```

### Yeniden İndexleme (gerekirse)
```powershell
# LIBERO
python setup_libero_ai.py --reindex

# VIVADO
python setup_vivado_ai.py --reindex
```

---

## 💡 İpuçları

1. **LIBERO_DOCS zaten hazır!** → Direkt `libero_agent.py` çalıştırabilirsiniz
2. **VIVADO_DOCS için** → Önce PDF'leri indirin, sonra indexleyin
3. **İnteraktif Chat Modu** → En iyi deneyim için seçenek 1
4. **Maliyet Takibi** → Agent otomatik token ve $ maliyeti gösterir
5. **Kaynak Gösterimi** → Her cevap hangi PDF'ten geldiğini belirtir

---

## 🎯 Hemen Başlayın!

**LIBERO_DOCS için (şimdi kullanılabilir):**
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python libero_agent.py
```

**İlk sorunuzu sorun:**
```
AXI4-Lite slave interface Verilog kodu yaz
```

🚀 **RAG sistemi çalışmaya hazır!**
