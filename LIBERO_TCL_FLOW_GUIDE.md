# 🎯 Libero SoC TCL Tasarım Akışı - İnteraktif Rehber

> **PolarFire SoC Video Kit** için TCL tabanlı FPGA tasarım akışının detaylı açıklaması

---

## 📑 İçindekiler

- [Genel Bakış](#genel-bakış)
- [Proje Yapılandırması](#proje-yapılandırması)
- [Tasarım Akış Diyagramı](#tasarım-akış-diyagramı)
- [Adım Adım TCL Akışı](#adım-adım-tcl-akışı)
- [IP Core Sistemi](#ip-core-sistemi)
- [SmartDesign Hiyerarşisi](#smartdesign-hiyerarşisi)
- [Constraint Yönetimi](#constraint-yönetimi)
- [Build & Run](#build--run)
- [Proje Dosya Yapısı](#proje-dosya-yapısı)
- [Komut Referansı](#komut-referansı)

---

## 🎬 Genel Bakış

### Video Kit Tasarımları

| Tasarım | Libero Versiyon | Açıklama | Proje Adı |
|---------|----------------|----------|-----------|
| **H264 Legacy** | 2023.2 | Kompakt H.264 video encoder | `VKPFSOC_H264` |
| **H264_MM** | 2023.2 | Modular H.264 pipeline | `VKPFSOC_H264_MM` |
| **RAW_BAYER** | 2023.2 | Raw kamera sensör pipeline | `VKPFSOC_RAW_BAYER` |
| **TSN** | 2024.1 | Time-Sensitive Networking | `VKPFSOC_TSN` |

### FPGA Özellikleri

```yaml
Device: MPFS250TS (PolarFire SoC)
Package: FCG1152
Speed Grade: -1
Die Voltage: 1.0V / 1.05V
HDL: Verilog
Tool: Libero SoC v2023.2 / v2024.1
```

---

## 🔧 Proje Yapılandırması

### 1. Başlangıç Kontrolü

<details>
<summary><b>📋 Versiyon Kontrolü</b></summary>

```tcl
# Libero versiyonunu kontrol et
set libero_version 2023.2

if {[string compare [string range [get_libero_version] 0 5] "$libero_version"]==0} {
    puts "✓ Libero $libero_version detected."
} else {
    error "✗ Incorrect Libero version. Please use Libero $libero_version"
}
```

**Ne yapıyor?**
- Kullanıcının Libero versiyonunu okur
- Tasarım gereksinimiyle karşılaştırır
- Uyumsuzlukta hata vererek devam etmeyi engeller

</details>

<details>
<summary><b>📁 Yol Uzunluğu Kontrolü (Windows)</b></summary>

```tcl
if { [lindex $tcl_platform(os) 0] == "Windows" } {
    if {[string length [pwd]] < 90} {
        puts "✓ Project path length OK."
    } else {
        error "✗ Path too long! Please reduce path length."
    }
}
```

**Neden önemli?**
- Windows 260 karakter yol limiti
- Libero iç dizinler ekleyince aşabilir
- Kısa yol = daha az hata

**💡 Tavsiye:** Projeyi `C:\Projects\VideoKit\` gibi kısa yolda oluştur

</details>

### 2. Komut Satırı Argümanları

<details>
<summary><b>⚙️ Argüman İşleme Sistemi</b></summary>

```tcl
# Argüman formatları:
# SYNTHESIZE:1              → Flag (0 veya 1)
# project_name:MyProject    → Değer atama

if { $::argc > 0 } {
    foreach arg $::argv {
        if {[string match "*:*" $arg]} {
            set temp [split $arg ":"]
            set [lindex $temp 0] "[lindex $temp 1]"
            puts "Setting [lindex $temp 0] = [lindex $temp 1]"
        } else {
            set $arg 1
            puts "Enabling $arg"
        }
    }
}
```

**Kullanım Örnekleri:**

```bash
# Sadece proje oluştur
libero SCRIPT:MPFS_VIDEO_KIT_H264_REFERENCE_DESIGN.tcl

# Sentez + Place&Route
libero SCRIPT:MPFS_VIDEO_KIT_H264_REFERENCE_DESIGN.tcl \
    SYNTHESIZE:1 PLACEROUTE:1

# Tam akış + programlama
libero SCRIPT:MPFS_VIDEO_KIT_H264_REFERENCE_DESIGN.tcl \
    SYNTHESIZE:1 PLACEROUTE:1 VERIFY_TIMING:1 \
    HSS_UPDATE:1 PROGRAM:1
```

</details>

---

## 📊 Tasarım Akış Diyagramı

```mermaid
graph TD
    A[🚀 Başlat] --> B[Versiyon Kontrolü]
    B --> C[Proje Oluştur]
    C --> D[IP Core'ları İndir]
    D --> E[MSS Yapılandır]
    E --> F[HDL Dosyalarını İmport Et]
    F --> G[IP Instance'ları Oluştur]
    G --> H[SmartDesign Hiyerarşisi]
    H --> I[Constraint Import]
    I --> J{SYNTHESIZE?}
    J -->|Evet| K[Synplify Pro]
    J -->|Hayır| P[Bitir]
    K --> L{PLACEROUTE?}
    L -->|Evet| M[Place & Route]
    L -->|Hayır| P
    M --> N{VERIFY_TIMING?}
    N -->|Evet| O[Timing Analizi]
    N -->|Hayır| P
    O --> Q{PROGRAM?}
    Q -->|Evet| R[FlashPro]
    Q -->|Hayır| P
    R --> P[✅ Tamamlandı]
    
    style A fill:#4CAF50,stroke:#2E7D32,color:#fff
    style P fill:#4CAF50,stroke:#2E7D32,color:#fff
    style K fill:#2196F3,stroke:#1565C0,color:#fff
    style M fill:#FF9800,stroke:#E65100,color:#fff
    style O fill:#9C27B0,stroke:#6A1B9A,color:#fff
    style R fill:#F44336,stroke:#C62828,color:#fff
```

---

## 🔨 Adım Adım TCL Akışı

### Adım 1: Proje Oluşturma

<details open>
<summary><b>📦 new_project Komutu</b></summary>

```tcl
new_project \
    -location $project_dir \
    -name $project_name \
    -hdl {VERILOG} \
    -family {PolarFireSoC} \
    -die {MPFS250TS} \
    -package {FCG1152} \
    -speed {-1} \
    -die_voltage {1.0} \
    -part_range {IND} \
    -adv_options {IO_DEFT_STD:LVCMOS 1.8V}
```

**Parametreler:**

| Parametre | Değer | Açıklama |
|-----------|-------|----------|
| `-location` | `./VKPFSOC_H264` | Proje dizini |
| `-name` | `VKPFSOC_H264` | Proje adı |
| `-family` | `PolarFireSoC` | FPGA ailesi |
| `-die` | `MPFS250TS` | Chip modeli (250K LE + RISC-V) |
| `-package` | `FCG1152` | BGA-1152 paket |
| `-speed` | `-1` | En hızlı speed grade |
| `-die_voltage` | `1.0` | Core voltage (V) |
| `-part_range` | `IND` | Industrial (-40°C to +100°C) |

**Libero Oluşturur:**
```
VKPFSOC_H264/
├── VKPFSOC_H264.prjx        ← Proje dosyası
├── component/               ← IP instance'ları
├── constraint/              ← Timing/IO constraint'ler
├── hdl/                     ← HDL source'lar
├── synthesis/               ← Synplify çıktıları
└── designer/                ← P&R sonuçları
```

</details>

---

### Adım 2: IP Core İndirme

<details>
<summary><b>🌐 download_core - IP Kütüphanesi</b></summary>

#### Video Pipeline IP'leri

```tcl
# Kamera Interface
download_core -vlnv {Microchip:SolutionCore:mipicsi2rxdecoderPF:4.7.0} \
    -location {www.microchip-ip.com/repositories/DirectCore}

# Görüntü İşleme
download_core -vlnv {Microsemi:SolutionCore:Bayer_Interpolation:4.7.0} \
    -location {www.microchip-ip.com/repositories/DirectCore}

download_core -vlnv {Microsemi:SolutionCore:Image_Enhancement:4.4.0} \
    -location {www.microchip-ip.com/repositories/DirectCore}

# Video Codec
download_core -vlnv {Microchip:SolutionCore:H264_Encoder:2.0.0} \
    -location {www.microchip-ip.com/repositories/DirectCore}
```

#### VLNV Formatı

```
Vendor : Library : Name : Version
   ↓        ↓        ↓       ↓
Microchip:SolutionCore:H264_Encoder:2.0.0
```

**Vendor'lar:**
- `Actel` → Eski Actel IP'leri
- `Microsemi` → Microsemi dönemi IP'leri  
- `Microchip` → Yeni Microchip IP'leri

**Library Tipleri:**
- `DirectCore` → Ücretsiz temel IP'ler
- `SolutionCore` → Gelişmiş IP'ler (lisans gerekebilir)
- `SgCore` → PolarFire'a özel IP'ler

</details>

<details>
<summary><b>📹 İndirilen IP'ler ve Görevleri</b></summary>

| IP Adı | Versiyon | Fonksiyon | Lisans |
|--------|----------|-----------|--------|
| **mipicsi2rxdecoderPF** | 4.7.0 | MIPI CSI-2 kamera interface | ✅ Free |
| **Bayer_Interpolation** | 4.7.0 | Raw Bayer → RGB dönüşümü | ✅ Free |
| **Image_Enhancement** | 4.4.0 | Keskinlik, kontrast | ✅ Free |
| **Gamma_Correction** | 4.3.0 | Gamma düzeltme | ✅ Free |
| **IMAGE_SCALER** | 4.1.0 | Resize işlemi | ✅ Free |
| **RGBtoYCbCr** | 4.4.0 | RGB → YUV dönüşümü | ✅ Free |
| **H264_Encoder** | 2.0.0 | H.264 video sıkıştırma | ⚠️ Licensed |
| **PF_CCC** | 2.2.220 | Clock Control (PLL) | ✅ Free |
| **DDR_AXI4_ARBITER_PF** | 2.1.0 | DDR bellek arbitrasyon | ✅ Free |
| **CoreAPB3** | 4.2.100 | APB3 bus | ✅ Free |

**⚠️ Lisans Notu:** H.264 Encoder evaluation lisansı 1 saat sonra durdurulur. Tam lisans gerekir.

</details>

---

### Adım 3: MSS Konfigürasyonu

<details>
<summary><b>🖥️ Microprocessor Subsystem (MSS)</b></summary>

#### MSS Nedir?

**MSS (Microprocessor Subsystem)** = PolarFire SoC'nin işlemci kısmı:

```
┌─────────────────────────────────────────────┐
│           PolarFire SoC MPFS250TS           │
├─────────────────────────────────────────────┤
│  MSS (Hard IP)              FPGA Fabric     │
│  ├─ 4x U54 RISC-V (Linux)   ├─ 250K LE     │
│  ├─ 1x E51 Monitor          ├─ DSP blocks  │
│  ├─ DDR4 Controller         ├─ RAM blocks  │
│  ├─ Ethernet MAC x2         └─ User logic  │
│  ├─ USB, SD/eMMC                            │
│  ├─ I2C, SPI, UART                          │
│  └─ FIC (Fabric Interface)                  │
└─────────────────────────────────────────────┘
```

#### MSS Üretme Akışı

```tcl
# 1. MSS Configurator çalıştır
exec $mss_config_loc \
    -GENERATE \
    -CONFIGURATION_FILE:$src_path/MSS_VIDEO_KIT/H264/MSS_VIDEO_KIT_H264.cfg \
    -OUTPUT_DIR:${src_path}/MSS_VIDEO_KIT/H264/

# 2. Üretilen component'i import et
import_mss_component -file "$src_path/MSS_VIDEO_KIT/H264/MSS_VIDEO_KIT_H264.cxz"
```

**Üretilen Dosyalar:**
- `MSS_VIDEO_KIT_H264.cxz` → Libero component
- `MSS_VIDEO_KIT_H264.xml` → Configuration metadata
- `MPFS_*.h` → C header dosyaları (software için)

</details>

<details>
<summary><b>⚙️ MSS Konfigürasyon Parametreleri</b></summary>

#### Örnek .cfg Dosyası İçeriği:

```ini
[MSS_CONFIG]
# CPU Cluster
CPU_FREQ = 600MHz
L2_CACHE_SIZE = 2MB

# DDR4
DDR_TYPE = DDR4
DDR_WIDTH = 64bit
DDR_SIZE = 2GB

# Peripherals
MAC0_ENABLE = TRUE
MAC1_ENABLE = TRUE
USB_ENABLE = TRUE
SD_ENABLE = TRUE
MMUART0_ENABLE = TRUE

# Fabric Interface Controllers (FIC)
FIC0_WIDTH = 64bit
FIC1_WIDTH = 64bit
FIC0_ENABLE = TRUE
```

**FIC (Fabric Interface Controller):**
- MSS ↔ FPGA iletişim kanalı
- AXI4 protokolü
- Video data, kontrol sinyalleri

</details>

---

### Adım 4: HDL Source İmport

<details>
<summary><b>📝 hdl_source.tcl Dosyası</b></summary>

```tcl
# HDL dosyalarını proje kütüphanesine ekle

# Verilog dosyaları
configure_vlnv -component {video_fifo} -library {work} \
    -file {./hdl/video_fifo.v}

configure_vlnv -component {apb3_if} -library {work} \
    -file {./hdl/apb3_if.v}

# VHDL dosyaları (eğer varsa)
configure_vlnv -component {controller} -library {work} \
    -file {./hdl/controller.vhd} -language {VHDL}

# Hierarchy oluştur
build_design_hierarchy
```

**configure_vlnv Parametreleri:**
- `-component` → Modül adı
- `-library` → Kütüphane (genelde "work")
- `-file` → Dosya yolu
- `-language` → HDL dili (Verilog/VHDL)

</details>

---

### Adım 5: IP Core Instance Oluşturma

<details>
<summary><b>🎛️ create_and_configure_core</b></summary>

#### H.264 Encoder Örneği

```tcl
create_and_configure_core \
    -core_vlnv {Microchip:SolutionCore:H264_Encoder:2.0.0} \
    -component_name {H264_Encoder_C0} \
    -params {
        "G_HRES:1920"              # Horizontal Resolution
        "G_VRES:1072"              # Vertical Resolution
        "G_DDR_AXI_DW:512"         # DDR AXI width (bit)
        "G_QFACTOR:30"             # Quality (1-51, düşük=yüksek kalite)
        "G_16x16_INTRA_PRED:1"     # Intra prediction aktif
        "G_SLICES:1"               # Slice sayısı
        "G_P_FRM:0"                # P-frame sayısı (0=I-frame only)
        "G_4K_EN:0"                # 4K desteği kapalı
    }
```

#### PLL (Clock) Örneği

```tcl
create_and_configure_core \
    -core_vlnv {Actel:SgCore:PF_CCC:2.2.220} \
    -component_name {PF_CCC_C0} \
    -params {
        "DLL_IN:133"               # Input clock: 133 MHz
        "GL0_0_IS_USED:true"       # Output 0 aktif
        "GL0_0_OUT_FREQ:125"       # Output 0: 125 MHz
        "GL0_0_DIV:8"              # Divider = 8
        "GL1_0_IS_USED:true"       # Output 1 aktif
        "GL1_0_OUT_FREQ:50"        # Output 1: 50 MHz
        "GL1_0_DIV:20"             # Divider = 20
    }
```

**Libero İşlemi:**
1. IP catalog'dan core'u bulur
2. Parametreleri uygular
3. HDL wrapper üretir (`smartgen/`)
4. `.cxz` component dosyası oluşturur

</details>

<details>
<summary><b>🔍 Ortak IP Parametreleri</b></summary>

#### Görüntü İşleme IP'leri

| Parametre | Açıklama | Tipik Değerler |
|-----------|----------|----------------|
| `G_HRES` | Yatay çözünürlük | 640, 1280, 1920, 3840 |
| `G_VRES` | Dikey çözünürlük | 480, 720, 1080, 2160 |
| `G_DATA_WIDTH` | Piksel bit genişliği | 8, 10, 12 |
| `G_PIXELS` | Paralel piksel sayısı | 1, 2, 4 |
| `G_FORMAT` | Veri formatı | 0=RAW, 1=RGB, 2=YUV |

#### AXI Interface

| Parametre | Açıklama | Tipik Değerler |
|-----------|----------|----------------|
| `AXI_DATA_WIDTH` | Bus genişliği | 32, 64, 128, 512 |
| `AXI_ID_WIDTH` | ID bit sayısı | 4 (16 master) |
| `NO_OF_READ_CHANNELS` | Read kanal sayısı | 1, 2, 4 |
| `NO_OF_WRITE_CHANNELS` | Write kanal sayısı | 1, 2, 4 |

</details>

---

### Adım 6: SmartDesign Hiyerarşisi

<details>
<summary><b>🎨 SmartDesign Nedir?</b></summary>

**SmartDesign** = Libero'nun grafik blok diyagram editörü

```
┌─────────────────────────────────────────────────────────┐
│                   VKPFSOC_TOP (Top Level)               │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────┐       ┌────────────────┐             │
│  │              │       │                │             │
│  │  MSS_VIDEO   │◄─────►│ Video_Pipeline │             │
│  │  _KIT_H264   │  FIC  │                │             │
│  │              │       │                │             │
│  └──────────────┘       └────────────────┘             │
│         │                       │                      │
│         │ DDR4                  │                      │
│         ▼                       ▼                      │
│  ┌──────────────┐       ┌────────────────┐             │
│  │   DDR PHY    │       │   CLOCKS_AND   │             │
│  │              │       │     RESETS     │             │
│  └──────────────┘       └────────────────┘             │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

</details>

<details>
<summary><b>🔧 SmartDesign Oluşturma TCL</b></summary>

#### 1. SmartDesign Yaratma

```tcl
# SmartDesign nesnesi oluştur
create_smartdesign -sd_name {h264_top}

# Auto-promote'u devre dışı bırak (manuel kontrol)
auto_promote_pad_pins -promote_all 0
```

#### 2. Port Tanımlama

```tcl
# Scalar (tek bit) giriş portu
sd_create_scalar_port -sd_name {h264_top} \
    -port_name {clk_i} \
    -port_direction {IN}

# Scalar çıkış portu
sd_create_scalar_port -sd_name {h264_top} \
    -port_name {data_valid_o} \
    -port_direction {OUT}

# Bus (çok bit) portu
sd_create_bus_port -sd_name {h264_top} \
    -port_name {data_i} \
    -port_direction {IN} \
    -port_range {[7:0]}

# INOUT (bidirectional) portu
sd_create_scalar_port -sd_name {h264_top} \
    -port_name {i2c_sda} \
    -port_direction {INOUT} \
    -port_is_pad {1}
```

**Port Direction:**
- `IN` → Giriş
- `OUT` → Çıkış
- `INOUT` → İki yönlü (I2C, DDR, vb.)

**port_is_pad:**
- `1` → FPGA pin (top-level I/O)
- `0` → İç sinyal

#### 3. Component Instance Ekleme

```tcl
# IP core'u SmartDesign'e ekle
sd_instantiate_component -sd_name {h264_top} \
    -component_name {H264_Encoder_C0} \
    -instance_name {H264_Encoder_0}

# Bir tane daha ekle (farklı instance)
sd_instantiate_component -sd_name {h264_top} \
    -component_name {PF_CCC_C0} \
    -instance_name {PLL_0}
```

#### 4. Bağlantı Yapma

```tcl
# İki pin arasında wire çiz
sd_connect_pins -sd_name {h264_top} \
    -pin_names {"H264_Encoder_0:clk_i" "PLL_0:GL0_0"}

# Port'tan instance'a bağlantı
sd_connect_pins -sd_name {h264_top} \
    -pin_names {"clk_i" "PLL_0:REF_CLK"}

# Bus bağlantısı (otomatik width match)
sd_connect_pins -sd_name {h264_top} \
    -pin_names {"H264_Encoder_0:data_o[7:0]" "data_i"}
```

#### 5. Hierarchy Kaydetme

```tcl
# SmartDesign'i kaydet ve HDL wrapper üret
save_smartdesign -sd_name {h264_top}

# Tüm hierarchy'yi güncelle
build_design_hierarchy
```

</details>

<details>
<summary><b>🌳 Hiyerarşi Ağacı Örneği</b></summary>

```
VKPFSOC_TOP (SmartDesign)
├── MSS_VIDEO_KIT_H264 (MSS Component)
│   ├── CPU_SUBSYSTEM
│   ├── DDR_CONTROLLER
│   └── FIC_0, FIC_1
│
├── Video_Pipeline (SmartDesign)
│   ├── CAM_IOD_TIP_TOP (SmartDesign)
│   │   ├── CORERXIODBITALIGN_C1
│   │   └── PF_IOD_GENERIC_RX_C0
│   │
│   ├── IMX334_IF_TOP (SmartDesign)
│   │   └── mipicsi2rxdecoderPF_C0
│   │
│   ├── video_processing (SmartDesign)
│   │   ├── Bayer_Interpolation_C0
│   │   ├── Image_Enhancement_C0
│   │   ├── Gamma_Correction_C0
│   │   └── RGBtoYCbCr_C0
│   │
│   └── h264_top (SmartDesign)
│       ├── H264_Encoder_C0
│       └── H264_DDR_WRITE (HDL Module)
│
└── CLOCKS_AND_RESETS (SmartDesign)
    ├── PF_CCC_C0 (PLL #1)
    ├── PF_CCC_C2 (PLL #2)
    ├── CORERESET_PF_C1
    └── PF_OSC_C0
```

**TCL Sırası:**
1. En alt seviye IP'ler → `Bayer_Interpolation_C0.tcl`
2. Alt-hiyerarşi → `video_processing.tcl`
3. Üst-hiyerarşi → `Video_Pipeline.tcl`
4. Top-level → `VKPFSOC_TOP.tcl`

</details>

---

### Adım 7: Constraint İmport

<details>
<summary><b>⏱️ Timing Constraints (.sdc)</b></summary>

#### Otomatik Constraint Üretimi

```tcl
# PLL çıkışlarından otomatik clock constraint'leri üret
derive_constraints_sdc
```

**Üretilen SDC:**
```sdc
# Primary clocks
create_clock -name {REF_CLK} -period 10.000 \
    [get_ports REF_CLK]

# Generated clocks (PLL çıkışları)
create_generated_clock -name {CLK_125MHz} \
    -divide_by 1 -multiply_by 1 \
    -source [get_pins PF_CCC_C0/REF_CLK] \
    [get_pins PF_CCC_C0/GL0_0]

# Asynchronous clock groups
set_clock_groups -asynchronous \
    -group [get_clocks {CLK_125MHz}] \
    -group [get_clocks {CLK_50MHz}]
```

#### Manuel SDC İmport

```tcl
import_files -convert_EDN_to_HDL 0 \
    -sdc "${constraint_path}/user.sdc"

set_as_target -type {sdc} -file "${constraint_path}/user.sdc"
```

**user.sdc Örneği:**

```sdc
# Input delays
set_input_delay -clock {MIPI_CLK} -max 2.0 [get_ports CAM_DATA*]
set_input_delay -clock {MIPI_CLK} -min 0.5 [get_ports CAM_DATA*]

# Output delays
set_output_delay -clock {SYS_CLK} -max 3.0 [get_ports LED*]

# False paths
set_false_path -from [get_ports RESET_N]

# Multicycle paths
set_multicycle_path -setup 2 -from [get_clocks CLK_125MHz] \
    -to [get_clocks CLK_50MHz]
```

</details>

<details>
<summary><b>📌 I/O Constraints (.pdc)</b></summary>

#### I/O Pin Assignment

```tcl
import_files -convert_EDN_to_HDL 0 \
    -io_pdc "${constraint_path}/io/VIDEO_KIT_MAC.pdc" \
    -io_pdc "${constraint_path}/io/VIDEO_KIT_MMUART0.pdc" \
    -io_pdc "${constraint_path}/io/user.pdc"

set_as_target -type {io_pdc} -file "${constraint_path}/io/user.pdc"
```

**PDC Dosyası Örneği:**

```pdc
# Ethernet MAC
set_io -port_name {MAC_0_TXD[0]} \
    -pin_name {AE22} \
    -fixed {true} \
    -io_std {LVCMOS18} \
    -slew {fast} \
    -drive {12}

set_io -port_name {MAC_0_TXD[1]} \
    -pin_name {AF22} \
    -fixed {true} \
    -io_std {LVCMOS18}

# MIPI CSI-2 (Differential)
set_io -port_name {CAM1_RX_CLK_P} \
    -pin_name {F15} \
    -fixed {true} \
    -io_std {MIPI}

# I2C (Open-drain)
set_io -port_name {CAM1_SDA} \
    -pin_name {K21} \
    -fixed {true} \
    -io_std {LVCMOS18} \
    -out_drive {8} \
    -out_load {35}
```

**I/O Standard'ları:**
- `LVCMOS18` → 1.8V CMOS
- `LVCMOS33` → 3.3V CMOS
- `LVDS` → Low-Voltage Differential
- `MIPI` → MIPI D-PHY

</details>

<details>
<summary><b>🗺️ Floor Planning Constraints (.fp_pdc)</b></summary>

```tcl
import_files -convert_EDN_to_HDL 0 \
    -fp_pdc "${constraint_path}/fp/user.pdc"
```

**Floor Plan PDC:**

```pdc
# Macro placement (region constraint)
set_location H264_Encoder_C0_0 \
    -fixed {yes} \
    -region {R100C100:R120C120}

# RAM block placement
set_location video_fifo_0/mem_0 \
    -fixed {yes} \
    -region {R50C50}

# Routing constraint
set_routing_constraint \
    -net {video_data[*]} \
    -max_net_length {5000}
```

**Region Format:**
- `R100C100` → Row 100, Column 100
- `R100C100:R120C120` → Dikdörtgen bölge

</details>

---

### Adım 8: Tool Konfigürasyonu

<details>
<summary><b>🔧 Place & Route Ayarları</b></summary>

```tcl
configure_tool -name {PLACEROUTE} \
    -params {DELAY_ANALYSIS:MAX} \
    -params {EFFORT_LEVEL:true} \
    -params {MULTI_PASS_LAYOUT:true} \
    -params {NUM_MULTI_PASSES:5} \
    -params {REPAIR_MIN_DELAY:false} \
    -params {REPLICATION:true} \
    -params {TDPR:true} \
    -params {PDPR:false}
```

**Parametreler:**

| Parametre | Değer | Açıklama |
|-----------|-------|----------|
| `EFFORT_LEVEL` | true | Yüksek effort (daha uzun süre) |
| `MULTI_PASS_LAYOUT` | true | Çoklu seed deneme |
| `NUM_MULTI_PASSES` | 5 | 5 farklı seed |
| `REPLICATION` | true | Kritik yollarda register kopyalama |
| `TDPR` | true | Timing-Driven Place & Route |
| `REPAIR_MIN_DELAY` | false | Hold time fix devre dışı |

**💡 Optimizasyon Stratejisi:**
- Timing kapanmıyorsa → `NUM_MULTI_PASSES:10`
- Hızlı build için → `EFFORT_LEVEL:false`
- Yüksek frekans için → `TDPR:true`

</details>

<details>
<summary><b>📊 Timing Verification Ayarları</b></summary>

```tcl
configure_tool -name {VERIFYTIMING} \
    -params {CONSTRAINTS_COVERAGE:1} \
    -params {FORMAT:XML} \
    -params {MAX_PATHS_TIMING:5} \
    -params {MAX_PATHS_VIOLATION:20} \
    -params {SLACK_THRESHOLD_VIOLATION:0.0}
```

**Rapor Ayarları:**
- `FORMAT:XML` → Timing raporları XML formatında
- `MAX_PATHS_TIMING:5` → En iyi 5 yolu göster
- `MAX_PATHS_VIOLATION:20` → En kötü 20 violation

</details>

---

## 🚀 Build & Run

### Tasarım Akışını Çalıştırma

<details>
<summary><b>🏗️ Synthesis</b></summary>

```tcl
if {[info exists SYNTHESIZE]} {
    run_tool -name {SYNTHESIZE}
}
```

**Synplify Pro Akışı:**

```
1. RTL Parsing
   ├─ Verilog/VHDL syntax check
   ├─ Macro expansion
   └─ Hierarchy flattening

2. Optimization
   ├─ FSM extraction
   ├─ Resource sharing
   ├─ Retiming
   └─ Logic minimization

3. Technology Mapping
   ├─ LUT mapping
   ├─ RAM inference
   ├─ DSP inference
   └─ Clock tree

4. Output Generation
   ├─ .vm (Verilog netlist)
   ├─ .sdc (Timing constraints)
   └─ .srr (Synthesis report)
```

**Sonuçlar:**
```
synthesis/
├── VKPFSOC_TOP.vm              ← Gate-level netlist
├── VKPFSOC_TOP.sdc             ← Propagated constraints
├── VKPFSOC_TOP_comp.log        ← Synthesis log
└── VKPFSOC_TOP.srr             ← Resource report
```

**Resource Report Örneği:**
```
Resource Usage:
  LUTs:           45,234 / 250,000  (18%)
  Flip-Flops:     32,145 / 250,000  (13%)
  RAM Blocks:        125 / 2,772    (5%)
  DSP Blocks:         48 / 924      (5%)
  
Estimated Frequency: 156.3 MHz
```

</details>

<details>
<summary><b>📍 Place & Route</b></summary>

```tcl
if {[info exists PLACEROUTE]} {
    run_tool -name {PLACEROUTE}
}
```

**P&R Aşamaları:**

```
1. Import Netlist
   └─ .vm dosyasını oku

2. Floorplanning
   ├─ Macro placement
   ├─ I/O placement
   └─ Clock region assignment

3. Placement
   ├─ Global placement (simulated annealing)
   ├─ Legalization
   └─ Detailed placement

4. Clock Tree Synthesis (CTS)
   ├─ Clock buffer insertion
   ├─ Skew minimization
   └─ Duty cycle correction

5. Routing
   ├─ Global routing
   ├─ Track assignment
   └─ Detailed routing

6. Post-Route Optimization
   ├─ Timing repair
   ├─ Wire length reduction
   └─ Crosstalk fix
```

**Sonuçlar:**
```
designer/impl1/
├── VKPFSOC_TOP.pdb             ← Placement database
├── VKPFSOC_TOP.stp             ← Programming file
├── VKPFSOC_TOP_place_route.log
└── VKPFSOC_TOP_utilization.rpt
```

</details>

<details>
<summary><b>⏱️ Timing Verification</b></summary>

```tcl
if {[info exists VERIFY_TIMING]} {
    run_tool -name {VERIFYTIMING}
}
```

**Static Timing Analysis (STA):**

```
1. Timing Graph Construction
   ├─ Clock paths
   ├─ Data paths
   └─ Asynchronous paths

2. Delay Calculation
   ├─ Cell delays
   ├─ Wire delays
   └─ Clock skew

3. Setup/Hold Check
   ├─ Setup time violations
   ├─ Hold time violations
   └─ Recovery/Removal

4. Report Generation
   ├─ Worst paths
   ├─ Clock summary
   └─ Constraint coverage
```

**Timing Report Örneği:**

```
=== Setup Analysis ===
Clock Domain: CLK_125MHz (8.000 ns period)

Worst 5 Paths:
  Path 1: Slack = 0.234 ns (MET)
    Startpoint: video_pipeline/h264_enc/state_reg[3]
    Endpoint:   video_pipeline/h264_enc/addr_reg[15]
    Path Delay: 7.766 ns
    
  Path 2: Slack = 0.156 ns (MET)
    Startpoint: ddr_arbiter/read_fsm[2]
    Endpoint:   ddr_arbiter/burst_cnt[7]
    Path Delay: 7.844 ns

=== Hold Analysis ===
  Minimum Slack: 0.089 ns (MET)
  
=== Clock Summary ===
  CLK_125MHz:  125.0 MHz (achievable: 128.7 MHz)
  CLK_50MHz:    50.0 MHz (achievable: 52.1 MHz)
  
All constraints MET ✓
```

</details>

<details>
<summary><b>💾 Programming Data Generation</b></summary>

```tcl
if {[info exists GENERATE_PROGRAMMING_DATA]} {
    run_tool -name {GENERATEPROGRAMMINGDATA}
}
```

**Bitstream Üretimi:**

```
1. Bitstream Assembly
   ├─ Logic configuration
   ├─ Routing configuration
   ├─ I/O configuration
   └─ Clock configuration

2. eNVM/SPI Flash Integration
   ├─ Bootloader (HSS)
   ├─ Device tree overlay
   └─ User data

3. CRC Calculation
   └─ Error detection

4. Encryption (opsiyonel)
   └─ Bitstream security
```

**Üretilen Dosyalar:**
```
designer/impl1/
├── VKPFSOC_TOP.stp            ← FlashPro file
├── VKPFSOC_TOP.dat            ← Raw bitstream
├── VKPFSOC_TOP.map            ← Bitstream map
└── VKPFSOC_TOP_programming_info.txt
```

</details>

---

## 📁 Proje Dosya Yapısı

<details>
<summary><b>📂 Tam Dizin Ağacı</b></summary>

```
VKPFSOC_H264/
├── VKPFSOC_H264.prjx                    # Libero proje dosyası
│
├── component/                           # IP Instance'ları
│   ├── work/
│   │   ├── H264_Encoder_C0/
│   │   │   ├── H264_Encoder_C0.cxz      # Component metadata
│   │   │   └── H264_Encoder_C0_0.cfg    # Instance config
│   │   ├── PF_CCC_C0/
│   │   ├── mipicsi2rxdecoderPF_C0/
│   │   └── ...
│   └── Actel/                           # Libero core'lar
│
├── constraint/                          # Constraint Dosyaları
│   ├── io/
│   │   ├── VIDEO_KIT_MAC.pdc            # Ethernet I/O
│   │   ├── VIDEO_KIT_MMUART0.pdc        # UART I/O
│   │   └── user.pdc                     # User I/O
│   ├── fp/
│   │   └── user.pdc                     # Floor plan
│   ├── user.sdc                         # Timing constraints
│   └── VKPFSOC_TOP_derived_constraints.sdc
│
├── hdl/                                 # HDL Source Dosyaları
│   ├── video_fifo.v
│   ├── apb3_if.v
│   ├── data_packer_h264.v
│   └── ...
│
├── smartgen/                            # IP HDL Wrapper'ları
│   ├── H264_Encoder_C0/
│   │   ├── H264_Encoder_C0.v            # Top wrapper
│   │   └── components/                  # Internal modules
│   └── ...
│
├── synthesis/                           # Synthesis Çıktıları
│   ├── VKPFSOC_TOP.vm                   # Gate-level netlist
│   ├── VKPFSOC_TOP.sdc                  # Propagated SDC
│   ├── VKPFSOC_TOP_comp.log             # Compile log
│   ├── VKPFSOC_TOP.srr                  # Synthesis report
│   └── synlog/                          # Detailed logs
│
├── designer/                            # Place & Route
│   └── impl1/
│       ├── VKPFSOC_TOP.pdb              # Placement database
│       ├── VKPFSOC_TOP.stp              # Programming file
│       ├── VKPFSOC_TOP.adb              # Floorplan data
│       ├── VKPFSOC_TOP_ba.sdf           # Timing SDF
│       ├── VKPFSOC_TOP_compile_netlist_resources.rpt
│       ├── VKPFSOC_TOP_layout.log
│       └── VKPFSOC_TOP_timing_violations.xml
│
├── MSS_VIDEO_KIT/                       # MSS Configuration
│   └── H264/
│       ├── MSS_VIDEO_KIT_H264.cxz       # MSS component
│       ├── MSS_VIDEO_KIT_H264.cfg       # MSS config
│       ├── MSS_VIDEO_KIT_H264.xml       # XML metadata
│       ├── hss-envm-wrapper.hex         # Bootloader
│       ├── ENVM.cfg                     # eNVM client config
│       └── spiflash.cfg                 # SPI Flash config
│
└── stimulus/                            # Simulation (opsiyonel)
    └── testbench.v
```

</details>

---

## 📚 Komut Referansı

### Proje Yönetimi

```tcl
# Yeni proje oluştur
new_project -location <path> -name <name> -family <family> -die <part>

# Projeyi kaydet
save_project

# Projeyi kapat
close_project

# Proje ayarlarını güncelle
project_settings -hdl {VERILOG} -auto_update_modelsim_ini {1}
```

### IP Core Yönetimi

```tcl
# IP indir
download_core -vlnv {Vendor:Library:Name:Version} -location {url}

# IP instance oluştur
create_and_configure_core -core_vlnv {...} -component_name {...} -params {...}

# IP'yi güncelle
update_core -component_name {H264_Encoder_C0}
```

### SmartDesign

```tcl
# SmartDesign oluştur
create_smartdesign -sd_name {design_name}

# Port ekle
sd_create_scalar_port -sd_name {...} -port_name {...} -port_direction {IN|OUT|INOUT}
sd_create_bus_port -sd_name {...} -port_name {...} -port_range {[7:0]}

# Component ekle
sd_instantiate_component -sd_name {...} -component_name {...} -instance_name {...}

# Bağlantı yap
sd_connect_pins -sd_name {...} -pin_names {"pin1" "pin2"}
sd_connect_pins_to_constant -sd_name {...} -pin_names {"pin"} -value {GND|VCC}

# SmartDesign kaydet
save_smartdesign -sd_name {...}

# HDL wrapper üret
generate_component -component_name {...}
```

### HDL Import

```tcl
# HDL dosyası ekle
create_links -hdl_source {path/to/file.v}
configure_vlnv -component {name} -file {path} -library {work}

# Hierarchy oluştur
build_design_hierarchy

# Top module belirle
set_root -module {top_module::work}
```

### Constraint

```tcl
# SDC import
import_files -sdc {path/to/file.sdc}
derive_constraints_sdc

# PDC import
import_files -io_pdc {path/to/file.pdc}
import_files -fp_pdc {path/to/floor.pdc}

# Target belirle
set_as_target -type {sdc|io_pdc|fp_pdc} -file {path}

# Tool'a constraint ata
organize_tool_files -tool {SYNTHESIZE|PLACEROUTE|VERIFYTIMING} \
    -file {path} -module {top::work} -input_type {constraint}
```

### Tool Configuration

```tcl
# Tool ayarları
configure_tool -name {SYNTHESIZE|PLACEROUTE|VERIFYTIMING} \
    -params {PARAM_NAME:value}

# Tool çalıştır
run_tool -name {SYNTHESIZE|PLACEROUTE|VERIFYTIMING|GENERATEPROGRAMMINGDATA|PROGRAMDEVICE}

# Tool sonuçlarını oku
open_tool -name {SYNTHESIZE}
```

### eNVM & SPI Flash

```tcl
# eNVM client ekle
configure_envm -cfg_file {path/to/ENVM.cfg}

# SPI Flash client ekle
configure_spiflash -cfg_file {path/to/spiflash.cfg}
```

### Export & Program

```tcl
# FlashPro Express export
export_fpe_job -job_name {name} -export_dir {path} -design_bitstream {1}

# FPGA programla
run_tool -name {PROGRAMDEVICE}
```

---

## 🎓 İleri Seviye Konular

### Multi-Pass Optimization

<details>
<summary><b>🔄 Timing Kapanmazsa</b></summary>

```tcl
configure_tool -name {PLACEROUTE} \
    -params {MULTI_PASS_LAYOUT:true} \
    -params {NUM_MULTI_PASSES:10} \
    -params {STOP_ON_FIRST_PASS:false} \
    -params {MULTI_PASS_CRITERIA:VIOLATIONS}
```

**Her pass farklı seed kullanır:**
- Seed 1 → En iyi slack: -0.245 ns
- Seed 2 → En iyi slack: -0.189 ns
- Seed 3 → En iyi slack: +0.034 ns ✓ PASS!

Libero en iyi sonucu seçer.

</details>

### Incremental Compile

<details>
<summary><b>⚡ Hızlı Yeniden Build</b></summary>

```tcl
# Sadece değişen modülleri re-synthesize et
configure_tool -name {SYNTHESIZE} \
    -params {SYNPLIFY_OPTIONS:set_option -incr_synthesis 1}

# Placement'ı koru, sadece route et
configure_tool -name {PLACEROUTE} \
    -params {INCRPLACEANDROUTE:true}
```

**Zaman Kazancı:**
- Full compile: ~45 dakika
- Incremental: ~8 dakika

</details>

### Scripted Automation

<details>
<summary><b>🤖 Tam Otomatik Akış</b></summary>

```bash
#!/bin/bash
# build_all.sh - Tüm tasarımları derle

DESIGNS=("H264" "H264_MM" "RAW_BAYER" "TSN")

for design in "${DESIGNS[@]}"; do
    echo "Building $design..."
    
    libero SCRIPT:MPFS_VIDEO_KIT_REFERENCE_DESIGN.tcl \
        ${design}:1 \
        SYNTHESIZE:1 \
        PLACEROUTE:1 \
        VERIFY_TIMING:1 \
        HSS_UPDATE:1 \
        SPIFLASH_DATA:1 \
        EXPORT_FPE:1 \
        SCRIPT_ARGS:batch_mode=1
    
    # Timing check
    if grep -q "All constraints MET" designer/impl1/*_timing*.txt; then
        echo "✓ $design: Timing OK"
    else
        echo "✗ $design: Timing FAIL"
        exit 1
    fi
done
```

</details>

---

## 🔍 Troubleshooting

### Sık Karşılaşılan Hatalar

<details>
<summary><b>❌ "Incorrect Libero version"</b></summary>

**Hata:**
```
Error: Incorrect Libero version. Please use Libero 2023.2
```

**Çözüm:**
1. Libero versiyonunu kontrol et: `Help → About Libero SoC`
2. Doğru versiyon TSN için `2024.1`, diğerleri için `2023.2`
3. Gerekirse [Microchip sitesinden](https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/fpga/libero-software-later-versions) indir

</details>

<details>
<summary><b>❌ "Path too long"</b></summary>

**Hata:**
```
Error: Path to project is too long, please reduce the path
```

**Çözüm:**
```bash
# Kötü (97 karakter)
C:\Users\YourName\Documents\Projects\FPGA\PolarFire\VideoKit\Designs\H264\VKPFSOC_H264\

# İyi (35 karakter)
C:\Projects\VideoKit\VKPFSOC_H264\
```

</details>

<details>
<summary><b>❌ "License not available for H264_Encoder"</b></summary>

**Hata:**
```
Warning: H264_Encoder will run with evaluation license (1 hour limit)
```

**Çözüm:**
- Evaluation: 1 saat sonra encoder durur
- Production: Microchip'ten lisans satın al
- Geliştirme: RAW_BAYER tasarımını kullan (encoder yok)

</details>

<details>
<summary><b>❌ Timing Violations</b></summary>

**Hata:**
```
Error: Setup violation: -0.453 ns
```

**Çözüm Stratejileri:**

1. **Multi-pass artır:**
```tcl
configure_tool -name {PLACEROUTE} -params {NUM_MULTI_PASSES:20}
```

2. **Constraint gevşet (dikkatli!):**
```sdc
# 125 MHz yerine 120 MHz dene
create_clock -period 8.333 [get_pins PLL/GL0_0]
```

3. **Critical path'i optimize et:**
```tcl
# Register replication
configure_tool -name {PLACEROUTE} -params {REPLICATION:true}
```

4. **Floor planning ekle:**
```pdc
# Kritik modülleri yakına yerleştir
set_location h264_encoder_0 -region {R100C100:R110C110}
set_location ddr_arbiter_0 -region {R100C120:R110C130}
```

</details>

---

## 📖 Ek Kaynaklar

### Dokümanlar

- [Libero SoC User Guide](https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/fpga/libero-software-later-versions)
- [PolarFire SoC Documentation](https://www.microchip.com/en-us/products/fpgas-and-plds/system-on-chip-fpgas/polarfire-soc-fpgas)
- [Video Kit User Guide](https://github.com/polarfire-soc/polarfire-soc-documentation)

### TCL Referansları

- [Libero TCL Command Reference](https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/fpga/libero-software-later-versions#Documents%20and%20Downloads)
- [SmartDesign TCL Commands](https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/fpga/libero-software-later-versions)

### GitHub Repositories

- [PolarFire SoC Video Kit](https://github.com/polarfire-soc/polarfire-soc-video-kit-reference-design)
- [Meta PolarFire SoC Yocto](https://github.com/polarfire-soc/meta-polarfire-soc-yocto-bsp)
- [Linux Examples](https://github.com/polarfire-soc/polarfire-soc-linux-examples)

---

## 🎯 Hızlı Başlangıç Checklist

- [ ] Libero SoC 2023.2 veya 2024.1 kurulu
- [ ] Proje yolu < 90 karakter
- [ ] Repository klonlandı
- [ ] Tasarım seçildi (H264/H264_MM/RAW_BAYER/TSN)
- [ ] Build argümanları belirlendi
- [ ] `libero SCRIPT:...` komutu çalıştırıldı
- [ ] Synthesis tamamlandı
- [ ] Place & Route tamamlandı
- [ ] Timing doğrulandı
- [ ] Programming file üretildi
- [ ] FPGA programlandı

---

**📅 Son Güncelleme:** 2026-01-06  
**✍️ Yazar:** GitHub Copilot  
**📌 Versiyon:** 1.0

---

<p align="center">
  <i>Bu dokümantasyon PolarFire SoC Video Kit için TCL tabanlı FPGA tasarım akışını detaylandırmaktadır.</i>
</p>
