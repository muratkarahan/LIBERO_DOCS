# AXI ve GT (Gigabit Transceiver) Eğitim Soruları

## 📚 Eğitim Planı

### **Bölüm 1: AXI Bus Protokolü Temelleri**
1. Libero SoC'de AXI4, AXI4-Lite ve AXI4-Stream protokolleri arasındaki farklar nelerdir? Hangi durumlarda hangisini kullanmalıyım?

2. CoreAXI4Interconnect IP'sini nasıl yapılandırırım? Master ve slave sayıları, adres mapping ve arbitration ayarları nasıl yapılır?

3. Basit bir AXI4-Lite slave register bloğu Verilog kodunu yazabilir misin? Read ve write işlemleri için handshake sinyallerini göster.

4. AXI4-Lite ile AXI4 Full arasında ne zaman geçiş yapmalıyım? Burst transfer'ler ne zaman gereklidir?

5. SmartDesign'da AXI interconnect kullanarak 3 master (Mi-V CPU, DMA, Fabric Master) ve 5 slave (GPIO, UART, DDR, Custom IP1, Custom IP2) bağlantısı nasıl yapılır?

### **Bölüm 2: AXI Timing ve Constraints**
6. AXI bus sinyalleri için SDC timing constraint'leri nasıl yazılır? Clock domain crossing varsa ne yapmalıyım?

7. AXI transaction timeout mekanizması nasıl implement edilir? Deadlock durumlarından nasıl korunurum?

8. AXI bus'ta back-pressure handling (READY sinyali) nasıl çalışır? Performans optimizasyonu için neler yapılabilir?

### **Bölüm 3: Mi-V RISC-V ile AXI Entegrasyonu**
9. Mi-V RV32 processor'ı nasıl AXI memory-mapped slave'lere bağlarım? Memory map nasıl yapılandırılır?

10. Mi-V ile DMA controller'ı AXI üzerinden nasıl kullanırım? DMA transfer başlatma ve completion interrupt'ları nasıl handle edilir?

11. Mi-V üzerinde çalışan C kodundan AXI-connected GPIO'ya nasıl yazarım? Firmware örneği ver.

### **Bölüm 4: Gigabit Transceiver (GT) Temelleri**
12. PolarFire SoC'deki GT (XCVR) blokları nelerdir? Hangi protokolleri destekler (PCIe, Ethernet, Aurora, custom)?

13. GT_LANE primitive'ini nasıl instantiate ederim? TX ve RX data path, clock recovery, ve equalization ayarları nelerdir?

14. SERDES eye diagram ve bit error rate (BER) testleri Libero'da nasıl yapılır? Built-in PRBS pattern generator var mı?

### **Bölüm 5: GT ile AXI Entegrasyonu**
15. 10G Ethernet MAC IP'sini GT ile nasıl bağlarım? AXI4-Stream interface kullanarak packet transfer nasıl yapılır?

16. PCIe endpoint IP'si ile GT bağlantısı nasıl kurulur? AXI4 memory-mapped interface üzerinden PCIe TLP'leri nasıl gönderilir?

17. Custom high-speed protocol için GT + AXI4-Stream wrapper nasıl tasarlanır? Flow control ve error handling implement et.

### **Bölüm 6: Gelişmiş Konular**
18. Multi-lane GT configuration (x4, x8) nasıl yapılır? Lane bonding ve alignment mekanizması nedir?

19. GT'ler için I/O placement constraint'leri (PDC) nasıl yazılır? Differential pair routing kuralları nelerdir?

20. AXI SmartConnect vs CoreAXI4Interconnect - performans karşılaştırması ve kullanım senaryoları?

### **Bölüm 7: Pratik Proje Örnekleri**
21. PROJE: Mi-V CPU + AXI DDR controller + 10G Ethernet (GT) sistemi tasarla. SmartDesign hierarchy göster.

22. PROJE: AXI DMA ile GT SERDES arasında yüksek hızlı data streaming sistemi. TCL build script'i ile birlikte.

23. PROJE: Dual GT lane (PCIe x2) + AXI bridge + Mi-V CPU ile PCIe endpoint sistemi. Timing constraint'leri dahil.

---

## 🎯 Eğitim Akışı

**Her soru için agent'tan öğreneceksiniz:**
1. Teorik açıklama
2. Kod örnekleri (Verilog/VHDL)
3. SmartDesign yapılandırması
4. TCL script örnekleri
5. Timing constraint'ler
6. Best practices

**Tahmini Süre:** 4-6 saat (her soru ~10-15 dakika)

---

## 📝 Notlar

- Her soruyu sırayla agent'a sorun
- Kod örneklerini not alın veya kopyalayın
- Anlamadığınız yerlerde detay isteyin
- Pratik projeleri kendi workspace'inizde deneyin

**Başlamak için terminalde agent'a ilk soruyu yazın!**
