# Libero SoC 2025.1 - Resmi IP Dökümanları

> Microchip Libero SoC 2025.1 kurulum dizininden çıkarılan resmi IP Core ve FPGA tasarım dökümanları

---

## 📊 Özet İstatistikler

| Kategori | PDF Sayısı | Açıklama |
|----------|------------|----------|
| **RISC-V İşlemciler** | 16 | Mi-V soft-core processors (RV32I/M/A/C/F) |
| **DirectCore IP** | 7 | Bus bridges, peripherals, timers |
| **Video & Image IP** | 20 | HDMI, MIPI, image processing |
| **Motor Control** | 10 | FOC, PWM, encoder/resolver interfaces |
| **TOPLAM** | **53** | **Kopyalanan PDF Dökümanlar** |

---

## 📁 Dizin Yapısı

```
official_docs/
├── RISC-V/                    # Mi-V RISC-V soft processors
│   ├── MIV_RV32/             # RV32IMC variants
│   ├── MIV_RV32IMA_L1_AHB/   # With L1 cache + AHB
│   ├── MIV_RV32IMA_L1_AXI/   # With L1 cache + AXI4
│   ├── MIV_RV32IMAF_L1_AHB/  # With FPU support
│   └── MIV_RV32IMC/          # Compact variant
│
├── IP_Cores/                  # DirectCore peripherals
│   ├── CoreAXI4*.pdf         # AXI4 interconnects
│   ├── CoreGPIO*.pdf         # GPIO controllers
│   ├── CoreUART*.pdf         # UART controllers
│   └── Core[I2C|SPI|Timer]*.pdf
│
├── Video_IP/                  # Video & imaging
│   ├── HDMI_[RX|TX]*.pdf     # HDMI interfaces
│   ├── MIPI_CSI2*.pdf        # MIPI camera
│   ├── Display*.pdf          # Display controllers
│   └── Image_*.pdf           # Image processing
│
└── Motor_Control/             # Motor control
    ├── FOC_*.pdf             # Field oriented control
    ├── PWM*.pdf              # PWM generators
    └── *_interface*.pdf      # Sensor interfaces
```

---

## 🎯 Hızlı Başlangıç Kılavuzu

### Yeni Başlayanlar

1. **RISC-V Soft Core Tasarımı**
   - `RISC-V/MIV_RV32 v3.1 User Guide.pdf` - Temel kullanım
   - `RISC-V/MIV_RV32 v3.1 Design Guide.pdf` - Tasarım örnekleri

2. **Basit Peripheral Kullanımı**
   - `IP_Cores/CoreGPIO_HB.pdf` - GPIO kontrolü
   - `IP_Cores/CoreUART_HB.pdf` - Seri haberleşme

3. **Video Interface Başlangıç**
   - `Video_IP/Display_Controller_User_Guide.pdf` - Display sürme

### Orta Seviye

1. **Bus Architecture**
   - `IP_Cores/CoreAXI4Interconnect_HB.pdf` - AXI4 sistemleri
   - `IP_Cores/CoreAXItoAHBL_HB.pdf` - Bus bridge tasarımı

2. **Image Processing Pipeline**
   - `Video_IP/Bayer_Interpolation_IP_User_Guide.pdf` - ISP başlangıç
   - `Video_IP/Color_Space_Conversion_User_Guide.pdf` - Color processing

3. **Motor Control Basics**
   - `Motor_Control/three_phase_pwm_ug.pdf` - 3-faz PWM
   - `Motor_Control/encoder_interface_ug.pdf` - Position feedback

### İleri Seviye

1. **System Architecture**
   - `RISC-V/riscv-privileged-20211203.pdf` - RISC-V architecture
   - `IP_Cores/CoreAXI4DMAController_UG.pdf` - High-speed DMA

