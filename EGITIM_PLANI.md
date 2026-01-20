# Libero SoC FPGA Tasarım Eğitim Planı

> **Hedef:** Sıfırdan ileri seviye FPGA tasarımcısı olmak için adım adım eğitim programı

---

## 📊 Mevcut Kaynaklar Özeti

| Kategori | Döküman Sayısı | Konum |
|----------|----------------|-------|
| **RISC-V İşlemciler** | 16 PDF | `official_docs/RISC-V/` |
| **DirectCore IP Cores** | 7 PDF | `official_docs/IP_Cores/` |
| **Video & Image IP** | 20 PDF | `official_docs/Video_IP/` |
| **Motor Control IP** | 10 PDF | `official_docs/Motor_Control/` |
| **FPGA Datasheets** | 15 PDF | `official_docs/FPGA_Datasheets/` |
| **Design Tools** | 12 PDF | `official_docs/Design_Tools/` |
| **Firmware/Drivers** | 20 PDF | `official_docs/Firmware_Drivers/` |
| **GitHub Kod Örnekleri** | 485 dosya | `code_examples/`, `*-examples/` |
| **TOPLAM KOPYALANAN** | **100 PDF + 485 kod** | `LIBERO_DOCS/` |

**Not:** Libero kurulum dizininde toplam **2,724 PDF** mevcut - önemli olanlar seçildi.

---

## 🎯 Eğitim Programı (12 Haftalık Plan)

### FAZA 1: Temel Bilgiler (Hafta 1-2)

#### Hafta 1: FPGA ve Dijital Tasarım Temelleri

**Hedef:** FPGA mimarisini ve temel kavramları öğrenmek

**Okunacak Dökümanlar:**
1. 📘 `FPGA_Datasheets/PolarFire_Datasheet.pdf` (ilk 50 sayfa)
   - FPGA mimarisi (LUT, FF, RAM, DSP)
   - Clock resources
   - I/O standards
   - Güç tüketimi

**Pratik Çalışma:**
- PolarFire FPGA ailesinin özelliklerini karşılaştır
- LUT/FF/RAM kaynak hesaplaması yap

**Tahmini Süre:** 8-10 saat

---

#### Hafta 2: Verilog/VHDL ve İlk Tasarım

**Hedef:** HDL dilinde kod yazmaya başlamak

**Okunacak Dökümanlar:**
1. 📗 `KOD_ORNEKLERI.md` - Tüm örnekleri incele
   - Verilog AXI4-Lite slave örneği
   - VHDL FIFO buffer örneği
   - SDC/PDC constraint örnekleri

2. 📗 `LIBERO_TCL_FLOW_GUIDE.md` (ilk 100 sayfa)
   - TCL scripting temelleri
   - Libero SoC komutları

**Pratik Çalışma:**
- Basit bir LED yanıp-söndürme modülü yaz (Verilog)
- Basit bir counter yaz (VHDL)
- İlk Libero SoC projesini oluştur

**Kod Örnekleri:**
```verilog
// examples/01_blink_led.v dosyasını incele
// examples/02_simple_counter.v dosyasını çalıştır
```

**Tahmini Süre:** 12-15 saat

---

### FAZA 2: IP Core ve Bus Architecture (Hafta 3-4)

#### Hafta 3: AHB/APB Bus Sistemleri

**Hedef:** Bus protokollerini ve interconnect yapısını öğrenmek

**Okunacak Dökümanlar:**
1. 📘 `IP_Cores/CoreAHBLite_UG.pdf` (tamamı)
   - AHB-Lite protokol detayları
   - Address decoding
   - Bus timing

2. 📘 `IP_Cores/CoreAHBtoAPB3_HB.pdf`
   - Bridge mimarisi
   - Timing constraints

3. 📘 `IP_Cores/CoreAPB3_HB.pdf`
   - APB3 peripheral bus

**Pratik Çalışma:**
- AHB-Lite bus üzerinde 2 master, 3 slave sistem tasarla
- Timing diagram'larını çiz
- Address map oluştur

**Referans Tasarım:**
```
icicle-kit-examples/
└── reference-design-flow/
    └── FPGA_Design/
        └── *.v  # AHB/APB örnekleri
```

**Tahmini Süre:** 15-18 saat

---

#### Hafta 4: AXI4 ve Yüksek Performans Bus

**Hedef:** AXI4 protokolü ve DMA sistemlerini öğrenmek

