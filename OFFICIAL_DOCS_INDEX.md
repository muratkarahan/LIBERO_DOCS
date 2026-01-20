# Libero SoC 2025.1 - Resmi Dökümanlar İndeksi

Bu döküman Libero SoC 2025.1 kurulum dizininden (`C:\Microchip\Libero_SoC_2025.1`) çıkarılan resmi IP Core ve FPGA tasarım dökümanlarını içerir.

## 📊 İstatistikler

Toplam bulunan PDF: **600+**  
Kopyalanan kategoriler: **4 ana kategori**  
Kopyalanan PDF sayısı: **90 döküman**

---

## 📁 Kategoriler ve İçerikler

### 1. RISC-V İşlemciler (MiV - Mi-V)

**Konum:** `official_docs/RISC-V/`  
**Toplam PDF:** 20  

#### Mi-V RV32 Soft Core Processors

Microchip'in PolarFire ve SmartFusion2 FPGA'lar için RISC-V tabanlı soft-core işlemcileri.

**Sürümler:**
- MIV_RV32 v3.0.100 - Temel RV32IMC işlemci
- MIV_RV32 v3.1.100 - Geliştirilmiş sürüm
- MIV_RV32 v3.1.200 - En güncel sürüm (2025)

**MIV_RV32IMA_L1_AHB v2.x** - L1 cache ve AHB bus interface'li RV32IMA işlemci
**MIV_RV32IMA_L1_AXI v2.x** - L1 cache ve AXI4 bus interface'li RV32IMA işlemci  
**MIV_RV32IMAF_L1_AHB v2.x** - Floating-point destekli RV32IMAF işlemci
**MIV_RV32IMC v2.1.100** - Kompakt RV32IMC variant

**Önemli Dökümanlar:**
- `MIV_RV32 v3.1 User Guide.pdf` - Kullanıcı kılavuzu
- `MIV_RV32 v3.1 Design Guide.pdf` - Tasarım kılavuzu
- `MIV_RV32 Migration Guide.pdf` - Versiyon geçiş kılavuzu
- `MIV_RV32 v3.1 Release Notes.pdf` - Sürüm notları
- `riscv-spec-20191213.pdf` - RISC-V ISA spesifikasyonu
- `riscv-privileged-20211203.pdf` - Privileged mimarisi
- `riscv-debug-release v0.13.2.pdf` - Debug spesifikasyonu

**Kapsamlı Konular:**
- RISC-V RV32I/M/A/C/F instruction sets
- AHB-Lite ve AXI4 bus interface tasarımı
- L1 instruction ve data cache implementasyonu
- Debug ve JTAG interface
- Interrupt controller (PLIC)
- Memory protection (PMP)
- Performance optimization
- Libero SoC entegrasyonu

---

### 2. DirectCore IP Cores

**Konum:** `official_docs/IP_Cores/`  
**Toplam PDF:** 25

Bus Fabric ve Interconnect IP'leri için kapsamlı kullanım kılavuzları.

**Bus Bridges:**
- `CoreAXI4Interconnect_HB.pdf` - AXI4 interconnect fabric
- `CoreAXItoAHBL_HB.pdf` - AXI4 to AHB-Lite bridge
- `CoreAHBtoAPB3_HB.pdf` - AHB to APB3 bridge
- `CoreAPB3_HB.pdf` - APB3 bus fabric
- `coreahblite_ug.pdf` - AHB-Lite interconnect

**Peripherals:**
- `CoreGPIO_HB.pdf` - General Purpose I/O controller
- `CoreUART_HB.pdf` - UART controller (AHB interface)
- `CoreUARTapb_HB.pdf` - UART controller (APB3 interface)
- `CoreI2C_HB.pdf` - I2C master/slave controller
- `CoreSPI_HB.pdf` - SPI master/slave controller
- `CoreTimer_HB.pdf` - Programmable timer
- `CorePWM_HB.pdf` - PWM generator

