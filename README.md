# ransomware-simulado

> ⚠️ **Aviso importante:**  
> Este projeto é **estritamente educacional**.  
> Não execute os scripts em computadores pessoais ou ambientes de produção.  
> Use **somente em máquinas virtuais isoladas**, com snapshot e rede desligada.  
> O objetivo é compreender o funcionamento e defesa contra ransomwares.

## 📘 Descrição
Este projeto contém **duas ferramentas didáticas** em Python que simulam o processo de criptografia e descriptografia de arquivos.

- `encrypt_simulado.py` → simula a criptografia de arquivos (modo seguro).
- `decrypt_simulado.py` → restaura os arquivos simulados.

Nenhum dado real é modificado — os scripts apenas **geram cópias criptografadas de teste**.

## 🚀 Como executar (modo seguro)
1. Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # no Windows

---

### 🧠 2) Agora no terminal do VSCode
Rode apenas estes 4 comandos (na pasta do projeto):

```powershell
git add .
git commit -m "Adiciona encrypt_simulado.py, decrypt_simulado.py e README com alertas"
git branch -M main
git push -u origin main