2. **Advanced Video**
   - `Video_IP/MIPI_CSI2_Receiver_Decoder_IP_User_Guide.pdf` - Camera interface
   - `Video_IP/JPEG_Encoder_User_Guide.pdf` - Hardware compression

3. **Motor Control Algorithms**
   - `Motor_Control/foc_transforms_ug.pdf` - Clarke/Park transforms
   - `Motor_Control/space_vector_modulation_ug.pdf` - SVPWM

---

## 📖 Önemli Dökümanlar

### RISC-V Kategorisi (16 PDF)

#### MIV_RV32 v3.1.200 (En Güncel)
- ✅ `MIV_RV32 v3.1 User Guide.pdf` (1.2 MB)
- ✅ `MIV_RV32 v3.1 Design Guide.pdf` (980 KB)
- ✅ `MIV_RV32 Migration Guide.pdf` (450 KB)
- ✅ `MIV_RV32 v3.1.200 Release Notes.pdf` (120 KB)

#### RISC-V Specifications
- ✅ `riscv-spec-20191213.pdf` - Unprivileged ISA
- ✅ `riscv-privileged-20211203.pdf` - Privileged ISA
- ✅ `riscv-debug-release v0.13.2.pdf` - Debug spec

#### Variants
- ✅ `MIV_RV32IMA_L1_AHB_HB.pdf` - L1 cache + AHB handbook
- ✅ `MIV_RV32IMA_L1_AXI_HB.pdf` - L1 cache + AXI handbook
- ✅ `MiV_RV32IMAF_L1_AHB_HB.pdf` - FPU variant

### IP Cores Kategorisi (7 PDF)

#### Bus Infrastructure
- ✅ `CoreAXI4Interconnect_HB.pdf` - Multi-master AXI4 fabric
- ✅ `CoreAXItoAHBL_HB.pdf` - AXI4 to AHB-Lite bridge
- ✅ `CoreAHBtoAPB3_HB.pdf` - AHB to APB3 bridge

#### Peripherals
- ✅ `CoreGPIO_HB.pdf` - 32-bit configurable GPIO
- ✅ `CoreUART_HB.pdf` - UART with FIFO
- ✅ `CoreI2C_HB.pdf` - I2C master/slave
- ✅ `CoreTimer_HB.pdf` - 32-bit timer/counter

### Video IP Kategorisi (20 PDF)

#### Video Interfaces
- ✅ `HDMI_RX_IP_User_Guide.pdf` - HDMI 2.0 receiver
- ✅ `HDMI_TX_IP_User_Guide.pdf` - HDMI 2.0 transmitter
- ✅ `MIPI_CSI2_Receiver_Decoder_IP_User_Guide.pdf` - Camera Serial Interface
- ✅ `MIPI_CSI-2_Transmitter_User_Guide.pdf` - CSI-2 TX
- ✅ `Display_Controller_User_Guide.pdf` - VESA timing controller

#### Image Processing
- ✅ `Bayer_Interpolation_IP_User_Guide.pdf` - Demosaicing
- ✅ `Image_Enhancement_IP_User_Guide.pdf` - Brightness/contrast
- ✅ `Color_Space_Conversion_User_Guide.pdf` - RGB ↔ YCbCr
- ✅ `Image_Scaler_User_Guide.pdf` - Bilinear scaling
- ✅ `Alpha_Blending_User_Guide.pdf` - Transparency
- ✅ `Gamma_Correction_IP_User_Guide.pdf` - Gamma curves

#### Advanced Processing
- ✅ `JPEG_Encoder_User_Guide.pdf` - Hardware JPEG compress
- ✅ `Median_Filter_User_Guide.pdf` - Noise reduction
- ✅ `Image_Edge_Detection_User_Guide.pdf` - Sobel/Canny

### Motor Control Kategorisi (10 PDF)

#### FOC (Field Oriented Control)
- ✅ `foc_transforms_ug.pdf` - Clarke/Park/Inverse Park
- ✅ `space_vector_modulation_ug.pdf` - SVPWM algorithm