**Okunacak Dökümanlar:**
1. 📘 `IP_Cores/CoreAXI4Interconnect_HB.pdf` (tamamı, 150+ sayfa)
   - AXI4 full protocol
   - Multi-master arbitration
   - Outstanding transactions

2. 📘 `IP_Cores/CoreAXI4DMAController_UG.pdf`
   - DMA mimarisi
   - Scatter-gather
   - Interrupt handling

3. 📗 `KOD_ORNEKLERI.md` - AXI4-Lite slave örneği

**Pratik Çalışma:**
- AXI4-Lite slave modülü yaz
- DMA transfer simulasyonu yap
- Bandwidth hesaplamaları

**Tahmini Süre:** 18-20 saat

---

### FAZA 3: Peripheral ve Communication (Hafta 5-6)

#### Hafta 5: Temel Peripheraller

**Hedef:** GPIO, UART, Timer gibi temel IP'leri kullanmak

**Okunacak Dökümanlar:**
1. 📘 `IP_Cores/CoreGPIO_HB.pdf`
2. 📘 `IP_Cores/CoreUART_HB.pdf`
3. 📘 `IP_Cores/CoreTimer_HB.pdf`

**Pratik Çalışma:**
- GPIO ile LED/button kontrolü
- UART ile PC haberleşmesi
- Timer ile PWM üretimi

**Kod Örnekleri:**
```
code_examples/peripheral_tests/
├── gpio_blinky.v
├── uart_echo.v
└── timer_pwm.v
```

**Tahmini Süre:** 10-12 saat

---

#### Hafta 6: I2C ve SPI İletişimi

**Hedef:** Seri haberleşme protokollerini master olarak kullanmak

**Okunacak Dökümanlar:**
1. 📘 `IP_Cores/CoreI2C_HB.pdf`
2. 📘 `IP_Cores/CoreSPI_HB.pdf`
3. 📘 `Firmware_Drivers/` altındaki driver guide'ları

**Pratik Çalışma:**
- I2C ile sensör okuma (EEPROM, RTC, vb.)
- SPI ile flash memory erişimi
- Multi-master I2C bus tasarımı

**Tahmini Süre:** 12-15 saat

---

### FAZA 4: RISC-V İşlemci Sistemleri (Hafta 7-8)

#### Hafta 7: Mi-V RV32 Temel Sistem

**Hedef:** RISC-V soft-core processor eklemek ve çalıştırmak

**Okunacak Dökümanlar:**
1. 📘 `RISC-V/MIV_RV32 v3.1 User Guide.pdf` (tamamı, ~200 sayfa)
   - MIV_RV32 mimarisi
   - Interrupt controller
   - Debug interface
   - Libero entegrasyonu

2. 📘 `RISC-V/MIV_RV32 v3.1 Design Guide.pdf`
   - Example designs
   - Best practices
   - Resource optimization

3. 📗 `RISC-V/riscv-spec-20191213.pdf` (RV32I bölümü)
   - Instruction set architecture

**Pratik Çalışma:**
- MIV_RV32 ile "Hello World" sistemi
- GPIO peripheral ekleme
- Interrupt handling
- C programı yazma ve çalıştırma

**Tahmini Süre:** 20-25 saat

---

#### Hafta 8: İleri RISC-V Sistemler

**Hedef:** Cache, AXI4, ve karmaşık sistemler

**Okunacak Dökümanlar:**
1. 📘 `RISC-V/MIV_RV32IMA_L1_AXI_HB.pdf`
   - L1 cache architecture
   - AXI4 interface
   - Performance tuning

2. 📘 `RISC-V/riscv-privileged-20211203.pdf` (CSR bölümü)
   - Control and status registers
   - Trap handling
   - Machine mode

3. 📘 `RISC-V/riscv-debug-release v0.13.2.pdf`
   - JTAG debugging
   - Breakpoints
   - SoftConsole kullanımı

**Pratik Çalışma:**
- L1 cache'li MIV_RV32IMA sistemi
- Multi-peripheral AXI4 bus tasarımı
- JTAG debug session
- Benchmark kodları (Dhrystone, CoreMark)

**Tahmini Süre:** 25-30 saat

---

### FAZA 5: Video ve Görüntü İşleme (Hafta 9-10)

#### Hafta 9: Video Interfaces

**Hedef:** HDMI ve MIPI interfaces kullanmak

