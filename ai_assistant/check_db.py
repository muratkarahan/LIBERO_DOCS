import chromadb

client = chromadb.PersistentClient(path='./libero_vectordb')

try:
    collection = client.get_collection(name='libero_docs')
    print(f'✅ Collection bulundu')
    print(f'📊 Toplam chunk sayısı: {collection.count()}')
    
    # Test query
    results = collection.query(
        query_texts=["AXI4-Lite interface"],
        n_results=2
    )
    
    print(f'\n🔍 Test Arama: "AXI4-Lite interface"')
    for i, doc in enumerate(results['documents'][0]):
        metadata = results['metadatas'][0][i]
        print(f'\n{i+1}. {metadata["source"]} - Sayfa {metadata.get("page", "?")}')
        print(f'   {doc[:150]}...')
    
except Exception as e:
    print(f'⚠️ Hata: {e}')
    print('Collection henüz oluşturulmamış - önce indexleme yapın')
