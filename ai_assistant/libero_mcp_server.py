#!/usr/bin/env python3
"""
Libero FPGA Expert - MCP Server
VS Code ve Claude Desktop için Model Context Protocol server
"""

import asyncio
import os
import sys
from pathlib import Path
from typing import Any

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    LoggingLevel
)

from openai import OpenAI
from dotenv import load_dotenv
import chromadb

# RAG System
class LiberoRAGSystem:
    """ChromaDB + OpenAI RAG sistemi"""
    
    def __init__(self):
        load_dotenv()
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        # ChromaDB
        db_path = Path(__file__).parent / "libero_vectordb"
        self.chroma_client = chromadb.PersistentClient(path=str(db_path))
        
        try:
            self.collection = self.chroma_client.get_collection(name="libero_docs")
        except Exception as e:
            raise RuntimeError(f"ChromaDB collection bulunamadı: {e}")
        
        # İstatistikler
        self.query_count = 0
        self.total_tokens = 0
    
    def search_docs(self, query: str, top_k: int = 3) -> list:
        """Dökümanlardan ara"""
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        docs = []
        for i in range(len(results['documents'][0])):
            docs.append({
                'content': results['documents'][0][i],
                'source': results['metadatas'][0][i]['source'],
                'category': results['metadatas'][0][i]['category']
            })
        
        return docs
    
    def ask(self, question: str, context_docs: list = None) -> dict:
        """RAG ile soru sor"""
        if context_docs is None:
            context_docs = self.search_docs(question, top_k=3)
        
        # Context oluştur
        context = "\n\n".join([
            f"[Kaynak: {doc['source']}]\n{doc['content']}" 
            for doc in context_docs
        ])
        
        # GPT-4'e gönder
        messages = [
            {
                "role": "system",
                "content": """Sen Microchip Libero SoC FPGA tasarımı konusunda UZMAN bir asistansın.

Uzmanlık alanların: PolarFire, SmartFusion2, IGLOO2, RTG4, Mi-V RISC-V, AXI/AHB/APB, DirectCore IP'ler, Video/Motor IP'leri, TCL scripting, SmartDesign, SDC/PDC constraints.

Verilen döküman kaynaklarına dayanarak Türkçe cevap ver ama teknik terimleri İngilizce kullan. Kod örnekleri ver, adım adım açıkla."""
            },
            {
                "role": "user",
                "content": f"**KAYNAK DÖKÜMANLAR:**\n\n{context}\n\n**SORU:**\n{question}"
            }
        ]
        
        response = self.client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=messages,
            temperature=0.7,
            max_tokens=2000
        )
        
        answer = response.choices[0].message.content
        
        # İstatistikler
        self.query_count += 1
        self.total_tokens += response.usage.total_tokens
        
        return {
            'answer': answer,
            'sources': [doc['source'] for doc in context_docs],
            'tokens': response.usage.total_tokens
        }


# MCP Server
server = Server("libero-fpga-expert")
rag_system = None


@server.list_resources()
async def handle_list_resources() -> list[Resource]:
    """Mevcut kaynakları listele"""
    return [
        Resource(
            uri="libero://docs/stats",
            name="RAG System Statistics",
            description="ChromaDB ve OpenAI kullanım istatistikleri",
            mimeType="text/plain"
        ),
        Resource(
            uri="libero://docs/collection",
            name="Document Collection Info",
            description="Indexed PDF döküman bilgileri",
            mimeType="text/plain"
        )
    ]


@server.read_resource()
async def handle_read_resource(uri: str) -> str:
    """Kaynak içeriğini oku"""
    if uri == "libero://docs/stats":
        return f"""Libero FPGA Expert - RAG İstatistikleri
        
Toplam Sorgu: {rag_system.query_count}
Toplam Token: {rag_system.total_tokens:,}
Döküman Sayısı: {rag_system.collection.count()} chunks
"""
    elif uri == "libero://docs/collection":
        count = rag_system.collection.count()
        return f"""Libero FPGA Döküman Koleksiyonu

Toplam Chunk: {count}
Kategoriler: RISC-V, IP Cores, Video IP, Motor Control, FPGA Datasheets, Design Tools, Firmware
"""
    else:
        raise ValueError(f"Bilinmeyen kaynak: {uri}")