**Advanced IP:**
- `CoreAXI4DMAController_UG.pdf` - DMA controller with AXI4
- `CoreFIR_PF_UG.pdf` - FIR filter (PolarFire optimized)
- `corefft_ug.pdf` - Fast Fourier Transform
- `CoreReset_PF_HB.pdf` - Reset controller
- `CoreJTAGDebug_UG.pdf` - JTAG debug interface
- `CoreTCAM_HB.pdf` - Ternary CAM

**Her döküman şunları içerir:**
- IP core mimarisi ve block diagram
- Register map ve konfigürasyon
- Timing diagram'ları
- Libero SmartDesign entegrasyonu
- Firmware driver örnekleri
- Resource utilization (LUT/FF/RAM)

---

### 3. Video & Image Processing IP

**Konum:** `official_docs/Video_IP/`  
**Toplam PDF:** 30

Görüntü işleme ve video interface IP'leri.

**Video Interfaces:**
- `HDMI_RX_IP_User_Guide.pdf` - HDMI 2.0 receiver
- `HDMI_TX_IP_User_Guide.pdf` - HDMI 2.0 transmitter
- `MIPI_CSI2_Receiver_Decoder_IP_User_Guide.pdf` - MIPI CSI-2 RX
- `MIPI_CSI-2_Transmitter_User_Guide.pdf` - MIPI CSI-2 TX
- `MIPI_DSI_Transmitter_User_Guide.pdf` - MIPI DSI TX
- `DisplayPort_IP_User_Guide.pdf` - DisplayPort RX/TX
- `Display_Controller_User_Guide.pdf` - Display timing controller

**Image Processing:**
- `Bayer_Interpolation_IP_User_Guide.pdf` - Bayer pattern demosaicing
- `Image_Enhancement_IP_User_Guide.pdf` - Brightness/contrast/gamma
- `Image_Edge_Detection_User_Guide.pdf` - Sobel/Canny edge detection
- `Color_Space_Conversion_User_Guide.pdf` - RGB ↔ YCbCr
- `Image_Scaler_User_Guide.pdf` - Bilinear/bicubic scaling
- `Alpha_Blending_User_Guide.pdf` - Alpha compositing
- `Gamma_Correction_IP_User_Guide.pdf` - Gamma LUT
- `Pattern_Generator_User_Guide.pdf` - Test pattern generator
- `Histogram_User_Guide.pdf` - Histogram statistics

**Advanced Processing:**
- `JPEG_Decoder_IP_User_Guide.pdf` - Hardware JPEG decoder
- `JPEG_Encoder_User_Guide.pdf` - Hardware JPEG encoder
- `CNN_Accelerator_IP_User_Guide.pdf` - Convolutional neural network
- `Median_Filter_User_Guide.pdf` - Noise reduction
- `Defective_Pixel_Correction.pdf` - Dead pixel correction

**Video Memory Management:**
- `DDR_AXI4_Arbiter_IP.pdf` - Frame buffer arbiter
- `DDR_Read_IP_User_Guide.pdf` - Video DMA reader
- `DDR_Write_IP_User_Guide.pdf` - Video DMA writer
- `VDMA_User_Guide.pdf` - Video DMA controller

**Tüm IP'ler PolarFire FPGA için optimize edilmiştir ve 4K resolution desteği sunar.**

---

### 4. Motor Control IP

**Konum:** `official_docs/Motor_Control/`  
**Toplam PDF:** 15

FOC (Field Oriented Control) ve motor kontrol IP'leri.

**FOC Transform Engines:**
- `foc_transforms_ug.pdf` - Clarke & Park transformations
- `space_vector_modulation_ug.pdf` - SVPWM modulation
- `FOC_TRANSFORMS_User_Guide.pdf` - Coordinate transforms

