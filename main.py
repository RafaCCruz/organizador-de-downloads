import os
import shutil

PASTA = "C:/Users/DELL/Downloads"  # Troca pelo seu caminho!

CATEGORIAS = {
    "🖼️ Imagens":      [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "🎵 Músicas":      [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "🎬 Vídeos":       [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "📄 Documentos":   [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".pptx"],
    "💾 Programas":    [".exe", ".msi", ".dmg", ".pkg", ".deb"],
    "🗜️ Compactados":  [".zip", ".rar", ".tar", ".gz", ".7z"],
    "💻 Códigos":      [".py", ".js", ".html", ".css", ".java", ".c", ".cpp"],
    "📦 Outros":       []
}


def descobrir_categoria(extensao):
    for categoria, extensoes in CATEGORIAS.items():
        if extensao.lower() in extensoes:
            return categoria
    return "📦 Outros"


def organizar():
    print("\n🚀 Iniciando o organizador...\n")

    if not os.path.exists(PASTA):
        print(f"❌ Pasta não encontrada: {PASTA}")
        return

    arquivos_movidos = 0
    arquivos_ignorados = 0

    for nome_arquivo in os.listdir(PASTA):
        caminho_completo = os.path.join(PASTA, nome_arquivo)

        if os.path.isdir(caminho_completo):
            arquivos_ignorados += 1
            continue

        _, extensao = os.path.splitext(nome_arquivo)
        categoria = descobrir_categoria(extensao)

        pasta_destino = os.path.join(PASTA, categoria)
        os.makedirs(pasta_destino, exist_ok=True)

        destino_final = os.path.join(pasta_destino, nome_arquivo)

        if os.path.exists(destino_final):
            print(f"⚠️  Já existe: {nome_arquivo} (pulando...)")
            continue

        shutil.move(caminho_completo, destino_final)
        print(f"✅ {nome_arquivo}  →  {categoria}")
        arquivos_movidos += 1

    print("\n" + "="*45)
    print(f"✅ Arquivos movidos:   {arquivos_movidos}")
    print(f"⏭️  Arquivos ignorados: {arquivos_ignorados}")
    print("="*45)
    print("\n🎉 Downloads organizado com sucesso!\n")


if __name__ == "__main__":
    print("="*45)
    print("   📂 ORGANIZADOR DE DOWNLOADS")
    print("="*45)
    print(f"\n📌 Pasta alvo: {PASTA}")

    confirmacao = input("\nDeseja organizar agora? (s/n): ").strip().lower()

    if confirmacao == "s":
        organizar()
    else:
        print("\n❌ Operação cancelada.")