**Okunacak Dökümanlar:**
1. 📘 `Video_IP/HDMI_TX_IP_User_Guide.pdf`
   - HDMI 2.0 protocol
   - TMDS encoding
   - Audio embedding

2. 📘 `Video_IP/Display_Controller_User_Guide.pdf`
   - VESA timings
   - Frame buffer management
   - Multiple layers

3. 📘 `Video_IP/MIPI_CSI2_Receiver_Decoder_IP_User_Guide.pdf`
   - CSI-2 lanes
   - Virtual channels
   - RAW/YUV formats

**Pratik Çalışma:**
- HDMI test pattern çıkışı (1920x1080@60Hz)
- Display controller ile multi-layer görüntü
- MIPI kamera interface (eğer hardware varsa)

**Referans Tasarım:**
```
polarfire-video-examples/
└── reference-design-flow/
    └── Video_Pipeline_Demo/
```

**Tahmini Süre:** 15-20 saat

---

#### Hafta 10: Image Processing Pipeline

**Hedef:** Gerçek zamanlı görüntü işleme

**Okunacak Dökümanlar:**
1. 📘 `Video_IP/Bayer_Interpolation_IP_User_Guide.pdf`
2. 📘 `Video_IP/Image_Enhancement_IP_User_Guide.pdf`
3. 📘 `Video_IP/Color_Space_Conversion_User_Guide.pdf`
4. 📘 `Video_IP/Image_Scaler_User_Guide.pdf`

**Pratik Çalışma:**
- Bayer → RGB → YCbCr dönüşüm pipeline
- Image scaling (downscale/upscale)
- Real-time brightness/contrast ayarı
- Alpha blending ile OSD (On-Screen Display)

**Pipeline Örneği:**
```
Camera → Bayer → Enhancement → Scaler → Display
  ↓
DDR (frame buffer)
```

**Tahmini Süre:** 20-25 saat

---

### FAZA 6: Motor Control (Hafta 11-12)

#### Hafta 11: FOC Algoritmaları

**Hedef:** Field Oriented Control için IP kullanımı

**Okunacak Dökümanlar:**
1. 📘 `Motor_Control/foc_transforms_ug.pdf`
   - Clarke transform (abc → αβ)
   - Park transform (αβ → dq)
   - Inverse Park (dq → αβ)
   - Inverse Clarke (αβ → abc)

2. 📘 `Motor_Control/space_vector_modulation_ug.pdf`
   - SVPWM algorithm
   - Sector calculation
   - Dead-time compensation

3. 📘 `Motor_Control/pi_controller_ug.pdf`
   - Speed PI controller
   - Current PI controllers (Id, Iq)

**Pratik Çalışma:**
- FOC transform modüllerini bağla
- PI controller parametreleri hesapla
- SVPWM ile 3-faz PWM üret

**Tahmini Süre:** 20-25 saat

---

#### Hafta 12: Motor Control Sistemi

**Hedef:** Tam FOC motor kontrol sistemi

**Okunacak Dökümanlar:**
1. 📘 `Motor_Control/three_phase_pwm_ug.pdf`
2. 📘 `Motor_Control/encoder_interface_ug.pdf`
3. 📘 `Motor_Control/adc_scaling_ug.pdf`
4. 📘 `Motor_Control/bldc_estimator_ug.pdf` (sensorless için)

**Pratik Çalışma:**
- Tam FOC control loop implementasyonu
- Encoder feedback okuma
- ADC ile akım ölçümü
- Closed-loop speed control

**Sistem Mimarisi:**
```
Encoder → Position/Speed → PI Controller → FOC Transforms → SVPWM → Motor
   ↑                                                                 ↓
ADC ← Current Sensors ← Shunt Resistors ← Power Inverter ←────────┘
```

**Tahmini Süre:** 25-30 saat

---

## 📚 Döküman Okuma Stratejisi

### Hızlı Tarama (1. Okuma)
1. İçindekiler tablosunu incele
2. Özet/abstract'i oku
3. Block diagram'ları incele
4. Example konfigürasyonları not al
5. **Süre:** Toplam sayfanın ~20%'si kadar

### Detaylı İnceleme (2. Okuma)
1. Register map'i not et
2. Timing diagram'larını çiz
3. Code example'ları çalıştır
4. Constraints'leri anla
5. **Süre:** Toplam sayfanın ~60%'i kadar

### Referans Kullanım (Gerektiğinde)
1. Sadece ihtiyaç duyulan bölümü oku
2. Quick reference olarak kullan
3. Troubleshooting guide'ına bak

