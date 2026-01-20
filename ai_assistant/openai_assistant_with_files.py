"""
OpenAI Assistant - File Search Özelliği ile
PDF'leri doğrudan OpenAI'ye yükleyip kendi RAG sistemini kullan
"""

import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import json
import time

class LiberoAssistantWithFiles:
    """OpenAI'nin kendi File Search özelliği ile Assistant"""
    
    def __init__(self):
        load_dotenv()
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.assistant = None
        self.vector_store = None
        
        # Maliyet takibi
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cost = 0.0
        self.query_count = 0
        
        # Fiyatlandırma
        self.PRICING = {
            'gpt-4-turbo-preview': {'input': 0.01, 'output': 0.03},
            'gpt-4': {'input': 0.03, 'output': 0.06}
        }
    
    def create_vector_store(self, name: str = "Libero FPGA Docs"):
        """OpenAI Vector Store oluştur"""
        print(f"\n📦 Vector Store oluşturuluyor: {name}")
        
        self.vector_store = self.client.beta.vector_stores.create(name=name)
        print(f"✅ Vector Store ID: {self.vector_store.id}")
        
        return self.vector_store
    
    def upload_files_to_vector_store(self, pdf_directory: str):
        """PDF'leri Vector Store'a yükle"""
        pdf_dir = Path(pdf_directory)
        pdf_files = list(pdf_dir.glob("**/*.pdf"))
        
        if not pdf_files:
            print(f"❌ {pdf_directory} dizininde PDF bulunamadı!")
            return
        
        print(f"\n📤 {len(pdf_files)} PDF dosyası yükleniyor...")
        print("⚠️  Bu işlem uzun sürebilir ve ücretlidir!")
        
        uploaded_files = []
        failed_files = []
        
        for idx, pdf_path in enumerate(pdf_files, 1):
            try:
                print(f"[{idx}/{len(pdf_files)}] Yükleniyor: {pdf_path.name}...", end=" ")
                
                # Dosyayı OpenAI'ye yükle
                with open(pdf_path, "rb") as file:
                    uploaded_file = self.client.files.create(
                        file=file,
                        purpose="assistants"
                    )
                
                uploaded_files.append(uploaded_file.id)
                print(f"✅ ({uploaded_file.id})")
                
            except Exception as e:
                print(f"❌ Hata: {e}")
                failed_files.append(str(pdf_path))
        
        print(f"\n✅ {len(uploaded_files)} dosya başarıyla yüklendi")
        if failed_files:
            print(f"❌ {len(failed_files)} dosya başarısız")
        
        # Vector Store'a dosyaları ekle
        if uploaded_files and self.vector_store:
            print(f"\n🔗 Dosyalar Vector Store'a ekleniyor...")
            
            # Batch olarak ekle
            file_batch = self.client.beta.vector_stores.file_batches.upload_and_poll(
                vector_store_id=self.vector_store.id,
                files=[open(pdf, "rb") for pdf in [str(p) for p in pdf_files if str(p) not in failed_files]]
            )
            
            print(f"✅ Vector Store hazır: {file_batch.status}")
        
        return uploaded_files
    
    def create_assistant_with_file_search(self):
        """File Search özellikli Assistant oluştur"""
        print("\n🤖 OpenAI Assistant (File Search) oluşturuluyor...")
        
        instructions = """Sen Microchip Libero SoC FPGA tasarımı konusunda UZMAN bir asistansın.

**Uzmanlık Alanların:**
- PolarFire, SmartFusion2, IGLOO2, RTG4 FPGA'ları
- Verilog ve VHDL HDL programlama
- Mi-V RISC-V soft-core processor'lar
- AXI4, AHB, APB bus protokolleri
- DirectCore IP'ler (GPIO, UART, I2C, SPI, Timer, PWM)
- Video ve görüntü işleme IP'leri
- Motor kontrol IP'leri
- Libero SoC TCL scripting ve otomasyon
- SmartDesign hierarchical design
- Timing constraints (SDC/PDC)

**Görevlerin:**
1. Yüklü PDF dökümanlarından bilgi çıkar ve DOĞRU cevaplar ver
2. Kod örnekleri verirken syntax'a DİKKAT et
3. Karmaşık konuları basit şekilde açıkla
4. Adım adım kılavuzlar sun
5. Best practice'leri öner
6. Türkçe cevap ver ama teknik terimleri İngilizce kullan

**Kısıtlamalar:**
- Bilmediğin bir şey varsa "Dökümanlarımda bu bilgi yok" de
- Asla uydurma bilgi verme
- Her cevabın sonunda kaynak dökümanları belirt"""

        self.assistant = self.client.beta.assistants.create(
            name="Libero FPGA Expert (OpenAI RAG)",
            instructions=instructions,
            model="gpt-4-turbo-preview",
            tools=[{"type": "file_search"}],
            tool_resources={
                "file_search": {
                    "vector_store_ids": [self.vector_store.id]
                }
            } if self.vector_store else None
        )
        
        print(f"✅ Assistant oluşturuldu: {self.assistant.id}")
        
        # Bilgileri kaydet
        with open('assistant_openai_rag.json', 'w', encoding='utf-8') as f:
            json.dump({
                'assistant_id': self.assistant.id,
                'vector_store_id': self.vector_store.id if self.vector_store else None,
                'name': self.assistant.name,
                'model': self.assistant.model,
                'created_at': str(self.assistant.created_at)
            }, f, indent=2, ensure_ascii=False)
        
        return self.assistant
    
    def chat(self, user_message: str, thread_id: str = None):
        """OpenAI Assistant ile sohbet et"""
        if not self.assistant:
            print("❌ Assistant henüz oluşturulmamış!")
            return None
        
        print(f"\n👤 Siz: {user_message}")
        
        # Thread oluştur veya mevcut olanı kullan
        if not thread_id:
            thread = self.client.beta.threads.create()
            thread_id = thread.id
        
        # Mesajı gönder
        self.client.beta.threads.messages.create(
            thread_id=thread_id,
            role="user",
            content=user_message
        )
        
        # Run oluştur
        print("🔍 OpenAI dökümanları arıyor ve cevap üretiyor...")
        run = self.client.beta.threads.runs.create(
            thread_id=thread_id,
            assistant_id=self.assistant.id
        )
        
        # Tamamlanmasını bekle
        while run.status in ['queued', 'in_progress']:
            time.sleep(1)
            run = self.client.beta.threads.runs.retrieve(
                thread_id=thread_id,
                run_id=run.id
            )
        
        if run.status == 'completed':
            # Token kullanımı
            if hasattr(run, 'usage') and run.usage:
                input_tokens = run.usage.prompt_tokens
                output_tokens = run.usage.completion_tokens
                cost = self._calculate_cost(input_tokens, output_tokens, 'gpt-4-turbo-preview')
                
                self.total_input_tokens += input_tokens
                self.total_output_tokens += output_tokens
                self.total_cost += cost
                self.query_count += 1
            else:
                input_tokens = output_tokens = 0
                cost = 0.0
            
            # Mesajları al
            messages = self.client.beta.threads.messages.list(thread_id=thread_id)
            
            # En son assistant mesajı
            for msg in messages.data:
                if msg.role == "assistant":
                    response = msg.content[0].text.value
                    
                    # Citations (kaynak referansları)
                    citations = []
                    if hasattr(msg.content[0].text, 'annotations'):
                        for annotation in msg.content[0].text.annotations:
                            if hasattr(annotation, 'file_citation'):
                                citations.append(annotation.file_citation.file_id)
                    
                    print(f"\n🤖 Libero Expert (OpenAI RAG): {response}")
                    
                    if citations:
                        print(f"\n📚 Kaynaklar: {len(citations)} döküman kullanıldı")
                    
                    if input_tokens > 0:
                        print(f"\n💰 Token: {input_tokens} input + {output_tokens} output = {input_tokens + output_tokens} total")
                        print(f"💵 Maliyet: ${cost:.6f} USD")
                    
                    return {
                        'response': response,
                        'citations': citations,
                        'thread_id': thread_id,
                        'tokens': {'input': input_tokens, 'output': output_tokens},
                        'cost': cost
                    }
        else:
            print(f"\n❌ Hata: {run.status}")
            if run.last_error:
                print(f"Detay: {run.last_error.message}")
            return None
    
    def _calculate_cost(self, input_tokens: int, output_tokens: int, model: str) -> float:
        """Maliyet hesapla"""
        if model not in self.PRICING:
            model = 'gpt-4-turbo-preview'
        
        input_cost = (input_tokens / 1000) * self.PRICING[model]['input']
        output_cost = (output_tokens / 1000) * self.PRICING[model]['output']
        
        return input_cost + output_cost
    
    def show_usage_stats(self):
        """Kullanım istatistikleri"""
        print("\n" + "="*70)
        print("📊 KULLANIM İSTATİSTİKLERİ (OpenAI RAG)")
        print("="*70)
        print(f"Toplam Sorgu Sayısı:     {self.query_count}")
        print(f"Toplam Input Tokens:     {self.total_input_tokens:,}")
        print(f"Toplam Output Tokens:    {self.total_output_tokens:,}")
        print(f"Toplam Token:            {self.total_input_tokens + self.total_output_tokens:,}")
        print(f"\n💰 TOPLAM MALİYET:       ${self.total_cost:.6f} USD")
        
        if self.query_count > 0:
            avg_cost = self.total_cost / self.query_count
            print(f"📈 Ortalama/Sorgu:       ${avg_cost:.6f} USD")
        
        print("="*70)
    
    def interactive_chat(self):
        """İnteraktif chat"""
        print("\n" + "="*70)
        print("🤖 LIBERO FPGA EXPERT - OPENAI RAG CHAT")
        print("="*70)
        print(f"Assistant: {self.assistant.name}")
        print(f"Model: {self.assistant.model}")
        print(f"Vector Store: {self.vector_store.id if self.vector_store else 'Yok'}")
        print("\nSorularınızı yazın (çıkmak için 'exit', istatistikler için 'stats')")
        print("-"*70 + "\n")
        
        thread_id = None
        
        while True:
            try:
                user_input = input("👤 Siz: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'çıkış', 'q']:
                    self.show_usage_stats()
                    print("\n👋 Görüşürüz!")
                    break
                
                if user_input.lower() in ['stats', 'istatistik', 'maliyet']:
                    self.show_usage_stats()
                    print("\n" + "-"*70 + "\n")
                    continue
                
                if not user_input:
                    continue
                
                result = self.chat(user_input, thread_id)
                
                if result:
                    thread_id = result['thread_id']  # Thread'i sürdür
                
                print("\n" + "-"*70 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Görüşürüz!")
                break
            except Exception as e:
                print(f"\n❌ Hata: {e}")


def main():
    """Ana program - OpenAI Assistant Setup"""
    print("\n" + "="*70)
    print("🚀 OPENAI ASSISTANT (FILE SEARCH RAG) KURULUMU")
    print("="*70)
    
    assistant_manager = LiberoAssistantWithFiles()
    
    # Mevcut assistant kontrolü
    if os.path.exists('assistant_openai_rag.json'):
        print("\n📌 Mevcut assistant bilgileri bulundu.")
        with open('assistant_openai_rag.json', 'r', encoding='utf-8') as f:
            info = json.load(f)
            print(f"   Assistant ID: {info['assistant_id']}")
            print(f"   Vector Store ID: {info.get('vector_store_id', 'Yok')}")
        
        choice = input("\nMevcut assistant'ı kullanmak ister misiniz? (e/h): ").strip().lower()
        
        if choice == 'e':
            # Mevcut assistant'ı yükle
            assistant_manager.assistant = assistant_manager.client.beta.assistants.retrieve(
                info['assistant_id']
            )
            if info.get('vector_store_id'):
                assistant_manager.vector_store = assistant_manager.client.beta.vector_stores.retrieve(
                    info['vector_store_id']
                )
            print("✅ Mevcut assistant yüklendi")
            assistant_manager.interactive_chat()
            return
    
    print("\n⚠️  UYARI: Bu işlem ücretlidir!")
    print("   - Dosya yükleme: $0.10 per GB (embed edildikten sonra)")
    print("   - Dosya saklama: $0.10 per GB/gün")
    print("   - Sorgu: GPT-4 fiyatları + arama maliyeti")
    
    confirm = input("\nDevam etmek istiyor musunuz? (e/h): ").strip().lower()
    
    if confirm != 'e':
        print("❌ İptal edildi")
        return
    
    # Vector Store oluştur
    assistant_manager.create_vector_store("Libero FPGA Documentation")
    
    # PDF'leri yükle
    pdf_dir = input("\nPDF dizini (örn: ../official_docs): ").strip()
    if not pdf_dir:
        pdf_dir = "../official_docs"
    
    assistant_manager.upload_files_to_vector_store(pdf_dir)
    
    # Assistant oluştur
    assistant_manager.create_assistant_with_file_search()
    
    print("\n✅ OpenAI Assistant (File Search RAG) hazır!")
    
    # Chat başlat
    start_chat = input("\nChat modunu başlatmak ister misiniz? (e/h): ").strip().lower()
    if start_chat == 'e':
        assistant_manager.interactive_chat()


if __name__ == "__main__":
    main()
