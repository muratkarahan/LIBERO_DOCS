# Libero FPGA Expert - VS Code Chat Participant

## 🎯 Özellikler

Bu VS Code extension, Libero FPGA tasarımı için **Chat Participant** sağlar.

### **Chat'te kullanım:**
```
@libero AXI4-Lite ile GPIO nasıl bağlanır?
@libero /search PolarFire GT transceiver
@libero /code AXI4-Lite slave Verilog
@libero /explain CoreAHBLite IP nedir?
```

---

## 🚀 Kurulum

### 1️⃣ Extension Dizinine Git

```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant\vscode-extension
```

### 2️⃣ Dependencies Yükle

```powershell
npm install
```

### 3️⃣ Compile Et

```powershell
npm run compile
```

### 4️⃣ Extension'ı VS Code'a Yükle

**İki yol:**

#### **Yol A: Development Mode (Test için)**

1. VS Code'da: `F5` veya `Run > Start Debugging`
2. Yeni VS Code penceresi açılır (Extension Development Host)
3. Chat'i aç (`Ctrl+Shift+I`)
4. `@libero` yazın ve kullanın

#### **Yol B: Package & Install (Kalıcı)**

```powershell
# VSCE yükle (ilk kez)
npm install -g @vscode/vsce

# Extension paketi oluştur
vsce package

# .vsix dosyası oluşturulur
# VS Code'da: Extensions > ... > Install from VSIX
```

---

## 🛠️ Kullanım

### **Temel Soru-Cevap**

```
@libero Mi-V CPU ile AXI GPIO nasıl kullanılır?
```

**Cevap:**
- Agent RAG sisteminden ilgili dökümanları bulur
- GPT-4 ile detaylı cevap oluşturur
- Kaynak dökümanları gösterir
- Token maliyetini bildirir

### **Komutlar**

#### **/search** - Döküman Arama

```
@libero /search CoreAXI4Interconnect configuration
```

**Çıktı:**
- En ilgili 5 döküman
- Her döküman için özet
- Kaynak PDF isimleri

#### **/code** - Kod Örneği Al

```
@libero /code AXI4-Lite slave verilog
@libero /code Mi-V GPIO driver C
@libero /code Libero TCL build script
```

**Çıktı:**
- İlgili kod örneği
- Açıklamalar
- Kaynak dökümanlar

#### **/explain** - Kavram Açıklaması

```
@libero /explain PolarFire XCVR block
@libero /explain SmartDesign hierarchy
```

**Çıktı:**
- Detaylı açıklama
- Kullanım senaryoları
- İlgili referanslar

---

## ⚙️ Ayarlar (Settings)

**VS Code Settings (`Ctrl+,`):**

### **liberoExpert.pythonPath**
Python executable yolu (varsayılan: `python`)

```json
{
  "liberoExpert.pythonPath": "C:\\Users\\murat\\miniforge3\\python.exe"
}
```

### **liberoExpert.ragScriptPath**
RAG server script yolu

```json
{
  "liberoExpert.ragScriptPath": "${workspaceFolder}/ai_assistant/libero_mcp_server.py"
}
```

### **liberoExpert.autoStart**
Extension aktive olunca RAG server'ı otomatik başlat

```json
{
  "liberoExpert.autoStart": true
}
```

---

## 🎨 Örnek Kullanımlar

### **Senaryo 1: Kod Yazarken Yardım**

Verilog dosyasında çalışıyorsunuz:

```verilog
// AXI4-Lite slave yazmak istiyorum
module axi_slave (
    // ???
);
```

**Chat:**
```
@libero /code AXI4-Lite slave interface verilog
```

**Agent:**
```verilog
module axi4lite_slave #(
    parameter ADDR_WIDTH = 12,
    parameter DATA_WIDTH = 32
)(
    input wire aclk,
    input wire aresetn,
    // ... (tam kod örneği)
);
```

### **Senaryo 2: IP Core Öğrenme**

```
@libero /explain CoreAXI4Interconnect IP nedir ve nasıl kullanılır?
```

**Agent:**
> CoreAXI4Interconnect, Microchip'in AXI4 bus sistemleri için hazırladığı interconnect IP'sidir...
> - Multiple master/slave desteği
> - Configurable arbitration (round-robin, fixed priority)
> - Address decoding...

### **Senaryo 3: TCL Script Oluşturma**

```
@libero PolarFire için TCL build script örneği ver
```

**Agent:**
```tcl
# Libero SoC TCL Build Script
new_project -name "MyProject" \
    -location "./MyProject" \
    -family PolarFire \
    -die PA5M300T \
    -package FCG1152 \
    -speed -1

# ... (tam script)
```

---

## 🐛 Troubleshooting

### **Extension yüklenmiyor**

```powershell
# Compile kontrol
npm run compile

# Hata logları
# VS Code: Help > Toggle Developer Tools > Console
```

### **RAG Server başlamıyor**

```powershell
# Manuel test
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python libero_mcp_server.py
```

**Beklenen çıktı:**
```
🚀 Libero FPGA Expert MCP Server başlatılıyor...
✅ RAG sistemi hazır: 1962 chunks
✅ MCP Server hazır (stdio transport)
```

### **@libero görünmüyor**

1. `Ctrl+Shift+P` → "Developer: Reload Window"
2. Extension'ın aktif olduğunu kontrol edin
3. Chat'i yeniden açın (`Ctrl+Shift+I`)

---

## 📊 İstatistikler

Extension, her sorgu için:
- ✅ Döküman arama sonuçları
- ✅ Kullanılan kaynaklar
- ✅ Token kullanımı
- ✅ Maliyet bilgisi

---

## 🔄 Güncelleme

Extension güncellendiğinde:

```powershell
cd vscode-extension
git pull
npm install
npm run compile
```

Development mode çalışıyorsa: `Ctrl+Shift+F5` (Reload Extension Host)

---

## 🎯 Sonuç

✅ **@libero** chat participant hazır
✅ RAG sistemi entegre
✅ 127 PDF döküman erişilebilir
✅ 3 komut: /search, /code, /explain
✅ VS Code içinde doğrudan kullanım

**Şimdi deneyin:**

1. `F5` ile extension'ı başlatın
2. Chat aç (`Ctrl+Shift+I`)
3. `@libero Merhaba` yazın

🚀 **Libero FPGA tasarımı artık VS Code Chat'te!**