#### Controllers & PWM
- ✅ `pi_controller_ug.pdf` - PI controller IP
- ✅ `three_phase_pwm_ug.pdf` - 3-phase PWM generator
- ✅ `pwm_scaling_ug.pdf` - Dead-time insertion

#### Sensor Interfaces
- ✅ `encoder_interface_ug.pdf` - Quadrature encoder
- ✅ `resolver_interface_ug.pdf` - Resolver to digital
- ✅ `hall_interface_ug.pdf` - Hall sensor decoder

#### Estimators
- ✅ `bldc_estimator_ug.pdf` - Sensorless BLDC
- ✅ `sinc3_filter_ug.pdf` - Delta-sigma ADC filter

---

## 🔍 Döküman Arama Tablosu

| Aranan Konu | İlgili Dökümanlar |
|-------------|-------------------|
| **RISC-V işlemci eklemek** | `MIV_RV32 v3.1 Design Guide.pdf` |
| **AXI4 bus oluşturmak** | `CoreAXI4Interconnect_HB.pdf` |
| **GPIO pin tanımlamak** | `CoreGPIO_HB.pdf` |
| **UART haberleşme** | `CoreUART_HB.pdf` |
| **I2C sensör okumak** | `CoreI2C_HB.pdf` |
| **HDMI görüntü çıkışı** | `HDMI_TX_IP_User_Guide.pdf` |
| **Kamera bağlamak** | `MIPI_CSI2_Receiver_Decoder_IP_User_Guide.pdf` |
| **Görüntü işleme** | `Image_Enhancement_IP_User_Guide.pdf` |
| **Motor sürmek (BLDC/PMSM)** | `foc_transforms_ug.pdf` + `three_phase_pwm_ug.pdf` |
| **Encoder okumak** | `encoder_interface_ug.pdf` |

---

## 📝 Kullanım Notları

### PDF Boyutları
- En küçük: ~100 KB (Release Notes)
- En büyük: ~5 MB (User Guide with examples)
- Ortalama: ~800 KB

### İçerik Kalitesi
✅ **Profesyonel** - Tüm dökümanlar Microchip resmi yayınları  
✅ **Güncel** - Libero SoC 2025.1 için hazırlanmış  
✅ **Kapsamlı** - Register maps, timing diagrams, code examples  
✅ **Hyperlink'li** - Çapraz referanslar tıklanabilir  

### Dil
Tüm dökümanlar **İngilizce** dilindedir.

---

## 🔗 İlgili Dosyalar

Ana dizindeki diğer kaynaklar:

- [OFFICIAL_DOCS_INDEX.md](../OFFICIAL_DOCS_INDEX.md) - Detaylı döküman indeksi
- [KOD_ORNEKLERI.md](../KOD_ORNEKLERI.md) - HDL kod örnekleri
- [LIBERO_TCL_FLOW_GUIDE.md](../LIBERO_TCL_FLOW_GUIDE.md) - TCL automation
- [README.md](../README.md) - Ana proje özeti

---

## ⚙️ Kaynak Bilgisi

**Kurulum Dizini:** `C:\Microchip\Libero_SoC_2025.1`  
**Toplam Bulunan PDF:** 600+ (MegaVault + Designer + SmartHLS)  
**Kopyalanan PDF:** 53 (En önemli IP'ler)  
**Çıkarılma Tarihi:** 17 Ocak 2026  

---

## 📞 Destek

**Microchip Teknik Destek:**
- Web: https://www.microchip.com/support
- Forum: https://www.microchip.com/forums/f512.aspx (FPGA)
- GitHub: https://github.com/polarfire-soc

**Libero SoC İndirme:**
- https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/fpga/libero-software-later-versions

---

*Bu koleksiyon Libero SoC 2025.1 resmi dökümanlarından derlenmiştir. Tüm haklar Microchip Technology Inc.'e aittir.*