---

## 🛠️ Pratik Proje Önerileri

### Seviye 1: Başlangıç Projeleri
1. **LED Blinker** (1 saat)
   - Basit GPIO kullanımı
   - Clock divider
   
2. **UART Echo** (2 saat)
   - Seri haberleşme
   - FIFO kullanımı

3. **Button Debounce** (3 saat)
   - State machine
   - Timer kullanımı

### Seviye 2: Orta Düzey Projeler
1. **I2C Sensor Reader** (8 saat)
   - I2C master
   - EEPROM okuma/yazma
   
2. **SPI Flash Programmer** (10 saat)
   - SPI protocol
   - Command sequencing

3. **PWM LED Dimmer** (5 saat)
   - PWM generation
   - Duty cycle control

### Seviye 3: İleri Projeler
1. **RISC-V "Hello World" System** (20 saat)
   - MIV_RV32 + UART + GPIO
   - Bare-metal C programming
   - Interrupt handling

2. **HDMI Test Pattern Generator** (25 saat)
   - Display timing controller
   - Frame buffer DDR interface
   - Multiple resolutions

3. **Image Processing Demo** (30 saat)
   - Bayer demosaicing
   - Color space conversion
   - DDR buffering

### Seviye 4: Master Projeler
1. **RISC-V SoC with Peripherals** (40 saat)
   - MIV_RV32 + AXI4 bus
   - Multiple peripherals
   - FreeRTOS port
   - Multi-threaded application

2. **4K Video Pipeline** (50 saat)
   - MIPI CSI-2 input
   - Real-time processing
   - HDMI 2.0 output
   - DDR4 bandwidth optimization

3. **FOC Motor Control** (60 saat)
   - PMSM/BLDC control
   - Encoder feedback
   - Current sensing
   - GUI control panel (PC software)

---

## 📖 Tavsiye Edilen Okuma Sırası

### Öncelik 1: Herkes İçin Zorunlu
1. ✅ `KOD_ORNEKLERI.md` - HDL kod örnekleri
2. ✅ `IP_Cores/CoreGPIO_HB.pdf` - En basit peripheral
3. ✅ `RISC-V/MIV_RV32 v3.1 User Guide.pdf` - Soft processor

### Öncelik 2: Embedded System Geliştirme
1. ✅ `IP_Cores/CoreAXI4Interconnect_HB.pdf` - Bus architecture
2. ✅ `IP_Cores/CoreUART_HB.pdf` - Communication
3. ✅ `Firmware_Drivers/` dizinindeki driver guide'lar

### Öncelik 3: Video/Image Processing
1. ✅ `Video_IP/Display_Controller_User_Guide.pdf`
2. ✅ `Video_IP/HDMI_TX_IP_User_Guide.pdf`
3. ✅ `Video_IP/Bayer_Interpolation_IP_User_Guide.pdf`

### Öncelik 4: Motor Control
1. ✅ `Motor_Control/foc_transforms_ug.pdf`
2. ✅ `Motor_Control/space_vector_modulation_ug.pdf`
3. ✅ `Motor_Control/three_phase_pwm_ug.pdf`

---

## 🎓 Öğrenme Kaynakları

### Online Kaynaklar
- **Microchip University:** https://mu.microchip.com/fpga-training
- **PolarFire SoC GitHub:** https://github.com/polarfire-soc
- **Libero Forum:** https://www.microchip.com/forums/f512.aspx

### Referans Kitaplar
1. "Verilog HDL: A Guide to Digital Design and Synthesis" - Samir Palnitkar
2. "Digital Design and Computer Architecture" - Harris & Harris
3. "FPGA Prototyping by Verilog Examples" - Pong P. Chu

### Video Tutorials
- YouTube: "Microchip FPGA" kanalı
- YouTube: "PolarFire SoC Training"

---

## ✅ İlerleme Takibi

### Haftalık Checklist

**Hafta 1:**
- [ ] PolarFire FPGA mimarisini anladım
- [ ] LUT/FF/DSP kaynaklarını hesaplayabiliyorum
- [ ] İlk Libero projesini oluşturdum

**Hafta 2:**
- [ ] Verilog ile basit modül yazdım
- [ ] VHDL syntax'ını öğrendim
- [ ] LED blinker projesini tamamladım

