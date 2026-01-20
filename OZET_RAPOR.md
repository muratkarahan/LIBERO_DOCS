# LIBERO SoC FPGA VE DONANIM KOD ÖRNEKLERİ ÖZET RAPORU
Tarih: 17.01.2026 18:13

## 1. BULUNAN PROJE KLASÖRLERİ

### Ana Libero Döküman Klasörü
- **Konum:** C:\Users\murat\Documents\GitHub\LIBERO_DOCS
- **İçerik:** Libero TCL Flow Guide ve kopyalanan örnekler

### PolarFire SoC Projeleri
1. **Icicle Kit Reference Design**
   - Konum: C:\Users\murat\Documents\GitHub\icicle-kit-reference-design
   - FPGA: PolarFire SoC MPFS250T_ES
   - İçerik: Mikroişlemci subsystem (MSS) referans tasarımı

2. **PolarFire SoC Discovery Kit**
   - Konum: C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design
   - İçerik: Discovery kit donanım referans tasarımı
  
3. **PolarFire SoC Video Kit**
   - Konum: C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design
   - İçerik: H.264 video işleme referans tasarımı

## 2. KOD YAZIM ÖRNEKLERİ

### TCL Scripting
- Libero projesi oluşturma
- Kısıtlama (constraint) dosyaları ekleme
- Design flow otomasyonu
- IP core konfigürasyonu

### HDL Örnekleri
- VHDL ve Verilog modülleri
- AXI4 bus arabirimleri
- CoreAPB3 periferik bus
- DMA kontrolcüleri

## 3. DONANIM TASARIM KONULARI

### Desteklenen FPGA Aileler
- PolarFire SoC (MPFS)
- SmartFusion2
- IGLOO2
- RTG4

### IP Core'lar
1. **CoreAPB3** - APB3 bus arabirimi
2. **COREAXI4DMACONTROLLER** - AXI4 DMA
3. **COREAXI4INTERCONNECT** - AXI4 interconnect
4. **MIV_IHC** - Mi-V Inter-Hart Communication

## 4. KOPYALANAN DOSYALAR

### Dosya İstatistikleri
- **Toplam Dosya:** 376
- **TCL Betikleri:** 362  
- **Markdown Dökümanları:** 14

### Klasör Yapısı
- **code_examples:** 0 dosya
- **icicle-kit-examples:** 95 dosya
- **polarfire-discovery-examples:** 129 dosya
- **polarfire-video-examples:** 151 dosya

## 5. FPGA TASARIM WORKFLOW

### 1. Proje Oluşturma (TCL)
```tcl
new_project -name "my_design" -location "./my_project" -family "PolarFireSoC"
```

### 2. HDL Dosyaları Ekleme
```tcl
create_links -hdl_source {./hdl/top.v}
```

### 3. Constraint Ekleme
```tcl
create_links -sdc {./constraint/timing.sdc}
create_links -io_pdc {./constraint/io.pdc}
```

### 4. Design Flow Çalıştırma
```tcl
run_tool -name {SYNTHESIZE}
run_tool -name {PLACEROUTE}  
run_tool -name {VERIFYTIMING}
```

## 6. ÖNEMLI TASARIM KONULARI

### Clock Management
- PLL konfigürasyonu
- Clock domain crossing (CDC)
- Timing constraint tanımlama

### Memory Interfaces
- DDR4 controller
- LSRAM/uSRAM kullanımı
- External memory interface

### High-Speed Interfaces  
- PCIe
- Gigabit Ethernet
- USB

### Debugging
- SmartDebug kullanımı
- ChipScope benzeri debug tools
- JTAG programming

## 7. SONUÇ VE ÖNERİLER

Tüm Libero ile ilgili dökümanlar ve kod örnekleri **C:\Users\murat\Documents\GitHub\LIBERO_DOCS** klasörü altında toplandı.

### Klasör İçeriği:
1. **LIBERO_TCL_FLOW_GUIDE.md** - Temel TCL kullanım kılavuzu
2. **icicle-kit-examples/** - Icicle Kit örnekleri  
3. **polarfire-discovery-examples/** - Discovery Kit örnekleri
4. **polarfire-video-examples/** - Video Kit örnekleri

### Önerilen Çalışma Sırası:
1. LIBERO_TCL_FLOW_GUIDE.md dökümanını inceleyin
2. Basit bir örnek projeyle başlayın (icicle-kit-examples)
3. TCL scriptleri ile otomasyonu öğrenin
4. Kendi tasarımınızı geliştirin

---
**Not:** Bu rapor otomatik olarak oluşturulmuştur.
