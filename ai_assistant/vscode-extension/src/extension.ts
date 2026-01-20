import * as vscode from 'vscode';
import { spawn, ChildProcess } from 'child_process';
import * as path from 'path';

interface ChatResult {
    answer: string;
    sources: string[];
    tokens?: number;
}

export class LiberoRAGClient {
    private serverProcess: ChildProcess | null = null;
    private pendingRequests: Map<string, (response: any) => void> = new Map();
    private requestId = 0;

    constructor(private context: vscode.ExtensionContext) {}

    async start(): Promise<void> {
        const config = vscode.workspace.getConfiguration('liberoExpert');
        const pythonPath = config.get<string>('pythonPath', 'python');
        const scriptPath = this.resolveScriptPath(
            config.get<string>('ragScriptPath', 'ai_assistant/libero_mcp_server.py')
        );

        return new Promise((resolve, reject) => {
            this.serverProcess = spawn(pythonPath, [scriptPath], {
                stdio: ['pipe', 'pipe', 'pipe']
            });

            let stderr = '';

            this.serverProcess.stderr?.on('data', (data: Buffer) => {
                stderr += data.toString();
                console.log('[Libero RAG Server]', data.toString());
                
                if (stderr.includes('MCP Server hazır')) {
                    resolve();
                }
            });

            this.serverProcess.stdout?.on('data', (data: Buffer) => {
                this.handleServerResponse(data.toString());
            });

            this.serverProcess.on('error', (error) => {
                reject(error);
            });

            // Timeout
            setTimeout(() => {
                if (!stderr.includes('MCP Server hazır')) {
                    reject(new Error('RAG server başlatılamadı'));
                }
            }, 10000);
        });
    }

    private handleServerResponse(data: string): void {
        try {
            const lines = data.split('\n').filter(line => line.trim());
            for (const line of lines) {
                const response = JSON.parse(line);
                const callback = this.pendingRequests.get(response.id);
                if (callback) {
                    callback(response);
                    this.pendingRequests.delete(response.id);
                }
            }
        } catch (error) {
            console.error('Server response parse error:', error);
        }
    }

    async search(query: string, topK: number = 3): Promise<any[]> {
        return this.sendRequest('search_libero_docs', { query, top_k: topK });
    }

    async ask(question: string): Promise<ChatResult> {
        return this.sendRequest('ask_libero_expert', { question });
    }

    async getCodeExample(topic: string, language: string): Promise<string> {
        return this.sendRequest('get_code_example', { topic, language });
    }

    private async sendRequest(method: string, params: any): Promise<any> {
        if (!this.serverProcess || this.serverProcess.killed) {
            throw new Error('RAG server çalışmıyor');
        }

        const id = `req-${this.requestId++}`;
        const request = {
            jsonrpc: '2.0',
            id,
            method: `tools/call`,
            params: {
                name: method,
                arguments: params
            }
        };

        return new Promise((resolve, reject) => {
            this.pendingRequests.set(id, (response: any) => {
                if (response.error) {
                    reject(new Error(response.error.message));
                } else {
                    resolve(response.result);
                }
            });

            this.serverProcess!.stdin?.write(JSON.stringify(request) + '\n');

            setTimeout(() => {
                if (this.pendingRequests.has(id)) {
                    this.pendingRequests.delete(id);
                    reject(new Error('Request timeout'));
                }
            }, 30000);
        });
    }

    dispose(): void {
        if (this.serverProcess && !this.serverProcess.killed) {
            this.serverProcess.kill();
        }
    }

    private resolveScriptPath(scriptPath: string): string {
        if (scriptPath.includes('${workspaceFolder}')) {
            const workspace = vscode.workspace.workspaceFolders?.[0];
            if (workspace) {
                scriptPath = scriptPath.replace('${workspaceFolder}', workspace.uri.fsPath);
            }
        }
        return path.resolve(scriptPath);
    }
}

export class LiberoFPGAParticipant {
    private ragClient: LiberoRAGClient;

    constructor(context: vscode.ExtensionContext, ragClient: LiberoRAGClient) {
        this.ragClient = ragClient;
    }

