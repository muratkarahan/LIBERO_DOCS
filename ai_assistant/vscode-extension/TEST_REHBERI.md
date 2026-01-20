# 🚀 Libero FPGA Expert - VS Code Extension Test Rehberi

## ✅ Hazırlık Tamamlandı!

Extension hazır ve test edilmeye hazır. 

---

## 🎯 Hızlı Başlangıç

### **Yöntem 1: VS Code İçinden Test Et (ÖNERİLEN)**

1. **Extension klasörünü VS Code'da aç:**
   ```powershell
   code C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant\vscode-extension
   ```

2. **F5 tuşuna bas** (veya Run > Start Debugging)
   - Extension Development Host penceresi açılır

3. **Yeni pencerede Chat aç:**
   - `Ctrl+Shift+I` veya Chat ikonuna tıkla

4. **@libero yazıp test et:**
   ```
   @libero Merhaba! Libero SoC nedir?
   ```

---

### **Yöntem 2: Terminal Test**

**RAG Server'ı manuel başlat:**
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python libero_mcp_server.py
```

**Beklenen çıktı:**
```
🚀 Libero FPGA Expert MCP Server başlatılıyor...
✅ RAG sistemi hazır: 1962 chunks
✅ MCP Server hazır (stdio transport)
```

**Çalışıyorsa:** Extension de çalışacaktır. `Ctrl+C` ile çık.

---

## 🧪 Test Senaryoları

### **Test 1: Basit Soru**
```
@libero AXI4-Lite nedir?
```

**Beklenen:** Agent dökümanlardan bilgi çekip açıklama yapar.

---

### **Test 2: Döküman Arama**
```
@libero /search CoreGPIO IP
```

**Beklenen:** İlgili 5 döküman listesi + özetler.

---

### **Test 3: Kod Örneği**
```
@libero /code AXI4-Lite slave verilog
```

**Beklenen:** Verilog kod örneği.

---

### **Test 4: Açıklama**
```
@libero /explain SmartDesign
```

**Beklenen:** SmartDesign hakkında detaylı açıklama.

---

## 🐛 Sorun Giderme

### **Problem: Extension yüklenmiyor**

**Çözüm:**
```powershell
cd vscode-extension
npm run compile
```

### **Problem: @libero görünmüyor**

**Çözüm:**
1. Extension Development Host penceresini kapat
2. Ana VS Code'da `Ctrl+Shift+P`
3. "Developer: Reload Window"
4. Tekrar F5 ile başlat

### **Problem: RAG Server başlamıyor**

**Kontrol:**
```powershell
# ChromaDB var mı?
ls C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant\libero_vectordb

# .env dosyası var mı?
cat C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant\.env
```

**Debug Log:**
- Extension Development Host'ta: `Help > Toggle Developer Tools`
- Console tab'da hataları gör

---

## 📊 Başarılı Test Çıktısı

**Extension çalıştığında göreceğiniz:**

1. **Bildirim:**
   ```
   ✅ Libero FPGA Expert hazır!
   ```

2. **Chat'te @libero yazınca:**
   - Autocomplete önerileri
   - Komutlar: /search, /code, /explain

3. **Cevap formatı:**
   ```markdown
   [Agent düşünüyor...]
   
   [Detaylı cevap]
   
   📚 Kaynaklar: CoreAXI4_HB.pdf, ...
   💰 Token: 2500
   ```

---

## 🎨 Örnek Sohbet

```
👤 Siz: @libero Mi-V CPU nedir?

🤖 Libero Expert: Mi-V RISC-V soft-core processor, 
Microchip FPGA'larda çalışan açık kaynak RISC-V 
tabanlı bir işlemcidir...

[Detaylı açıklama]

📚 Kaynaklar: MIV_RV32_HB.pdf, riscv-spec.pdf
💰 Token: 1850
```

---

## 🚀 Kalıcı Kurulum (Opsiyonel)

Extension'ı test ettiniz ve beğendiniz mi? Kalıcı kurun:

```powershell
cd vscode-extension
npm install -g @vscode/vsce
vsce package
```

**.vsix dosyası oluşturulur:**
```
libero-fpga-expert-1.0.0.vsix
```

**VS Code'a yükle:**
1. Extensions (`Ctrl+Shift+X`)
2. `...` menü > Install from VSIX
3. .vsix dosyasını seç

**Artık her VS Code oturumunda kullanılabilir!**

---

## 📝 Ayarlar

Extension ayarlarını değiştirmek için:

**Settings (`Ctrl+,`)** > "Libero Expert" ara

```json
{
  "liberoExpert.pythonPath": "python",
  "liberoExpert.ragScriptPath": "${workspaceFolder}/ai_assistant/libero_mcp_server.py",
  "liberoExpert.autoStart": true
}
```

---

## 🎯 Özet

✅ Extension compile edildi
✅ Launch config hazır
✅ MCP server bağlantısı yapılandırıldı
✅ Chat participant kaydedildi

**ŞİMDİ TEST EDİN:**

```powershell
# VS Code'da extension klasörünü aç
code C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant\vscode-extension

# F5 tuşuna bas
# Chat aç (Ctrl+Shift+I)
# @libero Merhaba yaz
```

🚀 **Başarılar!**
