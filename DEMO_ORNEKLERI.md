# 🎯 Libero FPGA Expert - Demo Kullanım Örnekleri

Bu dosyada VS Code Chat'te `@libero` ile kullanabileceğiniz demo sorguları bulunuyor.

---

## 🚀 DEMO 1: Temel Sorular

### AXI Protokolü
```
@libero AXI4-Lite nedir ve AXI4 Full'dan farkı nedir?
```

**Beklenen Cevap:**
- AXI4-Lite açıklaması
- AXI4 Full ile karşılaştırma
- Kullanım senaryoları
- Kaynak: CoreAXI4_HB.pdf, AXI4_Spec.pdf

---

### Mi-V RISC-V CPU
```
@libero Mi-V RV32 processor özellikleri nelerdir?
```

**Beklenen Cevap:**
- Mi-V RV32 mimarisi
- Desteklenen instruction set
- Konfigürasyon seçenekleri
- Kaynak: MIV_RV32_HB.pdf, riscv-spec.pdf

---

### Gigabit Transceiver (GT)
```
@libero PolarFire XCVR bloklarını nasıl kullanırım?
```

**Beklenen Cevap:**
- XCVR block özellikleri
- Configuration parametreleri
- Clock ve data path ayarları
- Kaynak: PolarFire_FPGA_Datasheet.pdf

---

## 🔍 DEMO 2: Döküman Arama (/search)

### CoreGPIO IP
```
@libero /search CoreGPIO configuration
```

**Beklenen Sonuç:**
- CoreGPIO_HB.pdf → GPIO konfigürasyonu
- SmartDesign kullanımı
- Register map
- 3-5 ilgili döküman bölümü

---

### Video IP
```
@libero /search HDMI transmitter setup
```

**Beklenen Sonuç:**
- HDMI_TX_UG.pdf → HDMI transmitter guide
- Video pipeline yapılandırması
- Timing constraints
- İlgili IP dökümanları

---

### Motor Control
```
@libero /search FOC motor control implementation
```

**Beklenen Sonuç:**
- FOC_Transform_UG.pdf → Field Oriented Control
- SVPWM implementasyonu
- Motor control IP'leri
- Örnek uygulamalar

---

## 💻 DEMO 3: Kod Örnekleri (/code)

### AXI4-Lite Slave (Verilog)
```
@libero /code AXI4-Lite slave interface verilog
```

**Beklenen Kod:**
```verilog
module axi4lite_slave #(
    parameter ADDR_WIDTH = 12,
    parameter DATA_WIDTH = 32
)(
    input wire aclk,
    input wire aresetn,
    
    // Write Address Channel
    input wire [ADDR_WIDTH-1:0] awaddr,
    input wire awvalid,
    output reg awready,
    
    // Write Data Channel
    input wire [DATA_WIDTH-1:0] wdata,
    input wire [3:0] wstrb,
    input wire wvalid,
    output reg wready,
    
    // ... (tam kod örneği)
);
```

---

### Mi-V GPIO Driver (C)
```
@libero /code Mi-V GPIO driver C firmware
```

**Beklenen Kod:**
```c
#include "miv_gpio.h"

// GPIO initialization
void gpio_init(void) {
    GPIO_CONFIG(GPIO_0, GPIO_OUTPUT);
    GPIO_CONFIG(GPIO_1, GPIO_INPUT);
}

// GPIO write
void gpio_write(uint8_t pin, uint8_t value) {
    if (value) {
        GPIO_SET(pin);
    } else {
        GPIO_CLR(pin);
    }
}

// ... (tam kod)
```

---

### Libero TCL Build Script
```
@libero /code PolarFire project TCL build script
```

**Beklenen Kod:**
```tcl
# Libero SoC TCL Build Script
new_project -name "MyProject" \
    -location "./MyProject" \
    -family PolarFire \
    -die PA5M300T \
    -package FCG1152 \
    -speed -1

# Configure design flow
configure_tool -name {SYNTHESIZE} \
    -params {SYNPLIFY_OPTIONS:set_option -frequency 100.000}

# ... (tam script)
```

---

## 📚 DEMO 4: Kavram Açıklamaları (/explain)

### SmartDesign
```
@libero /explain SmartDesign hierarchical design
```