@server.list_tools()
async def handle_list_tools() -> list[Tool]:
    """Kullanılabilir araçları listele"""
    return [
        Tool(
            name="search_libero_docs",
            description="Libero FPGA dökümanlarında semantik arama yap. AXI, GT, Mi-V, IP cores, constraints vb. konularda bilgi bul.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Arama sorgusu (örn: 'AXI4-Lite slave nasıl yazılır?')"
                    },
                    "top_k": {
                        "type": "number",
                        "description": "Kaç döküman döndürülsün (varsayılan: 3)",
                        "default": 3
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="ask_libero_expert",
            description="Libero FPGA Expert'a soru sor. RAG sistemi ile dökümanlardan bilgi çekerek detaylı cevap verir. Kod örnekleri, best practices, TCL scriptleri vb.",
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "Libero FPGA ile ilgili soru"
                    }
                },
                "required": ["question"]
            }
        ),
        Tool(
            name="get_code_example",
            description="Belirli bir Libero FPGA konusu için kod örneği al (Verilog, VHDL, TCL, C firmware)",
            inputSchema={
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": "Konu (örn: 'AXI4-Lite slave', 'Mi-V GPIO driver', 'TCL build script')"
                    },
                    "language": {
                        "type": "string",
                        "description": "Dil: verilog, vhdl, tcl, c",
                        "enum": ["verilog", "vhdl", "tcl", "c"]
                    }
                },
                "required": ["topic", "language"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: dict | None) -> list[TextContent]:
    """Araç çağrılarını işle"""
    
    if name == "search_libero_docs":
        query = arguments.get("query", "")
        top_k = arguments.get("top_k", 3)
        
        docs = rag_system.search_docs(query, top_k=top_k)
        
        result = f"**{len(docs)} döküman bulundu:**\n\n"
        for idx, doc in enumerate(docs, 1):
            result += f"**{idx}. {doc['source']}** (Kategori: {doc['category']})\n"
            result += f"{doc['content'][:300]}...\n\n"
        
        return [TextContent(type="text", text=result)]
    
    elif name == "ask_libero_expert":
        question = arguments.get("question", "")
        
        response = rag_system.ask(question)
        
        result = f"**🤖 Libero FPGA Expert:**\n\n{response['answer']}\n\n"
        result += f"**📚 Kaynaklar:** {', '.join(response['sources'])}\n"
        result += f"**💰 Token:** {response['tokens']}"
        
        return [TextContent(type="text", text=result)]
    
    elif name == "get_code_example":
        topic = arguments.get("topic", "")
        language = arguments.get("language", "verilog")
        
        # Kod örneği için özel sorgu
        query = f"{topic} kod örneği {language}"
        response = rag_system.ask(query)
        
        result = f"**📝 {topic} - {language.upper()} Kod Örneği:**\n\n"
        result += response['answer']
        
        return [TextContent(type="text", text=result)]
    
    else:
        raise ValueError(f"Bilinmeyen araç: {name}")


async def main():
    """MCP server başlat"""
    global rag_system
    
    # RAG sistemini başlat
    print("🚀 Libero FPGA Expert MCP Server başlatılıyor...", file=sys.stderr)
    
    try:
        rag_system = LiberoRAGSystem()
        print(f"✅ RAG sistemi hazır: {rag_system.collection.count()} chunks", file=sys.stderr)
    except Exception as e:
        print(f"❌ RAG sistemi başlatılamadı: {e}", file=sys.stderr)
        sys.exit(1)
    
    # MCP server'ı stdio üzerinden çalıştır
    async with stdio_server() as (read_stream, write_stream):
        print("✅ MCP Server hazır (stdio transport)", file=sys.stderr)
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="libero-fpga-expert",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={}
                )
            )
        )


if __name__ == "__main__":
    asyncio.run(main())