**Controllers:**
- `pi_controller_ug.pdf` - PI controller
- `speed_id_iq_pi_controller_ug.pdf` - Speed & current PI loops
- `three_phase_pwm_ug.pdf` - 3-phase PWM generator
- `pwm_scaling_ug.pdf` - PWM dead-time insertion
- `sequence_controller_ug.pdf` - Motor sequencing FSM

**Sensor Interfaces:**
- `encoder_interface_ug.pdf` - Incremental encoder
- `resolver_interface_ug.pdf` - Resolver to digital
- `hall_interface_ug.pdf` - Hall sensor decoder
- `adc_scaling_ug.pdf` - ADC signal conditioning
- `sinc3_filter_ug.pdf` - Delta-sigma ADC filter

**Estimators:**
- `bldc_estimator_ug.pdf` - Sensorless BLDC
- `open_loop_manager_ug.pdf` - V/Hz open loop
- `rate_limiter_ug.pdf` - Acceleration limiter
- `stepper_theta_generation_ug.pdf` - Stepper motor control

**Uygulama Alanları:**
- PMSM (Permanent Magnet Synchronous Motor)
- BLDC (Brushless DC Motor)
- Induction motors
- Stepper motors
- Servo drives

---

## 🔍 Ek Kaynaklar

### Bulunamayan Ama Önemli Dökümanlar

Aşağıdaki dökümanlar Libero kurulum dizininde mevcuttur ancak henüz kopyalanmamıştır:

**Libero SoC Ana Dökümanları:**
- Libero SoC User Guide (HTML help system)
- SmartDesign User Guide
- Constraint Management Guide
- Timing Analysis Guide
- Synthesis User Guide (Synplify Pro)
- Place & Route User Guide

**FPGA Datasheet'leri:**
- PolarFire FPGA Datasheet
- PolarFire SoC Datasheet  
- SmartFusion2 SoC FPGA Datasheet
- IGLOO2 FPGA Datasheet
- RTG4 Radiation-Tolerant FPGA Datasheet

**Firmware & Software:**
- PolarFire SoC MSS User Guide
- Bare Metal Drivers
- FreeRTOS BSP Documentation
- SoftConsole IDE User Guide
- SmartHLS (High-Level Synthesis) User Guide

---

## 📖 Kullanım Önerileri

### Yeni Başlayanlar İçin
1. **MIV_RV32 v3.1 User Guide.pdf** - RISC-V soft core'a giriş
2. **CoreGPIO_HB.pdf** - Basit peripheral örneği
3. **Display_Controller_User_Guide.pdf** - Video pipeline örneği

### Orta Seviye
1. **CoreAXI4Interconnect_HB.pdf** - Bus fabric tasarımı
2. **foc_transforms_ug.pdf** - Motor kontrol algoritmaları
3. **Image_Enhancement_IP_User_Guide.pdf** - Image processing pipeline

### İleri Seviye
1. **CoreAXI4DMAController_UG.pdf** - High-performance DMA
2. **CNN_Accelerator_IP_User_Guide.pdf** - Neural network acceleration
3. **riscv-privileged-20211203.pdf** - RISC-V system architecture

---

## 🔗 İlgili Dosyalar

- [KOD_ORNEKLERI.md](KOD_ORNEKLERI.md) - HDL kod örnekleri
- [LIBERO_TCL_FLOW_GUIDE.md](LIBERO_TCL_FLOW_GUIDE.md) - TCL automation
- [README.md](README.md) - Genel proje özeti

---

## 📝 Notlar

- **Versiyon:** Tüm dökümanlar Libero SoC 2025.1 sürümüne aittir
- **Güncellik:** Ocak 2026 itibarıyla günceldir
- **Dil:** Tüm dökümanlar İngilizce'dir
- **Format:** PDF (print-ready, hyperlinked)

**Son Güncelleme:** 17 Ocak 2026  
**Oluşturan:** GitHub Copilot - Libero Documentation Extraction Tool