**Hafta 3:**
- [ ] AHB-Lite protokolünü anladım
- [ ] Bus timing diagram çizebiliyorum
- [ ] Multi-slave sistem tasarladım

**Hafta 4:**
- [ ] AXI4 protokolünü öğrendim
- [ ] DMA transfer yapabildim
- [ ] Bandwidth hesaplayabiliyorum

**Hafta 5:**
- [ ] GPIO, UART, Timer kullandım
- [ ] Peripheral driver yazdım
- [ ] PC ile haberleştim

**Hafta 6:**
- [ ] I2C master implementasyonu yaptım
- [ ] SPI ile flash memory erişimi
- [ ] Sensör datası okudum

**Hafta 7:**
- [ ] MIV_RV32 sistemi oluşturdum
- [ ] C programı yazdım ve çalıştırdım
- [ ] Interrupt handler yazdım

**Hafta 8:**
- [ ] L1 cache'li sistem kurdum
- [ ] AXI4 bus üzerinde multi-peripheral
- [ ] JTAG debug kullandım

**Hafta 9:**
- [ ] HDMI test pattern çıkışı
- [ ] Display controller ile multi-layer
- [ ] MIPI interface anladım

**Hafta 10:**
- [ ] Image processing pipeline kurdum
- [ ] Real-time işleme yaptım
- [ ] DDR frame buffer yönettim

**Hafta 11:**
- [ ] FOC transform'ları kullandım
- [ ] SVPWM algoritması çalıştırdım
- [ ] PI controller ayarladım

**Hafta 12:**
- [ ] Tam FOC sistemi tamamladım
- [ ] Motor speed control yaptım
- [ ] Closed-loop sistem çalıştırdım

---

## 🎯 Başarı Kriterleri

### Seviye 1: Başlangıç (Hafta 1-4)
- ✅ Verilog/VHDL syntax bilgisi
- ✅ Basit module yazabilme
- ✅ Libero SoC kullanımı
- ✅ Simulation yapabilme

### Seviye 2: Orta (Hafta 5-8)
- ✅ IP core entegrasyonu
- ✅ Bus protocol anlayışı
- ✅ RISC-V sistem tasarımı
- ✅ C/Assembly programlama

### Seviye 3: İleri (Hafta 9-12)
- ✅ Video pipeline tasarımı
- ✅ Real-time processing
- ✅ Motor control algoritmaları
- ✅ Karmaşık sistem entegrasyonu

---

## 📝 Notlar

### Önemli İpuçları
1. **Kod okuma > kod yazma:** Önce mevcut örnekleri incele
2. **Küçük adımlar:** Her seferinde bir IP/feature ekle
3. **Simulasyon:** Hardware'a yüklemeden önce test et
4. **Dokümantasyon:** Kendi notlarını tut
5. **Community:** Forum'larda soru sor, cevap ver

### Zaman Yönetimi
- **Günlük:** 2-3 saat çalışma (haftada 5 gün)
- **Haftalık:** 10-15 saat toplam
- **12 hafta:** ~150-180 saat total
- **Gerçekçi süre:** 3-4 ay (part-time)

### Gereksinimler
- **Hardware:** PolarFire FPGA evaluation board (önerilir ama zorunlu değil)
- **Software:** Libero SoC 2025.1 (ücretsiz license ile çalışır)
- **PC:** 16GB+ RAM, SSD, Windows/Linux
- **Bilgi:** Temel programlama (C/Python), dijital elektronik

---

## 🚀 Sonraki Adımlar

### Bu Hafta Başla!
1. **Şimdi:** `KOD_ORNEKLERI.md` dosyasını oku (30 dakika)
2. **Bugün:** İlk Verilog modülünü yaz (1 saat)
3. **Bu Hafta:** Libero SoC'yi kur ve ilk projeyi oluştur

### 1 Ay Sonra
- 4-5 IP core kullanabiliyor olmalısın
- Basit AHB/AXI sistemler tasarlayabilmelisin
- Simulasyon ve synthesis yapabiliyor olmalısın

### 3 Ay Sonra
- RISC-V sistem tasarlayıp C programı çalıştırabilmelisin
- Video veya motor control projesinden birini tamamlamış olmalısın
- Karmaşık SoC sistemleri tasarlayabiliyor olmalısın

---

**Son Güncelleme:** 17 Ocak 2026  
**Hazırlayan:** GitHub Copilot - FPGA Training Curriculum Generator  
**Versiyon:** 1.0 - Comprehensive 12-Week Plan
