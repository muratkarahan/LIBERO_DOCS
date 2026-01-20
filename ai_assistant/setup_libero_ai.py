"""
Libero SoC FPGA AI Asistan
OpenAI GPT-4 + RAG (Retrieval Augmented Generation) ile döküman bazlı soru-cevap
"""

import os
import sys
from pathlib import Path
import json
from typing import List, Dict

# Gerekli kütüphaneler - önce bunları yüklemelisiniz:
# pip install openai PyPDF2 chromadb tiktoken python-dotenv

try:
    from openai import OpenAI
    import PyPDF2
    import chromadb
    import tiktoken
    from dotenv import load_dotenv
except ImportError as e:
    print(f"❌ Eksik kütüphane: {e}")
    print("\nŞu komutu çalıştırın:")
    print("pip install openai PyPDF2 chromadb tiktoken python-dotenv")
    sys.exit(1)


class LiberoAIAssistant:
    """Libero FPGA dökümanları üzerinde AI asistan"""
    
    def __init__(self, docs_path: str, api_key: str = None):
        """
        Args:
            docs_path: Libero dökümanlarının bulunduğu dizin
            api_key: OpenAI API key (None ise .env dosyasından okunur)
        """
        # API key'i environment variable'dan oku (GÜVENLİ)
        load_dotenv()
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        
        if not self.api_key:
            raise ValueError(
                "❌ OpenAI API key bulunamadı!\n"
                "1. .env dosyası oluşturun\n"
                "2. İçine şunu yazın: OPENAI_API_KEY=your-key-here\n"
                "3. .env dosyasını .gitignore'a ekleyin!"
            )
        
        self.client = OpenAI(api_key=self.api_key)
        self.docs_path = Path(docs_path)
        
        # ChromaDB - vector database (local)
        self.chroma_client = chromadb.PersistentClient(path="./libero_vectordb")
        self.collection = self.chroma_client.get_or_create_collection(
            name="libero_docs",
            metadata={"description": "Libero SoC FPGA documentation"}
        )
        
        # Tokenizer
        self.encoding = tiktoken.encoding_for_model("gpt-4")
        
        print("✅ Libero AI Asistan hazır!")
    
    def extract_text_from_pdf(self, pdf_path: Path) -> str:
        """PDF'den text çıkart"""
        try:
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                return text
        except Exception as e:
            print(f"⚠️  PDF okuma hatası {pdf_path.name}: {e}")
            return ""
    
    def chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """Metni parçalara böl (chunking)"""
        tokens = self.encoding.encode(text)
        chunks = []
        
        for i in range(0, len(tokens), chunk_size - overlap):
            chunk_tokens = tokens[i:i + chunk_size]
            chunk_text = self.encoding.decode(chunk_tokens)
            chunks.append(chunk_text)
        
        return chunks
    
    def index_documents(self, file_pattern: str = "**/*.pdf"):
        """Tüm dökümanları indexle"""
        print(f"\n📚 Dökümanlar indexleniyor...")
        
        pdf_files = list(self.docs_path.glob(file_pattern))
        print(f"Bulunan PDF sayısı: {len(pdf_files)}")
        
        total_chunks = 0
        
        for idx, pdf_file in enumerate(pdf_files):
            print(f"\n[{idx+1}/{len(pdf_files)}] İşleniyor: {pdf_file.name}")
            
            # PDF'den text çıkart
            text = self.extract_text_from_pdf(pdf_file)
            if not text:
                continue
            
            # Text'i parçala
            chunks = self.chunk_text(text)
            print(f"  └─ {len(chunks)} parça oluşturuldu")
            
            # Her chunk için embedding oluştur ve kaydet
            for chunk_idx, chunk in enumerate(chunks):
                # Metadata
                metadata = {
                    "source": pdf_file.name,
                    "category": pdf_file.parent.name,
                    "chunk_index": chunk_idx,
                    "total_chunks": len(chunks)
                }
                
                # ChromaDB'ye ekle (otomatik embedding)
                self.collection.add(
                    documents=[chunk],
                    metadatas=[metadata],
                    ids=[f"{pdf_file.stem}_chunk_{chunk_idx}"]
                )
                
                total_chunks += 1
            
            if (idx + 1) % 10 == 0:
                print(f"\n✅ İlerleme: {idx+1}/{len(pdf_files)} PDF işlendi, {total_chunks} chunk")
        
        print(f"\n🎉 Indexleme tamamlandı!")
        print(f"   Toplam PDF: {len(pdf_files)}")
        print(f"   Toplam chunk: {total_chunks}")
        print(f"   Vector DB: ./libero_vectordb/")
    
    def search_docs(self, query: str, top_k: int = 5) -> List[Dict]:
        """Dökümanlar içinde ara"""
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        context_chunks = []
        for i in range(len(results['documents'][0])):
            context_chunks.append({
                'text': results['documents'][0][i],
                'source': results['metadatas'][0][i]['source'],
                'category': results['metadatas'][0][i]['category'],
                'distance': results['distances'][0][i] if 'distances' in results else None
            })
        
        return context_chunks
    
    def ask(self, question: str, conversation_history: List[Dict] = None) -> Dict:
        """Soru sor, AI'dan cevap al"""
        print(f"\n🤔 Soru: {question}")
        
        # İlgili dökümanları bul
        print("📖 İlgili dökümanlar aranıyor...")
        relevant_docs = self.search_docs(question, top_k=3)
        
        # Context oluştur
        context = "\n\n---\n\n".join([
            f"[{doc['source']} - {doc['category']}]\n{doc['text']}"
            for doc in relevant_docs
        ])
        
        print(f"✓ {len(relevant_docs)} ilgili döküman bulundu")
        
        # System prompt
        system_prompt = """Sen Libero SoC FPGA tasarımı konusunda uzman bir asistansın.
Microchip PolarFire, SmartFusion2, IGLOO2 FPGA'ları hakkında bilgilisin.
Verilog, VHDL, TCL scripting, IP core konfigürasyonu konularında yardımcı olabilirsin.

Verilen dökümanlar temelinde DOĞRU ve TEKNİK cevaplar ver.
Eğer bir şeyi bilmiyorsan, "Bu bilgi dökümanlanda yok" de.
Kod örnekleri verirken syntax'a dikkat et.
Türkçe cevap ver ama teknik terimleri İngilizce kullan."""
        
        # Messages
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"""
İlgili döküman içeriği:
{context}

---

Soru: {question}

Lütfen yukarıdaki döküman içeriğine dayanarak cevap ver.
"""}
        ]
        
        # Conversation history varsa ekle
        if conversation_history:
            messages = [messages[0]] + conversation_history + [messages[1]]
        
        # OpenAI API çağrısı
        print("🤖 AI cevap oluşturuyor...")
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",  # veya "gpt-3.5-turbo" (daha ucuz)
                messages=messages,
                temperature=0.3,  # Daha deterministik cevaplar
                max_tokens=1500
            )
            
            answer = response.choices[0].message.content
            
            return {
                'answer': answer,
                'sources': [doc['source'] for doc in relevant_docs],
                'context_used': len(context),
                'tokens_used': response.usage.total_tokens,
                'cost_estimate': response.usage.total_tokens * 0.00001  # ~$0.01/1K tokens
            }
            
        except Exception as e:
            return {
                'answer': f"❌ Hata: {str(e)}",
                'sources': [],
                'error': True
            }
    
    def chat_loop(self):
        """Interaktif chat modu"""
        print("\n" + "="*60)
        print("🤖 Libero FPGA AI Asistan - Chat Modu")
        print("="*60)
        print("Sorularınızı yazın (çıkmak için 'exit' yazın)")
        print("Örnek sorular:")
        print("  - MIV_RV32 nasıl kullanılır?")
        print("  - AXI4 ve AHB farkı nedir?")
        print("  - HDMI TX IP nasıl konfigüre edilir?")
        print("-"*60 + "\n")
        
        conversation = []
        
        while True:
            try:
                question = input("👤 Siz: ").strip()
                
                if question.lower() in ['exit', 'quit', 'çıkış']:
                    print("\n👋 Görüşürüz!")
                    break
                
                if not question:
                    continue
                
                # Cevap al
                result = self.ask(question, conversation)
                
                print(f"\n🤖 AI: {result['answer']}")
                
                if not result.get('error'):
                    print(f"\n📚 Kaynaklar: {', '.join(result['sources'][:3])}")
                    print(f"💰 Maliyet: ~${result['cost_estimate']:.4f}")
                    
                    # Conversation history'ye ekle
                    conversation.append({"role": "user", "content": question})
                    conversation.append({"role": "assistant", "content": result['answer']})
                
                print("\n" + "-"*60 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Görüşürüz!")
                break
            except Exception as e:
                print(f"\n❌ Hata: {e}\n")


def main():
    """Ana program"""
    print("🚀 Libero AI Asistan Kurulum\n")
    
    # Döküman dizini
    docs_path = Path(__file__).parent.parent / "official_docs"
    
    if not docs_path.exists():
        print(f"❌ Döküman dizini bulunamadı: {docs_path}")
        return
    
    # .env dosyası kontrolü
    env_file = Path(__file__).parent / ".env"
    if not env_file.exists():
        print("⚠️  .env dosyası bulunamadı!")
        print("\n1. Şu dosyayı oluşturun: ai_assistant/.env")
        print("2. İçine şunu yazın: OPENAI_API_KEY=sk-...")
        print("3. API key'inizi https://platform.openai.com/api-keys adresinden alın\n")
        
        create_env = input("Şimdi .env dosyası oluşturmak ister misiniz? (e/h): ")
        if create_env.lower() == 'e':
            api_key = input("OpenAI API key girin: ").strip()
            with open(env_file, 'w') as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("✅ .env dosyası oluşturuldu!")
            
            # .gitignore'a ekle
            gitignore = Path(__file__).parent.parent / ".gitignore"
            with open(gitignore, 'a') as f:
                f.write("\n# AI Assistant\nai_assistant/.env\nai_assistant/libero_vectordb/\n")
            print("✅ .gitignore güncellendi!")
        else:
            return
    
    # Asistanı başlat
    try:
        assistant = LiberoAIAssistant(docs_path)
    except Exception as e:
        print(f"❌ Başlatma hatası: {e}")
        return
    
    # Menü
    while True:
        print("\n" + "="*60)
        print("Libero AI Asistan - Ana Menü")
        print("="*60)
        print("1. Dökümanları indexle (ilk kurulum)")
        print("2. Chat modunu başlat")
        print("3. Tek soru sor")
        print("4. İstatistikleri göster")
        print("5. Çıkış")
        print("="*60)
        
        choice = input("\nSeçim (1-5): ").strip()
        
        if choice == '1':
            print("\n⚠️  Bu işlem uzun sürebilir (15-30 dakika)")
            confirm = input("Devam etmek istiyor musunuz? (e/h): ")
            if confirm.lower() == 'e':
                assistant.index_documents()
        
        elif choice == '2':
            assistant.chat_loop()
        
        elif choice == '3':
            question = input("\nSorunuz: ").strip()
            if question:
                result = assistant.ask(question)
                print(f"\n🤖 Cevap:\n{result['answer']}")
                if not result.get('error'):
                    print(f"\n📚 Kaynaklar: {', '.join(result['sources'])}")
        
        elif choice == '4':
            count = assistant.collection.count()
            print(f"\n📊 İstatistikler:")
            print(f"   Indexlenmiş chunk: {count}")
            print(f"   Vector DB boyutu: {Path('./libero_vectordb').stat().st_size / 1024:.1f} KB")
        
        elif choice == '5':
            print("\n👋 Görüşürüz!")
            break


if __name__ == "__main__":
    main()
