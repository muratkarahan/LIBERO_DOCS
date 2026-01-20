# Libero FPGA Expert - MCP Server Kurulum ve Kullanım

## 🚀 VS Code'da MCP Server Kurulumu

### 1️⃣ Gerekli Kütüphaneleri Yükle

```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
pip install mcp
```

### 2️⃣ VS Code Settings Yapılandırması

**VS Code Settings'e ekleyin:**

**Dosya:** `%APPDATA%\Code\User\settings.json`

```json
{
  "github.copilot.chat.mcp.servers": {
    "libero-fpga-expert": {
      "command": "python",
      "args": [
        "C:\\Users\\murat\\Documents\\GitHub\\LIBERO_DOCS\\ai_assistant\\libero_mcp_server.py"
      ],
      "env": {
        "OPENAI_API_KEY": "YOUR_API_KEY_HERE"
      }
    }
  }
}
```

**VEYA .env dosyası kullanıyorsanız (önerilen):**

```json
{
  "github.copilot.chat.mcp.servers": {
    "libero-fpga-expert": {
      "command": "python",
      "args": [
        "C:\\Users\\murat\\Documents\\GitHub\\LIBERO_DOCS\\ai_assistant\\libero_mcp_server.py"
      ]
    }
  }
}
```

### 3️⃣ VS Code'u Yeniden Başlatın

```
Ctrl+Shift+P → "Developer: Reload Window"
```

---

## 🛠️ Kullanılabilir MCP Tools

### **Tool 1: search_libero_docs**
Dökümanlardan semantik arama yapar.

**Kullanım:**
```
VS Code Chat → @workspace Libero'da AXI4-Lite hakkında bilgi ara
```

### **Tool 2: ask_libero_expert**
RAG sistemi ile soru-cevap.

**Kullanım:**
```
VS Code Chat → @workspace Libero'da Mi-V CPU ile GPIO nasıl kullanılır?
```

### **Tool 3: get_code_example**
Kod örnekleri al.

**Kullanım:**
```
VS Code Chat → @workspace AXI4-Lite slave Verilog örneği ver
```

---

## 📝 Örnek Kullanımlar

### **Senaryo 1: Kod Yazarken Yardım**

Verilog dosyanızda çalışırken:

```
You: @workspace AXI4-Lite handshake sinyalleri nasıl çalışır?
Copilot: [Libero MCP'den bilgi çeker] ...
```

### **Senaryo 2: Döküman Araştırması**

```
You: @workspace PolarFire GT transceiver ayarları nelerdir?
Copilot: [127 PDF'den ilgili bölümleri bulur] ...
```

### **Senaryo 3: TCL Script Oluşturma**

```
You: @workspace Libero TCL ile proje oluşturma scripti yaz
Copilot: [Dökümanlardan örnek TCL scriptleri getirir] ...
```

---

## 🧪 Test Et

### **Terminal Test:**

```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python libero_mcp_server.py
```

Çıktı:
```
🚀 Libero FPGA Expert MCP Server başlatılıyor...
✅ RAG sistemi hazır: 1962 chunks
✅ MCP Server hazır (stdio transport)
```

`Ctrl+C` ile çıkın.

### **VS Code'da Test:**

1. VS Code'u açın
2. Chat aç (`Ctrl+Shift+I` veya Copilot Chat icon)
3. Şunu yazın:

```
@workspace Libero dökümanlarında AXI ara
```

MCP server otomatik başlar ve cevap verir.

---

## 🎯 Claude Desktop Entegrasyonu (Opsiyonel)

**Dosya:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "libero-fpga-expert": {
      "command": "python",
      "args": [
        "C:\\Users\\murat\\Documents\\GitHub\\LIBERO_DOCS\\ai_assistant\\libero_mcp_server.py"
      ]
    }
  }
}
```

Claude Desktop'u yeniden başlatın → Libero Expert tool'ları kullanılabilir.

---

## 📊 MCP Resources (Kaynaklar)

### **libero://docs/stats**
RAG sistem istatistikleri

### **libero://docs/collection**
Döküman koleksiyonu bilgisi

---

## 🔍 Debugging

### **Problem: MCP server başlamıyor**

```powershell
# Log ile çalıştır
python libero_mcp_server.py 2>&1 | Tee-Object -FilePath mcp_server.log
```

### **Problem: ChromaDB bulunamıyor**

```powershell
# Vector DB yolunu kontrol et
ls C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant\libero_vectordb
```

### **Problem: OpenAI API key yok**

`.env` dosyasını kontrol edin:
```
OPENAI_API_KEY=sk-...
```

---

## 💡 Best Practices

1. **VS Code Workspace:** `LIBERO_DOCS` klasörünü workspace olarak açın
2. **Chat Context:** `@workspace` kullanarak MCP server'ı aktive edin
3. **Spesifik Sorular:** "AXI4-Lite Verilog örneği" gibi net sorular sorun
4. **Kod Oluşturma:** "TCL script yaz" yerine "Libero TCL project script örneği ver"

---

## 📈 Sonraki Adımlar

✅ MCP Server kuruldu
✅ VS Code Copilot entegrasyonu hazır
✅ 127 PDF döküman RAG ile erişilebilir
✅ 3 tool: search, ask, get_code_example

**Şimdi VS Code'da deneyin!**

```
@workspace Libero'da AXI4-Lite ile GPIO bağlantısı nasıl yapılır?
```
