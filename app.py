import streamlit as st
import json
import os
import datetime
# Tenta importar graphviz de forma segura
try:
    import graphviz
except ImportError:
    graphviz = None

# --- Configuração da Página ---
st.set_page_config(
    page_title="BOUNTY GRIMOIRE v8: WARLORD",
    page_icon="💀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS Cyberpunk ---
st.markdown("""
    <style>
    .stApp {background-color: #050505;}
    h1, h2, h3 {color: #00ff41; font-family: 'Courier New'; text-transform: uppercase;}
    .stExpander {border: 1px solid #333; background-color: #111;}
    .stCodeBlock {border-left: 3px solid #00ff41;}
    .conselho-box {
        padding: 10px; border-radius: 5px; background-color: #1a1a00; 
        border: 1px solid #ffff00; color: #ffff00; margin-bottom: 10px;
    }
    a {color: #00ff41 !important; text-decoration: none;}
    a:hover {text-decoration: underline; color: #fff !important;}
    /* Estilo para os botões de tópico */
    div[data-testid="stHorizontalBlock"] button {
        background-color: #111; border: 1px solid #333; color: #fff;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SISTEMA DE MEMÓRIA (JSON) ---
DB_FILE = "hunter_data.json"

def carregar_dados():
    if not os.path.exists(DB_FILE):
        return {"alvo_atual": "", "notas": "", "checklist": {}}
    try:
        with open(DB_FILE, "r") as f: return json.load(f)
    except: return {"alvo_atual": "", "notas": "", "checklist": {}}

def salvar_dados(dados):
    with open(DB_FILE, "w") as f: json.dump(dados, f)

db = carregar_dados()

# --- Sidebar ---
st.sidebar.header("🎯 ALVO DA MISSÃO")
alvo_input = st.sidebar.text_input("Domínio", value=db.get("alvo_atual", "alvo.com"))

if st.sidebar.button("💾 Salvar Alvo"):
    db["alvo_atual"] = alvo_input
    salvar_dados(db)
    st.sidebar.toast("Alvo atualizado!", icon="🎯")

url_alvo = f"https://{alvo_input}"
st.sidebar.divider()

# --- CONSELHEIRO ---
st.sidebar.subheader("🦉 Conselheiro")
check_count = sum(db.get("checklist", {}).values())

if check_count == 0:
    st.sidebar.markdown('<div class="conselho-box"><b>Início:</b> Vá em <b>ARSENAL > RECON</b> e comece mapeando a superfície com <i>Subfinder</i>.</div>', unsafe_allow_html=True)
elif check_count < 3:
    st.sidebar.markdown('<div class="conselho-box"><b>Filtro:</b> Você tem muitos domínios? Vá em <b>ARSENAL > WEB</b> e use o <i>HTTPX</i> para limpar a lista.</div>', unsafe_allow_html=True)
elif check_count < 6:
    st.sidebar.markdown('<div class="conselho-box"><b>Ataque:</b> Hora de achar falhas. Use <i>Nuclei</i> em <b>VULNERABILITY</b> e <i>Katana</i> em <b>WEB</b>.</div>', unsafe_allow_html=True)
else:
    st.sidebar.markdown('<div class="conselho-box"><b>Exploit:</b> Tudo automatizado feito. Agora use <i>SQLMap</i> ou teste inputs manuais no navegador.</div>', unsafe_allow_html=True)

# --- MEGA BANCO DE DADOS (TOPIC DIVIDED) ---
ferramentas = {
    "🌐 RECON & INFRA": [
        {"nome": "Subfinder", "cmd": f"subfinder -d {alvo_input} -o subs.txt", "expl": "Descoberta rápida de subdomínios.", "wiki": "https://github.com/projectdiscovery/subfinder"},
        {"nome": "Assetfinder", "cmd": f"assetfinder --subs-only {alvo_input} >> subs.txt", "expl": "Fonte extra de subdomínios.", "wiki": "https://github.com/tomnomnom/assetfinder"},
        {"nome": "Amass Enum", "cmd": f"amass enum -d {alvo_input} -active", "expl": "Reconhecimento pesado e profundo (Lento).", "wiki": "https://github.com/owasp-amass/amass"},
        {"nome": "Naabu", "cmd": f"naabu -host {alvo_input} -p - -o portas.txt", "expl": "Port scanner super rápido (substituto do Nmap).", "wiki": "https://github.com/projectdiscovery/naabu"},
        {"nome": "Findomain", "cmd": f"findomain -t {alvo_input} -u subs_findomain.txt", "expl": "Ferramenta em Rust muito rápida para domínios.", "wiki": "https://github.com/Findomain/Findomain"}
    ],
    "🕸️ WEB & CRAWLING": [
        {"nome": "HTTPX", "cmd": "cat subs.txt | httpx -title -tech-detect -o vivos.txt", "expl": "Verifica quais sites abrem e detecta tecnologias.", "wiki": "https://github.com/projectdiscovery/httpx"},
        {"nome": "Katana", "cmd": "cat vivos.txt | katana -jc -o urls.txt", "expl": "Crawler moderno. Acha links e JS escondidos.", "wiki": "https://github.com/projectdiscovery/katana"},
        {"nome": "Gau (Get All Urls)", "cmd": f"gau {alvo_input} >> urls.txt", "expl": "Busca URLs em várias fontes (Wayback, AlienVault).", "wiki": "https://github.com/lc/gau"},
        {"nome": "Waybackurls", "cmd": f"waybackurls {alvo_input} >> urls.txt", "expl": "Clássico para histórico de URLs.", "wiki": "https://github.com/tomnomnom/waybackurls"},
        {"nome": "Arjun", "cmd": f"arjun -u {url_alvo}", "expl": "Descobre parâmetros ocultos (ex: ?admin=true).", "wiki": "https://github.com/s0md3v/Arjun"}
    ],
    "🔍 FUZZING & DIR": [
        {"nome": "FFuF", "cmd": f"ffuf -u {url_alvo}/FUZZ -w common.txt -mc 200", "expl": "Fuzzing de diretórios extremamente rápido.", "wiki": "https://github.com/ffuf/ffuf"},
        {"nome": "Gobuster", "cmd": f"gobuster dir -u {url_alvo} -w common.txt -t 40", "expl": "Clássico scanner de diretórios.", "wiki": "https://github.com/OJ/gobuster"},
        {"nome": "Dirsearch", "cmd": f"dirsearch -u {url_alvo} -e php,html,js", "expl": "Scanner fácil de usar, já vem com wordlist própria.", "wiki": "https://github.com/maurosoria/dirsearch"}
    ],
    "💣 VULNERABILITY": [
        {"nome": "Nuclei", "cmd": f"nuclei -l vivos.txt -t cves/", "expl": "O Scanner #1. Detecta milhares de CVEs.", "wiki": "https://github.com/projectdiscovery/nuclei"},
        {"nome": "Nikto", "cmd": f"nikto -h {url_alvo}", "expl": "Scanner antigo, mas ótimo para achar configs erradas de servidor.", "wiki": "https://github.com/sullo/nikto"},
        {"nome": "WPScan", "cmd": f"wpscan --url {url_alvo} --enumerate p,t,u", "expl": "Obrigatório para alvos WordPress.", "wiki": "https://github.com/wpscanteam/wpscan"},
        {"nome": "Subzy", "cmd": "subzy -targets subs.txt", "expl": "Verifica se algum subdomínio pode ser sequestrado (Takeover).", "wiki": "https://github.com/LukaSikic/subzy"}
    ],
    "☠️ EXPLOITATION": [
        {"nome": "SQLMap", "cmd": f"sqlmap -u '{url_alvo}?id=1' --batch --dbs", "expl": "O rei do SQL Injection.", "wiki": "https://github.com/sqlmapproject/sqlmap"},
        {"nome": "Dalfox", "cmd": f"dalfox url '{url_alvo}?q=test'", "expl": "Exploração automática de XSS.", "wiki": "https://github.com/hahwul/dalfox"},
        {"nome": "Commix", "cmd": f"commix -u '{url_alvo}?cmd=test'", "expl": "Para Command Injection (RCE).", "wiki": "https://github.com/commixproject/commix"}
    ],
    "📱 MOBILE / APK": [
        {"nome": "APKTool", "cmd": "apktool d app_alvo.apk", "expl": "Descompila o APK para ler o código fonte (Smali).", "wiki": "https://ibotpeaches.github.io/Apktool/"},
        {"nome": "Jadx", "cmd": "jadx-gui app_alvo.apk", "expl": "Transforma o APK em código Java legível.", "wiki": "https://github.com/skylot/jadx"},
        {"nome": "MobSF (Docker)", "cmd": "docker run -it -p 8000:8000 opensecurity/mobile-security-framework-mobsf", "expl": "Framework completo de análise estática/dinâmica (Requer Docker).", "wiki": "https://github.com/MobSF/Mobile-Security-Framework-MobSF"}
    ]
}

# --- Interface Principal ---
st.title("🐺 THE WARLORD'S CODEX")
st.caption(f"Status: Conectado ao alvo **{alvo_input}**")

# Abas Principais
tab_map, tab_arsenal, tab_check, tab_notes, tab_report = st.tabs(["🗺️ MAPA", "🛠️ ARSENAL", "✅ CHECKLIST", "📝 NOTAS", "📄 RELATÓRIO"])

# --- ABA 1: MAPA ---
with tab_map:
    st.header("Pipeline de Ataque")
    if graphviz:
        try:
            graph = graphviz.Digraph()
            graph.attr(bgcolor='#0e0e0e', fontcolor='white', rankdir='LR')
            graph.attr('node', style='filled', color='#1f1f1f', fontcolor='#00ff41', shape='box', fontname='Courier')
            graph.attr('edge', color='white')

            graph.node('A', 'Domínio')
            graph.node('B', 'Subdomínios')
            graph.node('C', 'Web Server (Vivos)')
            graph.node('D', 'Diretórios & Params')
            graph.node('E', 'Vulnerabilidades')

            graph.edge('A', 'B', label=' Recon')
            graph.edge('B', 'C', label=' Filtragem')
            graph.edge('C', 'D', label=' Crawling/Fuzz')
            graph.edge('C', 'E', label=' Scanning')
            graph.edge('D', 'E', label=' Exploiting')

            st.graphviz_chart(graph)
        except: st.warning("Graphviz não instalado. O gráfico não será exibido.")
    else: st.warning("Instale 'graphviz' para ver o mapa.")

# --- ABA 2: ARSENAL (NOVA ESTRUTURA) ---
with tab_arsenal:
    st.subheader("Escolha a Categoria Tática")
    
    # Menu de Tópicos
    topicos = list(ferramentas.keys())
    # Cria abas internas para os tópicos
    abas_topicos = st.tabs(topicos)
    
    # Preenche cada aba com suas ferramentas
    for i, topico in enumerate(topicos):
        with abas_topicos[i]:
            st.markdown(f"### Ferramentas de {topico}")
            for tool in ferramentas[topico]:
                with st.expander(f"🔧 **{tool['nome']}**"):
                    st.write(f"ℹ️ {tool['expl']}")
                    st.code(tool['cmd'], language="bash")
                    st.markdown(f"👉 [Wiki Oficial]({tool['wiki']})")

# --- ABA 3: CHECKLIST ---
with tab_check:
    st.header("Metodologia OWASP")
    col_a, col_b = st.columns(2)
    itens_check = [
        "1. Recon: Subdomínios (Subfinder/Amass)",
        "2. Infra: Portas Abertas (Naabu)",
        "3. Web: Sites Ativos (HTTPX)",
        "4. Web: Tecnologias (Wappalyzer)",
        "5. Discovery: Arquivos Ocultos (FFuF)",
        "6. Discovery: Parâmetros (Arjun)",
        "7. Vuln: Scan Automático (Nuclei)",
        "8. Manual: XSS e SQLi",
        "9. Manual: Broken Access Control (IDOR)",
        "10. Mobile: Decompilação de APK (se houver)"
    ]
    
    checks = db.get("checklist", {})
    count = 0
    for item in itens_check:
        chk = st.checkbox(item, value=checks.get(item, False))
        checks[item] = chk
        if chk: count += 1
            
    if st.button("Salvar Checklist"):
        db["checklist"] = checks
        salvar_dados(db)
        st.rerun()
    
    st.divider()
    st.progress(count / len(itens_check))

# --- ABA 4: NOTAS ---
with tab_notes:
    st.header("Diário de Bordo")
    notas = st.text_area("Log de Missão:", value=db.get("notas", ""), height=400)
    if st.button("Salvar Log"):
        db["notas"] = notas
        salvar_dados(db)
        st.success("Log atualizado.")

# --- ABA 5: RELATÓRIO ---
with tab_report:
    st.header("Gerar Report")
    with st.form("rep"):
        titulo = st.text_input("Título", "Vulnerabilidade X")
        sev = st.selectbox("Severidade", ["Critical", "High", "Medium", "Low"])
        desc = st.text_area("Descrição", "Detalhes...")
        poc = st.text_area("Prova de Conceito", "Passos...")
        if st.form_submit_button("Gerar Markdown"):
            txt = f"# {titulo}\n\n**Sev:** {sev}\n**Alvo:** {alvo_input}\n\n## Desc\n{desc}\n\n## POC\n{poc}"
            st.code(txt)
            st.download_button("Download", txt, file_name="report.md")
