"""
Libero FPGA Expert - Demo Script
MCP Server ve Extension'ın nasıl çalıştığını gösterir
"""

import asyncio
import json
import sys
from pathlib import Path

# MCP Server'ı import et
sys.path.insert(0, str(Path(__file__).parent))
from libero_mcp_server import LiberoRAGSystem

async def demo():
    """Interactive demo"""
    
    print("=" * 70)
    print("🎬 LIBERO FPGA EXPERT - INTERAKTIF DEMO")
    print("=" * 70)
    print("\nBu demo, VS Code Chat Participant extension'ının")
    print("nasıl çalıştığını terminal üzerinden gösterir.\n")
    
    # RAG sistemini başlat
    print("📦 RAG Sistemi başlatılıyor...")
    try:
        rag = LiberoRAGSystem()
        print(f"✅ RAG hazır: {rag.collection.count()} chunks indexed\n")
    except Exception as e:
        print(f"❌ Hata: {e}")
        return
    
    # Demo senaryoları
    demos = [
        {
            "title": "DEMO 1: Basit Soru-Cevap",
            "type": "ask",
            "input": "AXI4-Lite nedir ve ne zaman kullanılır?",
            "description": "Kullanıcı @libero ile genel bir soru soruyor"
        },
        {
            "title": "DEMO 2: Döküman Arama",
            "type": "search",
            "input": "CoreGPIO IP configuration",
            "description": "Kullanıcı @libero /search komutu ile döküman arıyor"
        },
        {
            "title": "DEMO 3: Kod Örneği İsteme",
            "type": "code",
            "input": "AXI4-Lite slave interface",
            "language": "verilog",
            "description": "Kullanıcı @libero /code ile Verilog örneği istiyor"
        }
    ]
    
    for idx, demo in enumerate(demos, 1):
        print("\n" + "=" * 70)
        print(f"📋 {demo['title']}")
        print("=" * 70)
        print(f"Açıklama: {demo['description']}")
        print(f"\n👤 Kullanıcı: {demo['input']}")
        
        input(f"\n▶️  ENTER tuşuna basarak Demo {idx}'i başlatın...")
        
        try:
            if demo['type'] == 'search':
                # Döküman arama
                print("\n🔍 Dökümanlar aranıyor...\n")
                docs = rag.search_docs(demo['input'], top_k=3)
                
                print(f"**📚 {len(docs)} döküman bulundu:**\n")
                for i, doc in enumerate(docs, 1):
                    print(f"**{i}. {doc['source']}** (Kategori: {doc['category']})")
                    print(f"{doc['content'][:200]}...")
                    print()
                
            elif demo['type'] == 'code':
                # Kod örneği
                print("\n💻 Kod örneği oluşturuluyor...\n")
                query = f"{demo['input']} {demo['language']} kod örneği"
                result = rag.ask(query)
                
                print(f"**🤖 Libero Expert:**\n")
                print(result['answer'])
                print(f"\n**📚 Kaynaklar:** {', '.join(result['sources'])}")
                print(f"**💰 Token:** {result['tokens']}")
                
            else:  # ask
                # Genel soru-cevap
                print("\n🤖 Agent düşünüyor...\n")
                result = rag.ask(demo['input'])
                
                print(f"**🤖 Libero Expert:**\n")
                print(result['answer'])
                print(f"\n**📚 Kaynaklar:** {', '.join(result['sources'])}")
                print(f"**💰 Token:** {result['tokens']}")
        
        except Exception as e:
            print(f"\n❌ Hata: {e}")
        
        print("\n" + "-" * 70)
    
    # İstatistikler
    print("\n" + "=" * 70)
    print("📊 DEMO İSTATİSTİKLERİ")
    print("=" * 70)
    print(f"Toplam Sorgu: {rag.query_count}")
    print(f"Toplam Token: {rag.total_tokens:,}")
    print(f"Döküman Koleksiyonu: {rag.collection.count()} chunks")
    print("=" * 70)
    
    # Serbest test
    print("\n🎮 SERBEST TEST MODU")
    print("Şimdi kendi sorularınızı sorabilirsiniz!")
    print("Çıkmak için: 'exit', 'quit' veya Ctrl+C\n")
    
    while True:
        try:
            question = input("👤 Siz: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q', 'çıkış']:
                print("\n👋 Demo sonlandı. Teşekkürler!")
                break
            
            if not question:
                continue
            
            print("\n🤖 Agent düşünüyor...\n")
            result = rag.ask(question)
            
            print(f"**🤖 Libero Expert:**\n")
            print(result['answer'])
            print(f"\n**📚 Kaynaklar:** {', '.join(result['sources'])}")
            print(f"**💰 Token:** {result['tokens']}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Demo sonlandı. Teşekkürler!")
            break
        except Exception as e:
            print(f"\n❌ Hata: {e}\n")

if __name__ == "__main__":
    asyncio.run(demo())