    async handleChatRequest(
        request: vscode.ChatRequest,
        context: vscode.ChatContext,
        stream: vscode.ChatResponseStream,
        token: vscode.CancellationToken
    ): Promise<vscode.ChatResult> {
        
        stream.progress('Libero FPGA Expert düşünüyor...');

        try {
            const userMessage = request.prompt;
            const command = request.command;

            let response: ChatResult;

            if (command === 'search') {
                // Döküman arama
                const docs = await this.ragClient.search(userMessage, 5);
                
                stream.markdown(`**📚 ${docs.length} döküman bulundu:**\n\n`);
                
                for (const doc of docs) {
                    stream.markdown(`### ${doc.source}\n`);
                    stream.markdown(`${doc.content.substring(0, 300)}...\n\n`);
                }

                return { metadata: { command: 'search' } };

            } else if (command === 'code') {
                // Kod örneği
                const match = userMessage.match(/(verilog|vhdl|tcl|c)/i);
                const language = match ? match[1].toLowerCase() : 'verilog';
                
                const code = await this.ragClient.getCodeExample(userMessage, language);
                
                stream.markdown(`**📝 ${language.toUpperCase()} Kod Örneği:**\n\n`);
                stream.markdown(code + '\n\n');

                return { metadata: { command: 'code' } };

            } else if (command === 'explain') {
                // Açıklama
                response = await this.ragClient.ask(`${userMessage} nedir? Detaylı açıkla.`);

            } else {
                // Genel soru-cevap
                response = await this.ragClient.ask(userMessage);
            }

            // Cevabı stream et
            stream.markdown(response.answer + '\n\n');

            if (response.sources && response.sources.length > 0) {
                stream.markdown(`**📚 Kaynaklar:** ${response.sources.join(', ')}\n\n`);
            }

            if (response.tokens) {
                stream.markdown(`**💰 Token:** ${response.tokens}\n`);
            }

            return { metadata: { command: command || 'default' } };

        } catch (error: any) {
            stream.markdown(`❌ **Hata:** ${error.message}\n`);
            return { errorDetails: { message: error.message } };
        }
    }
}

export async function activate(context: vscode.ExtensionContext) {
    console.log('Libero FPGA Expert extension aktivasyonu başladı');

    // RAG Client başlat
    const ragClient = new LiberoRAGClient(context);
    
    const config = vscode.workspace.getConfiguration('liberoExpert');
    const autoStart = config.get<boolean>('autoStart', true);

    if (autoStart) {
        try {
            await vscode.window.withProgress({
                location: vscode.ProgressLocation.Notification,
                title: 'Libero FPGA Expert başlatılıyor...',
                cancellable: false
            }, async () => {
                await ragClient.start();
            });

            vscode.window.showInformationMessage('✅ Libero FPGA Expert hazır!');
        } catch (error: any) {
            vscode.window.showErrorMessage(`❌ RAG server başlatılamadı: ${error.message}`);
            return;
        }
    }

    // Chat Participant kaydet
    const participant = new LiberoFPGAParticipant(context, ragClient);
    
    const chatParticipant = vscode.chat.createChatParticipant(
        'libero-fpga-expert.chat',
        (request, context, stream, token) => {
            return participant.handleChatRequest(request, context, stream, token);
        }
    );

    // Icon opsiyonel
    // chatParticipant.iconPath = vscode.Uri.file(
    //     context.asAbsolutePath('resources/icon.png')
    // );

    context.subscriptions.push(chatParticipant);

    // Cleanup
    context.subscriptions.push({
        dispose: () => ragClient.dispose()
    });

    // Komutlar
    context.subscriptions.push(
        vscode.commands.registerCommand('liberoExpert.startServer', async () => {
            await ragClient.start();
            vscode.window.showInformationMessage('Libero RAG Server başlatıldı');
        })
    );

    console.log('Libero FPGA Expert extension aktif!');
}

export function deactivate() {
    console.log('Libero FPGA Expert extension deaktive ediliyor');
}