**Beklenen Açıklama:**
- SmartDesign nedir?
- Component instantiation
- Interconnect generation
- Best practices
- Kaynak: Libero_SoC_UG.pdf

---

### AXI Interconnect
```
@libero /explain CoreAXI4Interconnect IP
```

**Beklenen Açıklama:**
- CoreAXI4Interconnect özellikleri
- Master/slave yapılandırması
- Arbitration modes
- Address decoding
- Kaynak: CoreAXI4Interconnect_HB.pdf

---

### Timing Constraints
```
@libero /explain SDC timing constraints
```

**Beklenen Açıklama:**
- SDC (Synopsys Design Constraints) nedir?
- Clock definitions
- I/O constraints
- False paths
- Kaynak: Libero_Constraints_UG.pdf

---

## 🎨 DEMO 5: Karmaşık Senaryolar

### Tam Sistem Tasarımı
```
@libero Mi-V CPU + AXI DDR + Ethernet sistemi nasıl tasarlanır?
```

**Beklenen Cevap:**
- Sistem mimarisi
- SmartDesign hierarchy
- AXI interconnect yapılandırması
- Clock domain'ler
- TCL automation script
- Kaynak: Çoklu dökümanlar

---

### GT ile Yüksek Hızlı İletişim
```
@libero PolarFire GT ile 10G Ethernet MAC bağlantısı nasıl yapılır?
```

**Beklenen Cevap:**
- GT lane configuration
- 10G MAC IP setup
- AXI4-Stream interface
- Timing closure
- Kaynak: PolarFire_GT_UG.pdf, 10G_Ethernet_MAC_UG.pdf

---

### TCL Automation
```
@libero Tam bir Libero projesi için TCL automation scripti yaz
```

**Beklenen Cevap:**
- Complete TCL workflow
- Project creation
- IP instantiation
- Constraint application
- Build automation
- Kaynak: Libero_TCL_UG.pdf

---

## 🧪 Nasıl Test Edilir?

### 1️⃣ VS Code Extension ile (ÖNERİLEN)
```
1. VS Code'da LIBERO_DOCS.code-workspace'i aç
2. Run > Start Debugging (F5)
3. Extension Development Host açılır
4. Chat'i aç (Ctrl+Shift+I)
5. Yukarıdaki demo'lardan birini kopyala-yapıştır
```

### 2️⃣ Terminal Demo ile
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python demo.py
```

### 3️⃣ Manuel Agent ile
```powershell
cd C:\Users\murat\Documents\GitHub\LIBERO_DOCS\ai_assistant
python libero_agent.py
# Menüden "1" seçin (Chat modu)
```

---

## 📊 Her Demo Gösterecek:

✅ **Semantik Arama** - ChromaDB'den ilgili dökümanlar
✅ **RAG Pipeline** - Context injection + GPT-4
✅ **Kaynak Takibi** - Hangi PDF kullanıldı
✅ **Token Maliyeti** - Her sorgu için maliyet
✅ **Kod Formatı** - Syntax highlighting ile kod blokları
✅ **Türkçe Açıklama** - Teknik terimler İngilizce

---

## 🎯 Demo Başarı Kriterleri

| Kriter | Başarılı ✅ | Başarısız ❌ |
|--------|------------|-------------|
| Cevap süresi | < 5 saniye | > 10 saniye |
| Kaynak bulma | 3+ döküman | 0 döküman |
| Kod formatı | Syntax valid | Hatalı kod |
| Türkçe kalitesi | Akıcı | Kötü çeviri |
| Token kullanımı | < 3000 | > 5000 |

---

## 💡 İpuçları

1. **Spesifik olun:** "AXI nedir?" yerine "AXI4-Lite handshake protokolü nasıl çalışır?"
2. **Komutları kullanın:** `/search`, `/code`, `/explain` daha iyi sonuç verir
3. **Dil belirtin:** Kod örneklerinde "Verilog", "VHDL", "TCL" veya "C" ekleyin
4. **Bağlam verin:** "PolarFire için" veya "Mi-V CPU ile" gibi detaylar ekleyin

---

🚀 **Şimdi deneyin! Extension'ı başlatın ve demo'ları test edin!**
