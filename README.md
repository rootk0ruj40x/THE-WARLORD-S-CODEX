# 🐺 The Warlord's Codex

**The Warlord's Codex** é uma ferramenta de **Bug Bounty & Pentest** baseada em Streamlit. Ela atua como um Grimório Tático, organizando ferramentas, automatizando comandos e gerenciando o fluxo de ataque (Pipeline).

## 🚀 Funcionalidades

- **Mapeamento Visual:** Fluxograma interativo do pipeline de ataque.
- **Arsenal Organizado:** Ferramentas divididas por categorias (Recon, Web, Mobile, etc.).
- **Persistência de Dados:** Salva seu alvo e anotações automaticamente (arquivo JSON local).
- **Checklist OWASP:** Barra de progresso para acompanhar a metodologia.
- **Gerador de Relatórios:** Criação automática de templates Markdown para submissão de falhas.

## 🛠️ Instalação

### Pré-requisitos
Você precisa ter o **Python 3.8+** instalado.
Para o gráfico funcionar, você precisa do **Graphviz** no sistema:

* **Linux (Kali/Ubuntu):** `sudo apt install graphviz`
* **Mac:** `brew install graphviz`
* **Windows:** Baixe o instalador no site oficial.

### Passo a Passo

1. Clone o repositório:
   ```bash
   git clone [https://github.com/SEU_USUARIO/Warlord-Codex.git](https://github.com/SEU_USUARIO/Warlord-Codex.git)
   cd Warlord-Codex
