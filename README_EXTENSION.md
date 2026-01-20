# 🚀 Libero FPGA Expert - Hızlı Başlangıç

## Extension'ı Başlat ve Demo Yap

### ⚡ Tek Komut Başlatma

```powershell
# Workspace'i aç
code C:\Users\murat\Documents\GitHub\LIBERO_DOCS\LIBERO_DOCS.code-workspace
```

**Sonra:**
1. `F5` tuşuna bas
2. Extension Development Host açılır
3. Chat'i aç: `Ctrl+Shift+I`
4. `@libero` yaz ve seç
5. Demo sorgularını dene!

---

## 🎬 Demo Senaryoları

### 📝 Hızlı Test (30 saniye)
```
@libero AXI4-Lite nedir?
```

### 🔍 Arama Testi (1 dakika)
```
@libero /search CoreGPIO
```

### 💻 Kod Testi (2 dakika)
```
@libero /code AXI4-Lite slave verilog
```

### 🎯 Tam Demo (5 dakika)
[DEMO_ORNEKLERI.md](DEMO_ORNEKLERI.md) dosyasındaki tüm senaryoları dene

---

## 📊 Ne Göreceksiniz?

### ✅ Başarılı Çalışma:
```
👤 @libero AXI4-Lite nedir?

[Agent düşünüyor...]

🤖 Libero Expert: AXI4-Lite, ARM AMBA 4 AXI protokolünün 
basitleştirilmiş versiyonudur. Register erişimi için 
optimize edilmiştir...

[Detaylı açıklama]

📚 Kaynaklar: CoreAXI4_HB.pdf, AXI4_Spec.pdf
💰 Token: 1850
```

### ❌ Sorun Varsa:
- Extension başlamadı → `Ctrl+Shift+P` → "Developer: Reload Window"
- RAG server çalışmıyor → Terminal'de `python ai_assistant/libero_mcp_server.py` test et
- @libero görünmüyor → F5 ile yeniden başlat

---

## 🎯 Şimdi Dene!

**Workspace'i aç ve F5'e bas! 🚀**

Detaylı demo listesi: [DEMO_ORNEKLERI.md](DEMO_ORNEKLERI.md)
