import os
import shutil

# ====================================
# CONFIGURAÇÃO — altere o caminho aqui
# ====================================
PASTA_ALVO = os.path.expanduser("~/Desktop")

# Categorias e extensões
CATEGORIAS = {
    "📸 Imagens":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "🎥 Vídeos":      [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv"],
    "🎵 Músicas":     [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "📄 Documentos":  [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".pptx"],
    "💾 Programas":   [".exe", ".msi", ".dmg", ".pkg", ".deb"],
    "🗜️ Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "💻 Código":      [".py", ".js", ".html", ".css", ".json", ".ts", ".php"],
    "📦 Outros":      []
}

def obter_categoria(extensao):
    for categoria, extensoes in CATEGORIAS.items():
        if extensao.lower() in extensoes:
            return categoria
    return "📦 Outros"

def organizar():
    arquivos = [f for f in os.listdir(PASTA_ALVO)
                if os.path.isfile(os.path.join(PASTA_ALVO, f))]

    if not arquivos:
        print("✅ Nenhum arquivo para organizar!")
        return

    movidos = 0
    print(f"🔍 Encontrados {len(arquivos)} arquivos...\n")

    for arquivo in arquivos:
        extensao = os.path.splitext(arquivo)[1]
        categoria = obter_categoria(extensao)

        pasta_destino = os.path.join(PASTA_ALVO, categoria)
        os.makedirs(pasta_destino, exist_ok=True)

        origem = os.path.join(PASTA_ALVO, arquivo)
        destino = os.path.join(pasta_destino, arquivo)

        # Evita sobrescrever arquivos com mesmo nome
        if os.path.exists(destino):
            nome, ext = os.path.splitext(arquivo)
            destino = os.path.join(pasta_destino, f"{nome}_copia{ext}")

        shutil.move(origem, destino)
        print(f"  ✔ {arquivo} → {categoria}")
        movidos += 1

    print(f"\n✅ {movidos} arquivos organizados com sucesso!")

if __name__ == "__main__":
    print("=" * 40)
    print("   🗂️  Organizador de Arquivos")
    print("=" * 40)
    resposta = input("\nIsso vai organizar seu Desktop. Continuar? (s/n): ")
    if resposta.lower() == "s":
        organizar()
    else:
        print("❌ Operação cancelada.")