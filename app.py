
import streamlit as st
import pandas as pd
import unicodedata
from datetime import date, datetime
from uuid import uuid4

st.set_page_config(
    page_title="Plena | Inteligência Financeira",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root {
    --green: #294E43;
    --green-dark: #203E35;
    --green-mid: #668D78;
    --bg: #F1F5F2;
    --border: #DCE6DF;
    --text: #30483C;
    --muted: #7B8981;
}
.stApp {
    background: var(--bg);
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}
.block-container {
    max-width: 1550px;
    padding-top: 3.7rem !important;
    padding-right: 2.3rem !important;
    padding-bottom: 3rem !important;
    padding-left: 2.3rem !important;
}
h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--green-dark) !important;
    letter-spacing: -0.035em;
}
h1 { font-size: 2rem !important; font-weight: 800 !important; }
h2 { font-size: 1.45rem !important; font-weight: 700 !important; }
h3 { font-size: 1.1rem !important; font-weight: 700 !important; }
[data-testid="stSidebar"] { background: var(--green); }
[data-testid="stSidebar"] > div:first-child { padding-top: 1rem; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1 {
    margin-top: 0;
    margin-bottom: .2rem;
}
[data-testid="stSidebar"] * { color: #FFFFFF; }
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: #CADBD0; }
[data-testid="stSidebar"] .stButton > button {
    display: flex;
    width: 100%;
    min-height: 44px;
    align-items: center;
    justify-content: flex-start !important;
    text-align: left !important;
    padding: 10px 14px !important;
    border: 1px solid transparent;
    border-radius: 10px;
    background: transparent;
    color: #EDF4EF;
    box-shadow: none;
}
[data-testid="stSidebar"] .stButton > button > div {
    width: 100%;
    text-align: left !important;
}
[data-testid="stSidebar"] .stButton > button p {
    width: 100%;
    text-align: left !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: #527568;
    border-color: #527568;
    color: #FFFFFF;
}
[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
    background: rgba(255,255,255,.12);
    border-color: transparent;
}
.stButton > button {
    border-radius: 10px;
    min-height: 40px;
    font-weight: 600;
    border: 1px solid var(--border);
    box-shadow: none;
}
.stButton > button:hover {
    border-color: #A9C3B1;
    background: #EDF4EF;
    color: var(--green);
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #F8FBF8 0%, #E7F0E9 100%);
    border: 1px solid #D4E3D7;
    border-left: 4px solid var(--green-mid);
    border-radius: 14px;
    padding: 16px 18px;
    box-shadow: 0 7px 20px rgba(32, 62, 53, .07);
    transition: transform .18s ease, box-shadow .18s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(32, 62, 53, .11);
}
[data-testid="stMetricLabel"] {
    color: #78877E;
    font-size: .82rem !important;
}
[data-testid="stMetricValue"] {
    color: var(--green);
    font-family: 'Manrope', sans-serif;
    font-weight: 700;
    font-size: clamp(1.05rem, 1.45vw, 1.4rem) !important;
    line-height: 1.2 !important;
}
[data-testid="stProgressBar"] > div {
    background: #E4EDE6 !important;
    border-radius: 999px;
    overflow: hidden;
}
[data-testid="stProgressBar"] > div > div {
    background: var(--green-mid) !important;
    border-radius: 999px;
}
.limit-progress {
    height: 10px;
    width: 100%;
    margin: 8px 0;
    overflow: hidden;
    border-radius: 999px;
    background: #E4EDE6;
}
.limit-progress-fill {
    display: block;
    height: 100%;
    border-radius: inherit;
    transition: width .3s ease;
}
.limit-progress.normal .limit-progress-fill { background: #668D78; }
.limit-progress.warning .limit-progress-fill { background: #D69B36; }
.limit-progress.exceeded .limit-progress-fill { background: #C65D57; }
[data-testid="stVegaLiteChart"],
[data-testid="stVegaLiteChart"] .vega-embed,
[data-testid="stVegaLiteChart"] svg,
[data-testid="stVegaLiteChart"] canvas {
    background: transparent !important;
}
[data-testid="stVegaLiteChart"] .background {
    fill: transparent !important;
}
[data-testid="stDataFrame"] { border: 1px solid var(--border); border-radius: 12px; }
[data-testid="stChatMessage"] {
    background: #F8FAF8;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 13px 16px;
    margin-bottom: 10px;
}
[data-testid="stChatInput"] {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 14px;
}
.st-key-login_brand {
    height: 510px;
    min-height: 510px;
    box-sizing: border-box;
    padding: 38px !important;
    border-radius: 18px 0 0 18px;
    background: linear-gradient(145deg, #294E43, #203E35);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
}
.st-key-login_brand h1,
.st-key-login_brand h2,
.st-key-login_brand h3,
.st-key-login_brand p,
.st-key-login_brand [data-testid="stMarkdownContainer"],
.st-key-login_brand [data-testid="stCaptionContainer"] {
    color: #FFFFFF !important;
}
.st-key-login_brand h1 {
    font-size: 46px !important;
    letter-spacing: -3px !important;
}
.st-key-login_brand h2 {
    font-size: 29px !important;
    line-height: 1.3 !important;
}
.st-key-login_brand [data-testid="stCaptionContainer"] { color: #D2E0D6 !important; }
.st-key-login_panel {
    height: 510px;
    min-height: 510px;
    box-sizing: border-box;
    padding: 30px 34px !important;
    border: 1px solid #E2EAE4;
    border-radius: 0 18px 18px 0;
    background: #FFFFFF;
    overflow-y: auto;
}
.st-key-login_panel [data-baseweb="tab-list"] {
    gap: 24px;
    border-bottom: 1px solid #E8EEE9;
}
.st-key-login_panel [data-baseweb="tab"] { padding: 11px 3px; }
.st-key-login_panel [data-testid="stTextInput"] input {
    min-height: 46px;
    border-radius: 9px;
    background: #FAFCFA;
    border: 1px solid var(--border);
}
.st-key-login_panel [data-testid="stFormSubmitButton"] button {
    min-height: 47px;
    background: var(--green);
    color: #FFFFFF;
    border: 0;
    border-radius: 9px;
    font-weight: 700;
}
.st-key-login_panel [data-testid="stFormSubmitButton"] button:hover {
    background: #3C6757;
    color: #FFFFFF;
}
.login-description { color: #89968E; font-size: 13px; }
.page-eyebrow {
    color: #87968D;
    font-size: .72rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}
.page-intro {
    padding: 18px 22px;
    border: 1px solid #DCE8DF;
    border-radius: 15px;
    background: #E7F0E9;
    margin: 12px 0 24px;
}
.page-intro p { margin: 0; color: #65786C; }
.section-caption { color: #89968E; font-size: 13px; }
.institution-mark {
    display: inline-flex;
    width: 48px;
    height: 48px;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
    background: #E6EFE8;
    border: 1px solid #D7E4DA;
    color: var(--green);
    font-family: 'Manrope', sans-serif;
    font-weight: 800;
    font-size: 23px;
}
@media (max-width: 900px) {
    .block-container {
        padding: 2rem 1rem !important;
    }
    .st-key-login_brand {
        height: auto;
        min-height: 330px;
        border-radius: 16px;
        padding: 28px !important;
    }
    .st-key-login_panel {
        height: auto;
        min-height: 440px;
        border-radius: 16px;
        padding: 25px !important;
    }
    .st-key-login_brand h2 { font-size: 24px !important; }
}
</style>
""", unsafe_allow_html=True)


def moeda(valor):
    return f"R$ {float(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def normalizar(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", str(texto).lower())
        if unicodedata.category(c) != "Mn"
    )


def inicializar_estado():
    padroes = {
        "usuarios": {},
        "usuario": None,
        "pagina": "Visão geral",
        "movimentos": [
            {"id": str(uuid4()), "descricao": "Salário", "categoria": "Salário", "data": date(2026, 12, 1), "tipo": "Receita", "valor": 5200.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Aluguel", "categoria": "Moradia", "data": date(2026, 12, 1), "tipo": "Despesa", "valor": 1250.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Supermercado", "categoria": "Alimentação", "data": date(2026, 12, 2), "tipo": "Despesa", "valor": 485.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Energia elétrica", "categoria": "Moradia", "data": date(2026, 12, 2), "tipo": "Despesa", "valor": 182.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Transporte", "categoria": "Transporte", "data": date(2026, 12, 2), "tipo": "Despesa", "valor": 76.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Restaurante", "categoria": "Alimentação", "data": date(2026, 12, 3), "tipo": "Despesa", "valor": 89.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Internet", "categoria": "Moradia", "data": date(2026, 12, 3), "tipo": "Despesa", "valor": 99.90, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Farmácia", "categoria": "Saúde", "data": date(2026, 12, 3), "tipo": "Despesa", "valor": 65.00, "origem": "Banco Horizonte (simulação)"},
            {"id": str(uuid4()), "descricao": "Cinema", "categoria": "Lazer", "data": date(2026, 12, 3), "tipo": "Despesa", "valor": 54.00, "origem": "Banco Horizonte (simulação)"}
        ],
        "categorias": [
            {"nome": "Salário", "tipo": "Receita", "limite": 0.0},
            {"nome": "Outras receitas", "tipo": "Receita", "limite": 0.0},
            {"nome": "Moradia", "tipo": "Despesa", "limite": 1800.0},
            {"nome": "Alimentação", "tipo": "Despesa", "limite": 800.0},
            {"nome": "Transporte", "tipo": "Despesa", "limite": 300.0},
            {"nome": "Saúde", "tipo": "Despesa", "limite": 300.0},
            {"nome": "Lazer", "tipo": "Despesa", "limite": 250.0},
            {"nome": "Outras despesas", "tipo": "Despesa", "limite": 0.0}
        ],
        "metas": [
            {"nome": "Viagem de férias", "atual": 1800.0, "objetivo": 5000.0, "prazo": date(2027, 12, 1)},
            {"nome": "Reserva de emergência", "atual": 3200.0, "objetivo": 6000.0, "prazo": date(2027, 6, 1)}
        ],
        "conexao": {
            "instituicao": "Banco Horizonte",
            "status": "Não conectado",
            "consentimento": False,
            "data_conexao": None,
            "conta": "Conta corrente demonstrativa"
        },
        "chat": []
    }
    for chave, valor in padroes.items():
        if chave not in st.session_state:
            st.session_state[chave] = valor


def dataframe_movimentos():
    return pd.DataFrame(st.session_state.movimentos)


def obter_resumo(dados=None):
    df = dataframe_movimentos() if dados is None else dados
    if df.empty:
        return 0.0, 0.0, 0.0, df
    receitas = float(df[df["tipo"] == "Receita"]["valor"].sum())
    despesas = float(df[df["tipo"] == "Despesa"]["valor"].sum())
    return receitas, despesas, receitas - despesas, df


def categorias_do_tipo(tipo):
    return [c["nome"] for c in st.session_state.categorias if c["tipo"] == tipo]


def adicionar_movimento(descricao, categoria, data_mov, tipo, valor, origem):
    st.session_state.movimentos.append({
        "id": str(uuid4()),
        "descricao": descricao,
        "categoria": categoria,
        "data": data_mov,
        "tipo": tipo,
        "valor": float(valor),
        "origem": origem
    })


def responder(pergunta):
    q = normalizar(pergunta)
    receitas, despesas, saldo, df = obter_resumo()
    if df.empty:
        return "Ainda não existem movimentações registradas. Cadastre receitas e despesas para começar."

    if any(x in q for x in ["onde estou gastando", "gasto mais", "maior gasto", "maior categoria"]):
        grupos = df[df["tipo"] == "Despesa"].groupby("categoria")["valor"].sum()
        if grupos.empty:
            return "Não existem despesas suficientes para essa análise."
        maior = grupos.idxmax()
        return f"Sua maior categoria de despesas é **{maior}**, com **{moeda(grupos[maior])}** registrados."

    for termo, categoria in [
        ("alimentacao", "Alimentação"), ("supermercado", "Alimentação"),
        ("moradia", "Moradia"), ("aluguel", "Moradia"),
        ("transporte", "Transporte"), ("saude", "Saúde"),
        ("farmacia", "Saúde"), ("lazer", "Lazer")
    ]:
        if termo in q:
            valor = df[(df["categoria"] == categoria) & (df["tipo"] == "Despesa")]["valor"].sum()
            return f"Suas despesas de {categoria} somam **{moeda(valor)}**."

    if any(x in q for x in ["quanto gastei", "total de despesa", "minhas despesas", "gastos do mes"]):
        quantidade = len(df[df["tipo"] == "Despesa"])
        return f"Suas despesas registradas somam **{moeda(despesas)}**. Considerei {quantidade} movimentações demonstrativas."

    if "saldo" in q or "quanto tenho" in q:
        return f"O resultado entre receitas e despesas registradas é **{moeda(saldo)}**."

    if "receita" in q or "salario" in q or "renda" in q:
        return f"Suas receitas registradas somam **{moeda(receitas)}**."

    if "reserva" in q or "emergencia" in q:
        metas = [m for m in st.session_state.metas if "reserva" in normalizar(m["nome"])]
        if not metas:
            return "Você ainda não possui uma meta de reserva cadastrada."
        meta = metas[0]
        percentual = meta["atual"] / meta["objetivo"] * 100 if meta["objetivo"] else 0
        return f"Sua reserva está em **{percentual:.0f}%**. Você acumulou {moeda(meta['atual'])} de {moeda(meta['objetivo'])}. Faltam {moeda(meta['objetivo'] - meta['atual'])}."

    if "meta" in q or "viagem" in q:
        if not st.session_state.metas:
            return "Você ainda não possui metas cadastradas."
        meta = st.session_state.metas[0]
        percentual = meta["atual"] / meta["objetivo"] * 100 if meta["objetivo"] else 0
        return f"Sua meta **{meta['nome']}** está em **{percentual:.0f}%**. Você acumulou {moeda(meta['atual'])} de {moeda(meta['objetivo'])}."

    if "limite" in q:
        gastos = df[df["tipo"] == "Despesa"].groupby("categoria")["valor"].sum()
        linhas = []
        for cat in st.session_state.categorias:
            if cat["tipo"] == "Despesa" and cat["limite"] > 0:
                linhas.append(f"- **{cat['nome']}**: {moeda(float(gastos.get(cat['nome'], 0)))} de {moeda(cat['limite'])}")
        return "Veja o acompanhamento dos seus limites:\n\n" + "\n".join(linhas)

    if any(x in q for x in ["economizar", "economia", "guardar dinheiro", "sugestao"]):
        grupos = df[df["tipo"] == "Despesa"].groupby("categoria")["valor"].sum()
        if grupos.empty:
            return "Ainda não existem despesas suficientes para sugestões."
        maior = grupos.idxmax()
        return f"Sua maior categoria de despesas é **{maior}**, com {moeda(grupos[maior])}. Uma possibilidade é estabelecer um limite mensal e acompanhar os gastos semanalmente."

    if "juros compostos" in q:
        return "Juros compostos são calculados sobre o valor inicial e também sobre os juros acumulados anteriormente."
    if "cartao" in q:
        return "Para organizar o cartão, acompanhe suas compras, confira a fatura e procure pagar o valor integral."
    if any(x in q for x in ["investimento", "investir", "acoes", "bolsa"]):
        return "Posso explicar conceitos gerais sobre investimentos. É importante considerar objetivos, prazo, custos e riscos. Os registros disponíveis não são suficientes para indicar um investimento específico."
    if any(x in q for x in ["oi", "ola", "bom dia", "boa tarde", "boa noite"]):
        return "Olá! Sou a Plena, sua assistente financeira. Posso ajudar a consultar gastos, acompanhar metas e entender melhor sua organização financeira."
    return "Não encontrei informações suficientes para responder a essa pergunta com segurança nos registros disponíveis. Você pode perguntar sobre despesas, receitas, categorias, saldo, limites ou metas financeiras."


def conectar_banco():
    st.session_state.conexao.update({
        "status": "Conectado (simulação)",
        "consentimento": True,
        "data_conexao": datetime.now().strftime("%d/%m/%Y %H:%M")
    })


def revogar_conexao():
    st.session_state.conexao.update({
        "status": "Consentimento revogado",
        "consentimento": False,
        "data_conexao": None
    })


def renderizar_barra_limite(percentual):
    percentual = max(float(percentual), 0.0)
    progresso = min(percentual, 1.0)
    estado = "exceeded" if percentual > 1.0 else "warning" if percentual >= 0.8 else "normal"
    st.markdown(
        f'<div class="limit-progress {estado}" role="progressbar" '
        f'aria-label="Uso do limite" aria-valuemin="0" aria-valuemax="100" '
        f'aria-valuenow="{progresso * 100:.0f}">'
        f'<span class="limit-progress-fill" style="width:{progresso * 100:.1f}%"></span>'
        f'</div>',
        unsafe_allow_html=True
    )


inicializar_estado()


if st.session_state.usuario is None:
    esquerda, direita = st.columns([1, 1], gap="small")

    with esquerda:
        with st.container(height=510, border=False, key="login_brand"):
            st.markdown("# plena.")
            st.caption("INTELIGÊNCIA PARA SUA VIDA FINANCEIRA")
            st.write("")
            st.write("")
            st.markdown("## Mais clareza para suas escolhas financeiras.")
            st.write("Organize suas movimentações, acompanhe seus objetivos e tenha uma visão mais completa da sua vida financeira.")
            st.write("")
            st.write("")
            st.caption("PLENA · INTELIGÊNCIA FINANCEIRA")
            st.caption("Seu dinheiro, seus objetivos, suas escolhas.")

    with direita:
        with st.container(height=510, border=True, key="login_panel"):
            st.markdown("## Bem-vinda à Plena")
            st.caption("Acesse sua conta ou crie seu cadastro.")
            aba_login, aba_cadastro = st.tabs(["Entrar", "Criar conta"])

            with aba_login:
                with st.form("login_form"):
                    email = st.text_input("E-mail", placeholder="seuemail@exemplo.com")
                    senha = st.text_input("Senha", type="password", placeholder="Digite sua senha")
                    entrar = st.form_submit_button("Entrar na minha conta", use_container_width=True)
                if entrar:
                    registro = st.session_state.usuarios.get(email.strip().lower())
                    if registro and registro["senha"] == senha:
                        st.session_state.usuario = registro["nome"]
                        st.rerun()
                    else:
                        st.error("Cadastro não encontrado. Confira os dados ou crie uma conta.")

            with aba_cadastro:
                with st.form("cadastro_form"):
                    nome = st.text_input("Nome completo", placeholder="Como podemos chamar você?")
                    novo_email = st.text_input("E-mail", placeholder="seuemail@exemplo.com")
                    nova_senha = st.text_input("Criar senha", type="password", placeholder="Mínimo de 4 caracteres")
                    cadastrar = st.form_submit_button("Criar minha conta", use_container_width=True)
                if cadastrar:
                    chave_email = novo_email.strip().lower()
                    if not nome.strip() or not chave_email or len(nova_senha) < 4:
                        st.error("Informe nome, e-mail e senha com pelo menos 4 caracteres.")
                    elif chave_email in st.session_state.usuarios:
                        st.error("Este e-mail já possui cadastro.")
                    else:
                        st.session_state.usuarios[chave_email] = {"nome": nome.strip(), "senha": nova_senha}
                        st.success("Cadastro criado! Agora você pode entrar na aba Entrar.")
    st.stop()


with st.sidebar:
    st.markdown("# plena.")
    st.caption("INTELIGÊNCIA PARA SUA VIDA FINANCEIRA")
    st.caption("MENU PRINCIPAL")

    paginas = [
        ("Visão geral", "⌂"),
        ("Movimentações", "↔"),
        ("Gráficos financeiros", "▥"),
        ("Metas e limites", "◎"),
        ("Categorias", "▦"),
        ("Instituições e Open Finance", "◇"),
        ("Assistente Plena", "✧"),
        ("Sugestões de economia", "◇")
    ]

    for nome, icone in paginas:
        if st.button(f"{icone}  {nome}", key=f"menu_{nome}", use_container_width=True, type="primary" if st.session_state.pagina == nome else "secondary"):
            st.session_state.pagina = nome
            st.rerun()

    st.write("")
    st.divider()
    st.caption(f"Usuário: {st.session_state.usuario}")
    if st.button("Sair da conta", use_container_width=True):
        st.session_state.usuario = None
        st.rerun()
    st.caption("PLENA · PROTÓTIPO ACADÊMICO")
    st.caption("Dados fictícios para demonstração")


pagina = st.session_state.pagina


if pagina == "Visão geral":
    receitas, despesas, saldo, df = obter_resumo()
    st.caption("PAINEL FINANCEIRO · DEZEMBRO 2026")
    st.title("Sua vida financeira em um só lugar")

    with st.container(border=True):
        st.subheader("Bem-vinda à Plena")
        st.write("Acompanhe seu dinheiro, visualize seus hábitos e administre seus objetivos financeiros com mais clareza.")

    cards = st.columns(4)
    indicadores = [
        ("Saldo do período", moeda(saldo)),
        ("Receitas registradas", moeda(receitas)),
        ("Despesas registradas", moeda(despesas)),
        ("Metas em andamento", f"{len(st.session_state.metas):02d}")
    ]
    for col, (rotulo, valor) in zip(cards, indicadores):
        with col:
            st.metric(rotulo, valor)

    esquerda, direita = st.columns([1.5, 1], gap="large")
    with esquerda:
        st.subheader("Despesas por categoria")
        st.caption("Distribuição dos gastos registrados")
        categorias = df[df["tipo"] == "Despesa"].groupby("categoria")["valor"].sum().sort_values(ascending=False) if not df.empty else pd.Series(dtype=float)
        if not categorias.empty:
            maior = float(categorias.max())
            for nome, valor in categorias.items():
                st.write(f"**{nome}** — {moeda(valor)}")
                st.progress(float(valor / maior) if maior else 0)
        else:
            st.info("Não existem despesas registradas.")
    with direita:
        st.subheader("Resumo financeiro")
        st.metric("Total de receitas", moeda(receitas))
        st.metric("Total de despesas", moeda(despesas))
        st.metric("Resultado do período", moeda(saldo))

    st.subheader("Acompanhamento financeiro")
    esquerda, direita = st.columns([1.35, 1], gap="large")
    with esquerda:
        st.markdown("**Movimentações recentes**")
        st.caption("Últimos registros financeiros")
        if not df.empty:
            recentes = df.sort_values("data", ascending=False).head(5)
            tabela = recentes[["descricao", "categoria", "tipo", "valor"]].copy()
            tabela["valor"] = tabela["valor"].apply(moeda)
            tabela.columns = ["Descrição", "Categoria", "Tipo", "Valor"]
            st.dataframe(tabela, hide_index=True, use_container_width=True)
        else:
            st.info("Nenhuma movimentação cadastrada.")
    with direita:
        st.markdown("**Metas financeiras**")
        st.caption("Progresso dos seus objetivos")
        for meta in st.session_state.metas:
            percentual = meta["atual"] / meta["objetivo"] if meta["objetivo"] > 0 else 0
            st.write(f"**{meta['nome']}** · {percentual:.0%}")
            st.progress(min(percentual, 1.0))
            st.caption(f"{moeda(meta['atual'])} de {moeda(meta['objetivo'])}")

    st.subheader("Instituição financeira")
    conexao = st.session_state.conexao
    with st.container(border=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown("### Banco Horizonte")
            st.caption("Instituição financeira fictícia · Conta corrente demonstrativa")
            if conexao["consentimento"]:
                st.success("Conectado · simulação demonstrativa")
            else:
                st.info("Aguardando autorização demonstrativa")
        with col2:
            if st.button("Gerenciar conexão", key="overview_manage_connection", use_container_width=True):
                st.session_state.pagina = "Instituições e Open Finance"
                st.rerun()


elif pagina == "Movimentações":
    st.caption("REGISTROS FINANCEIROS")
    st.title("Movimentações financeiras")
    st.caption("Consulte, classifique e registre receitas e despesas.")
    receitas, despesas, saldo, df = obter_resumo()
    c1, c2, c3 = st.columns(3)
    c1.metric("Receitas", moeda(receitas))
    c2.metric("Despesas", moeda(despesas))
    c3.metric("Resultado", moeda(saldo))

    with st.expander("Cadastrar movimentação manualmente"):
        with st.form("nova_movimentacao"):
            descricao = st.text_input("Descrição")
            tipo = st.selectbox("Tipo", ["Despesa", "Receita"])
            categorias = categorias_do_tipo(tipo)
            categoria = st.selectbox("Categoria", categorias if categorias else ["Outras despesas"])
            data_mov = st.date_input("Data", value=date.today())
            valor = st.number_input("Valor (R$)", min_value=0.01, step=10.0)
            salvar = st.form_submit_button("Salvar movimentação")
        if salvar:
            if descricao.strip():
                adicionar_movimento(descricao.strip(), categoria, data_mov, tipo, valor, "Lançamento manual")
                st.success("Movimentação cadastrada!")
                st.rerun()
            else:
                st.error("Informe a descrição.")

    st.subheader("Histórico financeiro")
    filtro = st.selectbox("Filtrar movimentações", ["Todas", "Receita", "Despesa"])
    dados = dataframe_movimentos()
    if filtro != "Todas":
        dados = dados[dados["tipo"] == filtro]
    if not dados.empty:
        tabela = dados[["descricao", "categoria", "data", "tipo", "valor", "origem"]].copy()
        tabela["valor"] = tabela["valor"].apply(moeda)
        tabela.columns = ["Descrição", "Categoria", "Data", "Tipo", "Valor", "Origem"]
        st.dataframe(tabela, hide_index=True, use_container_width=True)
    else:
        st.info("Não existem movimentações para exibir.")


elif pagina == "Gráficos financeiros":
    st.caption("ANÁLISE FINANCEIRA")
    st.title("Gráficos financeiros")
    st.caption("Visualize receitas, despesas e a distribuição dos seus gastos.")
    df = dataframe_movimentos()
    if df.empty:
        st.info("Não existem dados suficientes para gerar gráficos.")
    else:
        df["mes"] = pd.to_datetime(df["data"]).dt.strftime("%m/%Y")
        meses = sorted(df["mes"].unique().tolist())
        periodo = st.selectbox("Período", ["Todos"] + meses)
        dados = df if periodo == "Todos" else df[df["mes"] == periodo]
        receitas, despesas, resultado, _ = obter_resumo(dados)
        c1, c2, c3 = st.columns(3)
        c1.metric("Receitas", moeda(receitas))
        c2.metric("Despesas", moeda(despesas))
        c3.metric("Resultado", moeda(resultado))

        esquerda, direita = st.columns([1.15, 1], gap="large")
        with esquerda:
            st.subheader("Comparativo financeiro")
            st.caption("Receitas e despesas no período selecionado")
            comparativo = pd.DataFrame({"Valor (R$)": [receitas, despesas]}, index=["Receitas", "Despesas"])
            st.bar_chart(comparativo, color="#668D78", height=330)
        with direita:
            st.subheader("Gastos por categoria")
            st.caption("Distribuição das despesas registradas")
            categorias = dados[dados["tipo"] == "Despesa"].groupby("categoria")["valor"].sum().sort_values(ascending=False)
            if not categorias.empty:
                st.bar_chart(categorias, color="#668D78", horizontal=True, height=330)
            else:
                st.info("Não existem despesas neste período.")

        st.subheader("Histórico de movimentações")
        historico = dados[["descricao", "categoria", "data", "tipo", "valor"]].copy()
        historico["valor"] = historico["valor"].apply(moeda)
        historico.columns = ["Descrição", "Categoria", "Data", "Tipo", "Valor"]
        st.dataframe(historico, hide_index=True, use_container_width=True)


elif pagina == "Metas e limites":
    st.caption("PLANEJAMENTO FINANCEIRO")
    st.title("Metas e limites")
    st.caption("Acompanhe seus objetivos e mantenha seus gastos organizados.")
    esquerda, direita = st.columns(2, gap="large")
    with esquerda:
        st.subheader("Metas financeiras")
        for meta in st.session_state.metas:
            percentual = meta["atual"] / meta["objetivo"] if meta["objetivo"] > 0 else 0
            st.markdown(f"**{meta['nome']}**")
            st.progress(min(percentual, 1.0))
            st.caption(f"{percentual:.0%} concluído · Acumulado: {moeda(meta['atual'])} · Objetivo: {moeda(meta['objetivo'])}")
            st.caption(f"Prazo: {meta['prazo'].strftime('%m/%Y')}")
            st.divider()
        with st.expander("Criar nova meta"):
            with st.form("nova_meta"):
                nome = st.text_input("Nome da meta")
                objetivo = st.number_input("Valor desejado", min_value=0.01, step=100.0)
                atual = st.number_input("Valor acumulado", min_value=0.0, step=50.0)
                prazo = st.date_input("Prazo", value=date(2027, 12, 1))
                salvar_meta = st.form_submit_button("Cadastrar meta")
            if salvar_meta:
                if nome.strip():
                    st.session_state.metas.append({"nome": nome.strip(), "atual": atual, "objetivo": objetivo, "prazo": prazo})
                    st.success("Meta cadastrada!")
                    st.rerun()
                else:
                    st.error("Informe o nome da meta.")
    with direita:
        st.subheader("Limites mensais")
        st.caption("Verde: abaixo de 80% · Âmbar: de 80% até o limite · Vermelho: acima do limite")
        df = dataframe_movimentos()
        for categoria in st.session_state.categorias:
            if categoria["tipo"] != "Despesa" or categoria["limite"] <= 0:
                continue
            gasto = float(df[(df["tipo"] == "Despesa") & (df["categoria"] == categoria["nome"])]["valor"].sum()) if not df.empty else 0
            limite = categoria["limite"]
            percentual = gasto / limite if limite else 0
            st.markdown(f"**{categoria['nome']}**")
            renderizar_barra_limite(percentual)
            if gasto > limite:
                status_limite = f"Excedido em {moeda(gasto - limite)}"
            else:
                status_limite = f"Disponível: {moeda(limite - gasto)}"
            st.caption(f"Utilizado: {percentual:.0%} · Gasto: {moeda(gasto)} · Limite: {moeda(limite)} · {status_limite}")
            st.divider()


elif pagina == "Categorias":
    st.caption("ORGANIZAÇÃO FINANCEIRA")
    st.title("Categorias")
    st.caption("Organize as categorias utilizadas nos registros financeiros.")
    tabela = pd.DataFrame(st.session_state.categorias)
    tabela.columns = ["Categoria", "Tipo", "Limite mensal"]
    tabela["Limite mensal"] = tabela["Limite mensal"].apply(moeda)
    st.dataframe(tabela, hide_index=True, use_container_width=True)

    with st.expander("Cadastrar nova categoria"):
        with st.form("nova_categoria"):
            nome = st.text_input("Nome da categoria")
            tipo = st.selectbox("Tipo", ["Despesa", "Receita"])
            limite = st.number_input("Limite mensal (R$)", min_value=0.0, step=50.0) if tipo == "Despesa" else 0.0
            salvar = st.form_submit_button("Salvar categoria")
        if salvar:
            existentes = [normalizar(c["nome"]) for c in st.session_state.categorias if c["tipo"] == tipo]
            if not nome.strip():
                st.error("O nome da categoria é obrigatório.")
            elif normalizar(nome) in existentes:
                st.error("Já existe uma categoria com esse nome e tipo.")
            else:
                st.session_state.categorias.append({"nome": nome.strip(), "tipo": tipo, "limite": limite})
                st.success("Categoria cadastrada!")
                st.rerun()

    with st.expander("Editar limite de uma categoria"):
        despesas_cat = [c["nome"] for c in st.session_state.categorias if c["tipo"] == "Despesa"]
        if despesas_cat:
            selecionada = st.selectbox("Categoria", despesas_cat)
            item = next(c for c in st.session_state.categorias if c["nome"] == selecionada and c["tipo"] == "Despesa")
            novo_limite = st.number_input("Novo limite mensal", min_value=0.0, value=float(item["limite"]), step=50.0)
            if st.button("Atualizar limite"):
                item["limite"] = novo_limite
                st.success("Limite atualizado!")
                st.rerun()


elif pagina == "Instituições e Open Finance":
    st.caption("COMPARTILHAMENTO DE DADOS")
    st.title("Instituições e Open Finance")
    st.caption("Gerencie as conexões e os consentimentos de compartilhamento de dados.")
    st.info("AMBIENTE DE DEMONSTRAÇÃO — instituição fictícia e conexão simulada. Nenhum sistema bancário real é acessado.")
    conexao = st.session_state.conexao

    st.subheader("Instituição financeira")
    col1, col2 = st.columns([3, 1], vertical_alignment="center")
    with col1:
        st.markdown("### Banco Horizonte")
        st.caption("Instituição financeira fictícia · Conta corrente demonstrativa")
        st.write("Dados demonstrativos disponíveis: receitas, despesas e histórico de movimentações.")
    with col2:
        if conexao["consentimento"]:
            st.success("Conectado · simulação")
        else:
            st.warning("Sem autorização")

    if not conexao["consentimento"]:
        st.subheader("Autorizar conexão demonstrativa")
        st.write("A autorização abaixo altera apenas o estado demonstrativo da conexão.")
        with st.form("form_autorizacao_banco", clear_on_submit=True):
            confirmar = st.checkbox("Confirmo a autorização demonstrativa de compartilhamento de dados.")
            autorizar = st.form_submit_button("Autorizar conexão demonstrativa", use_container_width=True)
        if autorizar:
            if confirmar:
                conectar_banco()
                st.success("Conexão demonstrativa autorizada.")
            else:
                st.warning("Marque a confirmação antes de autorizar.")
    else:
        st.subheader("Detalhes da conexão")
        st.write(f"**Instituição:** {conexao['instituicao']}")
        st.write(f"**Conta:** {conexao['conta']}")
        st.write(f"**Status:** {conexao['status']}")
        st.write(f"**Autorização registrada em:** {conexao['data_conexao']}")
        receitas, despesas, saldo, _ = obter_resumo()
        c1, c2, c3 = st.columns(3)
        c1.metric("Receitas demonstrativas", moeda(receitas))
        c2.metric("Despesas demonstrativas", moeda(despesas))
        c3.metric("Resultado demonstrativo", moeda(saldo))
        st.caption("Os registros são fictícios e não foram importados de uma instituição financeira real.")
        st.subheader("Gerenciar consentimento")
        with st.form("form_revogacao_banco", clear_on_submit=True):
            confirmar_revogacao = st.checkbox("Confirmo que desejo revogar o consentimento demonstrativo.")
            revogar = st.form_submit_button("Revogar consentimento", use_container_width=True)
        if revogar:
            if confirmar_revogacao:
                revogar_conexao()
                st.success("Consentimento demonstrativo revogado.")
            else:
                st.warning("Marque a confirmação antes de revogar.")


elif pagina == "Assistente Plena":
    st.caption("ASSISTENTE FINANCEIRO")
    st.title("Assistente Plena")
    st.caption("Consulte informações registradas sobre suas movimentações, gastos e metas.")
    if not st.session_state.chat:
        st.session_state.chat.append({"role": "assistant", "content": "Olá! Sou a Plena, sua assistente financeira. Posso ajudar a consultar seus gastos, receitas, categorias e metas. O que gostaria de saber?"})
    for mensagem in st.session_state.chat:
        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])
    pergunta = st.chat_input("Digite sua pergunta financeira...")
    if pergunta:
        st.session_state.chat.append({"role": "user", "content": pergunta})
        st.session_state.chat.append({"role": "assistant", "content": responder(pergunta)})
        st.rerun()
    st.write("**Sugestões para começar**")
    sugestoes = ["Quanto gastei este mês?", "Onde estou gastando mais?", "Quanto gastei com alimentação?", "Como está minha meta?", "Quanto tenho de saldo?", "Como posso economizar?"]
    colunas = st.columns(3)
    for i, sugestao in enumerate(sugestoes):
        with colunas[i % 3]:
            if st.button(sugestao, key=f"sugestao_{i}", use_container_width=True):
                st.session_state.chat.append({"role": "user", "content": sugestao})
                st.session_state.chat.append({"role": "assistant", "content": responder(sugestao)})
                st.rerun()
    if st.button("Limpar conversa"):
        st.session_state.chat = []
        st.rerun()


elif pagina == "Sugestões de economia":
    st.caption("PLANEJAMENTO E ECONOMIA")
    st.title("Sugestões de economia")
    st.caption("Recomendações demonstrativas baseadas nas movimentações registradas.")
    df = dataframe_movimentos()
    despesas_df = df[df["tipo"] == "Despesa"] if not df.empty else pd.DataFrame()
    if despesas_df.empty:
        st.info("Ainda não existem dados suficientes para gerar sugestões. Continue registrando suas movimentações.")
    else:
        categorias = despesas_df.groupby("categoria")["valor"].sum().sort_values(ascending=False)
        maior = categorias.idxmax()
        valor_maior = float(categorias.max())
        st.subheader("Maior categoria de despesas")
        st.metric(maior, moeda(valor_maior))
        st.write(f"A categoria **{maior}** representa seu maior volume de despesas nos registros disponíveis.")
        st.write("Uma possibilidade é definir um limite mensal para essa categoria e acompanhar seus gastos semanalmente.")
        st.divider()
        st.subheader("Acompanhamento dos limites")
        encontrou = False
        for categoria in st.session_state.categorias:
            if categoria["tipo"] != "Despesa" or categoria["limite"] <= 0:
                continue
            gasto = float(despesas_df[despesas_df["categoria"] == categoria["nome"]]["valor"].sum())
            limite = categoria["limite"]
            percentual = gasto / limite if limite > 0 else 0
            st.write(f"**{categoria['nome']}** — {percentual:.0%} do limite utilizado")
            renderizar_barra_limite(percentual)
            if percentual > 1.0:
                encontrou = True
                st.error(f"Limite de {categoria['nome']} excedido em {moeda(gasto - limite)}.")
            elif percentual >= 0.8:
                encontrou = True
                st.warning(f"Seus gastos em {categoria['nome']} estão próximos do limite mensal ({percentual:.0%}).")
        if not encontrou:
            st.success("Nenhuma categoria atingiu 80% do limite nos dados disponíveis.")


st.divider()
st.caption("PLENA · INTELIGÊNCIA PARA SUA VIDA FINANCEIRA · Protótipo acadêmico · Dados demonstrativos")
