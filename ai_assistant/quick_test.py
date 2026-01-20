"""
LIBERO RAG Sistemi - Hızlı Test Script
"""
import os
from dotenv import load_dotenv

# API key kontrolü
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

if not api_key:
    print("❌ OPENAI_API_KEY bulunamadı!")
    print("\nAşağıdaki yöntemlerden biriyle ayarlayın:")
    print("\n1. PowerShell ortam değişkeni:")
    print('   $env:OPENAI_API_KEY = "sk-proj-..."')
    print("\n2. .env dosyası oluştur:")
    print('   echo OPENAI_API_KEY=sk-proj-... > .env')
    exit(1)

print("✅ OpenAI API Key bulundu")
print(f"   Key: {api_key[:10]}...{api_key[-4:]}")

# ChromaDB kontrolü
try:
    import chromadb
    client = chromadb.PersistentClient(path='./libero_vectordb')
    collection = client.get_collection(name='libero_docs')
    print(f"✅ ChromaDB hazır ({collection.count()} chunk)")
except Exception as e:
    print(f"❌ ChromaDB hatası: {e}")
    exit(1)

# Agent'ı import et
try:
    from libero_agent import LiberoExpertAgent
    print("✅ Agent modülü yüklendi")
except Exception as e:
    print(f"❌ Agent import hatası: {e}")
    exit(1)

# Agent başlat
print("\n" + "="*80)
print("🚀 LIBERO RAG AGENT BAŞLATILIYOR")
print("="*80)

try:
    agent = LiberoExpertAgent()
    print("\n✅ Agent başarıyla oluşturuldu!")
    print("\nŞimdi test sorusu soralım...\n")
    
    # Test sorusu
    test_question = "AXI4-Lite slave interface Verilog kodu yaz"
    print(f"📝 Test Sorusu: {test_question}\n")
    
    response = agent.chat(test_question)
    
    print("\n" + "="*80)
    print("✅ RAG SİSTEMİ ÇALIŞIYOR!")
    print("="*80)
    print("\nInteraktif modu başlatmak için:")
    print("  python libero_agent.py")
    print("\nveya VS Code Extension'dan @libero kullanın")
    
except Exception as e:
    print(f"\n❌ Agent hatası: {e}")
    import traceback
    traceback.print_exc()
