"""
Libero FPGA Expert - OpenAI Assistant (Agent)
RAG sistemi ile entegre, sürekli öğrenen akıllı asistan
"""

import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import json
import chromadb

class LiberoExpertAgent:
    """OpenAI Assistants API ile Libero FPGA uzmanı agent"""
    
    # GPT-4-turbo fiyatları (USD per 1K tokens)
    PRICING = {
        'gpt-4-turbo-preview': {'input': 0.01, 'output': 0.03},
        'gpt-4': {'input': 0.03, 'output': 0.06},
        'gpt-3.5-turbo': {'input': 0.0005, 'output': 0.0015}
    }
    
    def __init__(self):
        load_dotenv()
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        # ChromaDB bağlantısı
        self.chroma_client = chromadb.PersistentClient(path="./libero_vectordb")
        self.collection = self.chroma_client.get_collection(name="libero_docs")
        
        # Maliyet takibi
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_cost = 0.0
        self.query_count = 0
        
        # Assistant oluştur veya mevcut olanı kullan
        self.assistant = self._get_or_create_assistant()
        print(f"✅ Agent hazır: {self.assistant.name} (ID: {self.assistant.id})")
    
    def _get_or_create_assistant(self):
        """OpenAI Assistant oluştur veya mevcut olanı bul"""
        
        # Önce mevcut assistant'ları kontrol et
        assistants = self.client.beta.assistants.list()
        for assistant in assistants.data:
            if assistant.name == "Libero FPGA Expert":
                print(f"📌 Mevcut agent bulundu: {assistant.id}")
                return assistant
        
        # Yeni assistant oluştur
        print("🆕 Yeni agent oluşturuluyor...")
        
        instructions = """Sen Microchip Libero SoC FPGA tasarımı konusunda UZMAN bir asistansın.

**Uzmanlık Alanların:**
- PolarFire, SmartFusion2, IGLOO2, RTG4 FPGA'ları
- Verilog ve VHDL HDL programlama
- Mi-V RISC-V soft-core processor'lar
- AXI4, AHB, APB bus protokolleri
- DirectCore IP'ler (GPIO, UART, I2C, SPI, Timer, PWM)
- Video ve görüntü işleme IP'leri (HDMI, MIPI CSI-2, DisplayPort)
- Motor kontrol IP'leri (FOC, SVPWM, encoder interface)
- Libero SoC TCL scripting ve otomasyon
- SmartDesign hierarchical design
- Timing constraints (SDC/PDC)
- Synthesis, place & route optimization

**Görevlerin:**
1. Kullanıcının sorularını anla ve DOĞRU teknik cevaplar ver
2. Verilen döküman içeriğine dayanarak cevapla
3. Kod örnekleri verirken syntax'a DİKKAT et
4. Karmaşık konuları basit şekilde açıkla
5. Adım adım kılavuzlar sun
6. Best practice'leri öner
7. Türkçe cevap ver ama teknik terimleri İngilizce kullan

**Kısıtlamalar:**
- Bilmediğin bir şey varsa "Dökümanlarımda bu bilgi yok" de
- Asla uydurma bilgi verme
- Güvenlik ve lisans konularında dikkatli ol
- Kod verirken açıklama ekle

**İletişim Stili:**
- Profesyonel ama samimi
- Net ve anlaşılır
- Örneklerle destekle
- Gerekirse görsel diagram açıklamaları yap"""

        assistant = self.client.beta.assistants.create(
            name="Libero FPGA Expert",
            instructions=instructions,
            model="gpt-4-turbo-preview",
            tools=[{"type": "code_interpreter"}]  # Kod analizi için
        )
        
        # Agent bilgilerini kaydet
        with open('agent_info.json', 'w') as f:
            json.dump({
                'assistant_id': assistant.id,
                'name': assistant.name,
                'model': assistant.model,
                'created_at': str(assistant.created_at)
            }, f, indent=2)
        
        print(f"✅ Yeni agent oluşturuldu: {assistant.id}")
        return assistant
    
    def search_knowledge_base(self, query: str, top_k: int = 3):
        """RAG: Bilgi tabanından ilgili dökümanları bul"""
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        context = []
        for i in range(len(results['documents'][0])):
            context.append({
                'content': results['documents'][0][i],
                'source': results['metadatas'][0][i]['source'],
                'category': results['metadatas'][0][i]['category']
            })
        
        return context
    
    def chat(self, user_message: str):
        """Agent ile sohbet et (RAG destekli)"""
        
        print(f"\n👤 Siz: {user_message}")
        print("🔍 İlgili dökümanlar aranıyor...")
        
        # RAG: İlgili dökümanları bul
        relevant_docs = self.search_knowledge_base(user_message, top_k=3)
        
        # Context oluştur
        context = "\n\n---KAYNAK DÖKÜMANLAR---\n\n"
        for idx, doc in enumerate(relevant_docs, 1):
            context += f"[Döküman {idx}: {doc['source']}]\n{doc['content']}\n\n"
        
        print(f"✓ {len(relevant_docs)} kaynak bulundu")
        
        # Thread oluştur
        thread = self.client.beta.threads.create()
        
        # Mesajı gönder (context ile birlikte)
        full_message = f"{context}\n---KULLANICI SORUSU---\n{user_message}\n\nLütfen yukarıdaki döküman kaynaklarına dayanarak cevap ver."
        
        self.client.beta.threads.messages.create(
            thread_id=thread.id,
            role="user",
            content=full_message
        )
        
        # Agent'ı çalıştır
        print("🤖 Agent düşünüyor...")
        run = self.client.beta.threads.runs.create(
            thread_id=thread.id,
            assistant_id=self.assistant.id
        )
        
        # Cevabı bekle
        import time
        while run.status in ['queued', 'in_progress']:
            time.sleep(1)
            run = self.client.beta.threads.runs.retrieve(
                thread_id=thread.id,
                run_id=run.id
            )
        
        if run.status == 'completed':
            # Token kullanımını al
            if hasattr(run, 'usage') and run.usage:
                input_tokens = run.usage.prompt_tokens
                output_tokens = run.usage.completion_tokens
                
                # Maliyeti hesapla
                model_key = 'gpt-4-turbo-preview'  # Agent modeliyle eşleşmeli
                cost = self._calculate_cost(input_tokens, output_tokens, model_key)
                
                # Toplam istatistikleri güncelle
                self.total_input_tokens += input_tokens
                self.total_output_tokens += output_tokens
                self.total_cost += cost
                self.query_count += 1
            else:
                input_tokens = output_tokens = 0
                cost = 0.0
            
            # Mesajları al
            messages = self.client.beta.threads.messages.list(thread_id=thread.id)
            
            # En son assistant mesajını bul
            for msg in messages.data:
                if msg.role == "assistant":
                    response = msg.content[0].text.value
                    
                    print(f"\n🤖 Libero Expert: {response}")
                    print(f"\n📚 Kaynaklar: {', '.join([d['source'] for d in relevant_docs])}")
                    
                    # Maliyet bilgisi
                    if input_tokens > 0:
                        print(f"\n💰 Token Kullanımı: {input_tokens} input + {output_tokens} output = {input_tokens + output_tokens} total")
                        print(f"💵 Bu Sorgu Maliyeti: ${cost:.6f} USD")
                    
                    return {
                        'response': response,
                        'sources': [d['source'] for d in relevant_docs],
                        'thread_id': thread.id,
                        'tokens': {'input': input_tokens, 'output': output_tokens},
                        'cost': cost
                    }
        else:
            print(f"\n❌ Hata: {run.status}")
            if run.last_error:
                print(f"Detay: {run.last_error.message}")
            return None
    
    def interactive_chat(self, auto_save: bool = True, log_file: str = "egitim_notlari.md"):
        """İnteraktif chat modu"""
        print("\n" + "="*70)
        print("🤖 LIBERO FPGA EXPERT AGENT - CHAT MODU")
        print("="*70)
        print(f"Agent: {self.assistant.name}")
        print(f"Model: {self.assistant.model}")
        print(f"Bilgi Tabanı: {self.collection.count()} chunk")
        if auto_save:
            print(f"💾 Otomatik Kayıt: AÇIK → {log_file}")
        print("\nKomutlar: 'exit'=çıkış | 'stats'=istatistik | 'export'=tutorial oluştur")
        print("-"*70 + "\n")
        
        conversation_threads = []
        
        while True:
            try:
                user_input = input("👤 Siz: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'çıkış', 'q']:
                    self.show_usage_stats()
                    print("\n👋 Agent kapatılıyor. Görüşürüz!")
                    break
                
                if user_input.lower() in ['stats', 'istatistik', 'maliyet']:
                    self.show_usage_stats()
                    print("\n" + "-"*70 + "\n")
                    continue
                
                if user_input.lower() in ['export', 'tutorial', 'dökuman']:
                    tutorial_file = self.export_conversation_as_tutorial(log_file)
                    if tutorial_file:
                        print(f"📄 Tutorial dosyası: {tutorial_file}")
                    print("\n" + "-"*70 + "\n")
                    continue
                
                if not user_input:
                    continue
                
                # Soruyu sor
                result = self.chat(user_input)
                
                if result:
                    conversation_threads.append(result['thread_id'])
                    
                    # Otomatik kaydet
                    if auto_save:
                        saved_file = self.save_conversation_to_file(
                            question=user_input,
                            answer=result['response'],
                            sources=result['sources'],
                            tokens=result['tokens'],
                            cost=result['cost'],
                            filename=log_file
                        )
                        print(f"💾 Kaydedildi: {saved_file}")
                
                print("\n" + "-"*70 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Agent kapatılıyor. Görüşürüz!")
                break
            except Exception as e:
                print(f"\n❌ Hata: {e}")
                print("Lütfen tekrar deneyin.\n")
    
    def _calculate_cost(self, input_tokens: int, output_tokens: int, model: str) -> float:
        """Token kullanımından maliyet hesapla"""
        if model not in self.PRICING:
            model = 'gpt-4-turbo-preview'  # Default
        
        input_cost = (input_tokens / 1000) * self.PRICING[model]['input']
        output_cost = (output_tokens / 1000) * self.PRICING[model]['output']
        
        return input_cost + output_cost
    
    def save_conversation_to_file(self, question: str, answer: str, sources: list, tokens: dict, cost: float, filename: str = "conversation_log.md"):
        """Sohbet geçmişini markdown dosyasına kaydet"""
        import datetime
        
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Dosya yoksa başlık ekle
        if not os.path.exists(filename):
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("# Libero FPGA Expert - Sohbet Geçmişi\n\n")
                f.write("Bu dosya otomatik olarak oluşturulmuştur.\n\n")
                f.write("---\n\n")
        
        # Q&A ekle
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(f"## Soru ({timestamp})\n\n")
            f.write(f"**👤 Kullanıcı:**\n{question}\n\n")
            f.write(f"**🤖 Agent Cevabı:**\n{answer}\n\n")
            
            if sources:
                f.write(f"**📚 Kaynaklar:**\n")
                for src in sources:
                    f.write(f"- {src}\n")
                f.write("\n")
            
            if tokens:
                f.write(f"**💰 Token Kullanımı:** {tokens['input']} input + {tokens['output']} output = {tokens['input'] + tokens['output']} total\n")
                f.write(f"**💵 Maliyet:** ${cost:.6f} USD\n\n")
            
            f.write("---\n\n")
        
        return filename
    
    def export_conversation_as_tutorial(self, input_file: str = "conversation_log.md", output_file: str = None):
        """Sohbet geçmişini eğitim dokümanı formatına çevir"""
        if not os.path.exists(input_file):
            print(f"❌ {input_file} bulunamadı!")
            return None
        
        if not output_file:
            output_file = input_file.replace("_log.md", "_tutorial.md")
        
        # Basit formatlama - zaman damgalarını kaldır, daha temiz görünüm
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Tutorial başlığı
        tutorial = "# Libero FPGA - AXI & GT Eğitim Dokümanı\n\n"
        tutorial += "Bu döküman otomatik olarak Agent sohbet geçmişinden oluşturulmuştur.\n\n"
        tutorial += "---\n\n"
        tutorial += content.replace("# Libero FPGA Expert - Sohbet Geçmişi\n\nBu dosya otomatik olarak oluşturulmuştur.\n\n---\n\n", "")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(tutorial)
        
        print(f"✅ Eğitim dokümanı oluşturuldu: {output_file}")
        return output_file
    
    def show_usage_stats(self):
        """Toplam kullanım istatistiklerini göster"""
        print("\n" + "="*70)
        print("📊 KULLANIM İSTATİSTİKLERİ")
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
    
    def delete_assistant(self):
        """Agent'ı sil (temizlik için)"""
        confirm = input(f"\n⚠️  '{self.assistant.name}' agent'ını silmek istediğinizden emin misiniz? (e/h): ")
        if confirm.lower() == 'e':
            self.client.beta.assistants.delete(self.assistant.id)
            print(f"✅ Agent silindi: {self.assistant.id}")
            if os.path.exists('agent_info.json'):
                os.remove('agent_info.json')
        else:
            print("❌ İptal edildi")


def main():
    """Ana program"""
    print("\n🚀 LIBERO FPGA EXPERT AGENT\n")
    
    # Vector DB kontrolü
    if not Path('./libero_vectordb').exists():
        print("❌ Vector database bulunamadı!")
        print("Önce 'setup_libero_ai.py' ile dökümanları indexleyin.")
        return
    
    try:
        # Agent'ı başlat
        agent = LiberoExpertAgent()
        
        # Menü
        while True:
            print("\n" + "="*70)
            print("LIBERO EXPERT AGENT - ANA MENÜ")
            print("="*70)
            print("1. Chat modunu başlat (Otomatik kayıt AÇIK)")
            print("2. Chat modunu başlat (Otomatik kayıt KAPALI)")
            print("3. Tek soru sor")
            print("4. Agent bilgilerini göster")
            print("5. Kullanım istatistikleri (Token/Maliyet)")
            print("6. Sohbet geçmişini tutorial'a çevir")
            print("7. Agent'ı sil (temizlik)")
            print("8. Çıkış")
            print("="*70)
            
            choice = input("\nSeçim (1-8): ").strip()
            
            if choice == '1':
                agent.interactive_chat(auto_save=True, log_file="egitim_notlari.md")
            
            elif choice == '2':
                agent.interactive_chat(auto_save=False)
            
            elif choice == '3':
                question = input("\nSorunuz: ").strip()
                if question:
                    result = agent.chat(question)
                    if result:
                        save = input("\n💾 Cevabı dosyaya kaydetmek ister misiniz? (e/h): ").strip().lower()
                        if save == 'e':
                            filename = input("Dosya adı (varsayılan: egitim_notlari.md): ").strip()
                            if not filename:
                                filename = "egitim_notlari.md"
                            agent.save_conversation_to_file(question, result['response'], result['sources'], result['tokens'], result['cost'], filename)
                            print(f"✅ Kaydedildi: {filename}")
            
            elif choice == '4':
                print(f"\n📊 AGENT BİLGİLERİ:")
                print(f"   ID: {agent.assistant.id}")
                print(f"   İsim: {agent.assistant.name}")
                print(f"   Model: {agent.assistant.model}")
                print(f"   Bilgi Tabanı: {agent.collection.count()} chunk")
                
                if os.path.exists('agent_info.json'):
                    with open('agent_info.json') as f:
                        info = json.load(f)
                        print(f"   Oluşturulma: {info['created_at']}")
            
            elif choice == '5':
                agent.show_usage_stats()
            
            elif choice == '6':
                log_file = input("\nLog dosyası (varsayılan: egitim_notlari.md): ").strip()
                if not log_file:
                    log_file = "egitim_notlari.md"
                agent.export_conversation_as_tutorial(log_file)
            
            elif choice == '7':
                agent.delete_assistant()
            
            elif choice == '8':
                print("\n👋 Görüşürüz!")
                break
            
            else:
                print("❌ Geçersiz seçim!")
    
    except Exception as e:
        print(f"\n❌ Hata: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
