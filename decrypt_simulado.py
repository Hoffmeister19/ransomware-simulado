"""
decrypt_simulado.py
Descriptografa arquivos em test_files/encrypted/ usando chave em chave.key
"""

import os
from cryptography.fernet import Fernet

KEY_FILE = "chave.key"
ENCRYPTED_DIR = os.path.join("test_files", "encrypted")
RESTORED_DIR = os.path.join("test_files", "restored")

def carregar_chave():
    return open(KEY_FILE, "rb").read()

def descriptografar_dados(dados, chave):
    f = Fernet(chave)
    return f.decrypt(dados)

def main():
    if not os.path.exists(KEY_FILE):
        print("Arquivo de chave chave.key não encontrado.")
        return
    if not os.path.isdir(ENCRYPTED_DIR):
        print(f"Pasta {ENCRYPTED_DIR} não encontrada — nada para restaurar.")
        return

    chave = carregar_chave()
    for raiz, _, arquivos in os.walk(ENCRYPTED_DIR):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            with open(caminho, "rb") as f:
                dados = f.read()
            dados_dec = descriptografar_dados(dados, chave)
            rel = os.path.relpath(caminho, ENCRYPTED_DIR)
            # remove sufixo .enc se existir
            if rel.endswith(".enc"):
                rel = rel[:-4]
            destino = os.path.join(RESTORED_DIR, rel)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with open(destino, "wb") as f:
                f.write(dados_dec)
    print(f"Arquivos restaurados em: {RESTORED_DIR}")

if __name__ == "__main__":
    main()
