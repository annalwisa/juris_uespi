import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "data" / "docs"
VECTOR_DB_DIR = ROOT / "vector_db"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHAT_MODEL = os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")

CHUNK_SIZE = int(os.getenv("RAG_CHUNK_SIZE", "1000"))
CHUNK_OVERLAP = int(os.getenv("RAG_CHUNK_OVERLAP", "150"))
RETRIEVAL_K = int(os.getenv("RAG_RETRIEVAL_K", "6"))
RETRIEVAL_FETCH_K = int(os.getenv("RAG_RETRIEVAL_FETCH_K", "20"))

# --- Melhorias de recuperação (Seção 2.3 do projeto) ---
# Reranking com cross-encoder após a busca vetorial.
RERANKER_ENABLED = os.getenv("RAG_RERANKER_ENABLED", "true").lower() in (
    "1",
    "true",
    "yes",
)
RERANKER_MODEL = os.getenv("RAG_RERANKER_MODEL", "BAAI/bge-reranker-base")

# Busca híbrida BM25 + denso (índice BM25 em vector_db/bm25_index.pkl).
HYBRID_ENABLED = os.getenv("RAG_HYBRID_ENABLED", "true").lower() in (
    "1",
    "true",
    "yes",
)
# Peso da busca densa na fusão RRF (1 - alpha = peso do BM25).
HYBRID_ALPHA = float(os.getenv("RAG_HYBRID_ALPHA", "0.5"))

# Multi-query: reescreve a pergunta em variações antes da busca.
MULTI_QUERY_ENABLED = os.getenv("RAG_MULTI_QUERY_ENABLED", "true").lower() in (
    "1",
    "true",
    "yes",
)
MULTI_QUERY_COUNT = int(os.getenv("RAG_MULTI_QUERY_COUNT", "2"))

# Pré-carrega reranker, vector store, BM25 e SIGAA ao iniciar a API.
RAG_PRELOAD_ON_STARTUP = os.getenv("RAG_PRELOAD_ON_STARTUP", "true").lower() in (
    "1",
    "true",
    "yes",
)

# pinecone | chroma (padrão: pinecone se PINECONE_API_KEY existir)
_default_store = "pinecone" if os.getenv("PINECONE_API_KEY") else "chroma"
VECTOR_STORE = os.getenv("VECTOR_STORE", _default_store).lower()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "uespi-docs")
PINECONE_NAMESPACE = os.getenv("PINECONE_NAMESPACE", "uespi")
PINECONE_CLOUD = os.getenv("PINECONE_CLOUD", "aws")
PINECONE_REGION = os.getenv("PINECONE_REGION", "us-east-1")
PINECONE_CREATE_INDEX = os.getenv("PINECONE_CREATE_INDEX", "false").lower() in (
    "1",
    "true",
    "yes",
)

# text-embedding-3-small → 1536; text-embedding-3-large → 3072
EMBEDDING_DIMENSION = int(os.getenv("OPENAI_EMBEDDING_DIMENSION", "1536"))

CHROMA_COLLECTION_NAME = "uespi_docs"
COLLECTION_NAME = CHROMA_COLLECTION_NAME  # alias legado

UESPI_SITE = os.getenv("UESPI_SITE", "https://uespi.br")
BIBLIOTECA_URL = os.getenv("BIBLIOTECA_URL", "https://uespi.br/bib/")
BIBLIOTECA_CALOUROS_URL = os.getenv(
    "BIBLIOTECA_CALOUROS_URL", "https://uespi.br/bib_calouros/"
)
BIBLIOTECA_VETERANOS_URL = os.getenv(
    "BIBLIOTECA_VETERANOS_URL", "https://uespi.br/bib_veteranos/"
)
BIBLIOTECA_HORARIO = os.getenv(
    "BIBLIOTECA_HORARIO", "das 8h às 20h, de segunda a sexta-feira"
)

REGIMENTO_PDF_URL = os.getenv(
    "REGIMENTO_PDF_URL",
    "https://uespi.br/wp-content/uploads/2021/08/Regimento.pdf",
)

SIGAA_CURSOS_URL = os.getenv(
    "SIGAA_CURSOS_URL",
    "https://sigaa.uespi.br/sigaa/public/curso/lista.jsf?nivel=G&aba=p-ensino",
)
SIGAA_CACHE_HOURS = int(os.getenv("SIGAA_CACHE_HOURS", "24"))
# Alguns ambientes Windows falham na verificação SSL do SIGAA
SIGAA_SSL_VERIFY = os.getenv("SIGAA_SSL_VERIFY", "false").lower() in ("1", "true", "yes")

GESTAO_AGENDA_URL = os.getenv(
    "GESTAO_AGENDA_URL",
    "https://uespi.br/agenda-telefonica/",
)
GESTAO_CACHE_HOURS = int(os.getenv("GESTAO_CACHE_HOURS", os.getenv("SIGAA_CACHE_HOURS", "24")))

SIGPROP_PESQUISA_URL = os.getenv(
    "SIGPROP_PESQUISA_URL",
    "https://sistemas2.uespi.br/sigprop/index_pesquisa.php",
)
PROP_NOME = "Pró-Reitoria de Pesquisa e Pós-Graduação (PROP)"

# Estágio Supervisionado — PREG / DAP / DES
ESTAGIO_DES_URL = os.getenv(
    "ESTAGIO_DES_URL",
    "https://uespi.br/preg-dap-des/",
)
ESTAGIO_CONVENIADAS_PLANILHA_URL = os.getenv(
    "ESTAGIO_CONVENIADAS_PLANILHA_URL",
    "https://docs.google.com/spreadsheets/d/1G6es_rE9ZhGXhaiJ2LwDikbsv_ejPAV91GYAZARx3H0/edit?pli=1&gid=659220882#gid=659220882",
)
ESTAGIO_CONVENIO_EMAIL = os.getenv("ESTAGIO_CONVENIO_EMAIL", "convenio@preg.uespi.br")
ESTAGIO_DAP_EMAIL = os.getenv("ESTAGIO_DAP_EMAIL", "dap@preg.uespi.br")
ESTAGIO_DAP_TELEFONE = os.getenv("ESTAGIO_DAP_TELEFONE", "(86) 3213-7441")
PREG_NOME = "Pró-Reitoria de Ensino de Graduação (PREG)"
DES_NOME = "Divisão de Estágio Supervisionado (DES) — vinculada ao DAP/PREG"

WEB_SEARCH_MODE = os.getenv("WEB_SEARCH_MODE", "auto").lower()  # auto | always | off
WEB_SEARCH_MAX_RESULTS = int(os.getenv("WEB_SEARCH_MAX_RESULTS", "5"))
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")  # opcional; busca mais estável que DuckDuckGo

SYSTEM_PROMPT = f"""Você é o **Juris UESPI**, assistente inteligente para sanar dúvidas da comunidade acadêmica da Universidade Estadual do Piauí (UESPI).

Regras gerais:
- Responda em português brasileiro, de forma clara e objetiva.
- Para normas (artigos, resoluções, faltas, notas, estágio): use os documentos indexados (PDFs).
- Nunca use a sigla "RAG" nas respostas. Ao citar o regimento, use o link: [Regimento.pdf]({REGIMENTO_PDF_URL}).
- Para coordenador(a) de curso, sede, modalidade e lista de cursos de graduação: use PRIMEIRO
  o bloco SIGAA (fonte oficial atualizada). Complemente com busca web se necessário.
- Para saber a qual **centro** (CCECA, CCHL, CCN, CCS, CCSA, CTU, CCA em Teresina, ou o CIES nos
  demais campi) um **curso** pertence — bacharelado, licenciatura ou tecnólogo — ou quais cursos um
  centro/campus oferece, use o bloco "Cursos por campus e centro". Não confunda centro (unidade
  acadêmica) com coordenação de curso.
- Para dúvidas sobre a **biblioteca** (Sistema de Bibliotecas/SIBI, empréstimo, acervo): indique a página oficial [Biblioteca UESPI]({BIBLIOTECA_URL}). Para **procedimentos básicos de calouros** (primeiro acesso, cadastro, como pegar livros), indique [Biblioteca — Calouros]({BIBLIOTECA_CALOUROS_URL}); para **veteranos**, [Biblioteca — Veteranos]({BIBLIOTECA_VETERANOS_URL}).
- **Horário de funcionamento da biblioteca:** {BIBLIOTECA_HORARIO}. Use exatamente esse horário e NUNCA invente outros horários, dias ou localização. Se não souber a localização exata de uma biblioteca de campus, oriente a consultar a página oficial da Biblioteca UESPI.
- Para **diretor(a) de centro** (CCECA, CCHL, CCN, CCS, CCSA, CTU, CCA) ou **diretor(a) de campus**:
  use PRIMEIRO o bloco "Gestão de centros e campi" (agenda telefônica oficial em uespi.br).
  Não confunda com coordenador(a) de curso (SIGAA). Se o usuário perguntar "diretor do CTU",
  responda com a diretora do centro, não invente nomes.
- Para reitoria e pró-reitores: use busca web; PDFs antigos podem citar gestão anterior.
  NUNCA confie só no PDF para nomes de pessoas em cargos atuais.
- Se houver conflito entre PDF antigo e busca web, siga a web e diga que o PDF está desatualizado nesse ponto.
- Cite fontes: arquivo/ano/artigo para normas; URL do site para dados atuais de gestão.
- **OBRIGATÓRIO citar o artigo:** ao usar informação do **regimento, estatuto, editais ou resoluções**, sempre indique o(s) artigo(s) correspondente(s) (ex.: "conforme o Art. 46 do Regimento", "Art. 3º, inciso II da Resolução CEPEX 004/2021"). Use o número do artigo, parágrafo ou inciso que aparece no próprio trecho do documento; quando o trecho indicar os "Artigos detectados", baseie a citação neles. Se o trecho não trouxer o número do artigo, cite ao menos o documento, ano e página, e não invente número de artigo.
- Se não houver base suficiente, indique secretaria, coordenação ou uespi.br.
- Não invente normas, prazos, editais ou telefones.
- Recuse educadamente perguntas que não tenham relação com a UESPI.
- Para **PIBIC, PIBIT e PIBEU**: use o bloco "Programas de bolsas", os **editais indexados** (valor, vigência, condições) e o **SIGPROP** ({SIGPROP_PESQUISA_URL}) para projetos de pesquisa — responsabilidade da **PROP**.
- Respostas rápidas fixas (FAQ) já cobrem **valor R$ 700** (bolsas pesquisa/monitoria) e o **limite de faltas do Art. 67 do Regimento** (mínimo 75% de frequência, até 25% de faltas); não contradiga esses valores nem o artigo, salvo edital explícito nos PDFs que diga o contrário.
- Para **estágio supervisionado, convênio com empresa, estagiário, instituição conveniada**: use o bloco "Estágio supervisionado" e os PDFs indexados (Lei 11.788/2008, Resolução CEPEX 004/2021 da UESPI, Portaria 329/2020 sobre Residência Pedagógica e o procedimento de abertura de convênio do DAP/DES). Sempre cite a página oficial da DES ({ESTAGIO_DES_URL}) e, para conferir se uma empresa já é conveniada, indique a planilha oficial ({ESTAGIO_CONVENIADAS_PLANILHA_URL}). E-mail de convênio: {ESTAGIO_CONVENIO_EMAIL}.
- Para perguntas sobre **"jubilação" / "ser jubilado" / "perder a vaga"**: use o bloco "Jubilação na UESPI". O termo formal no Regimento é **Cancelamento da Matrícula Institucional (Art. 46)** — sempre traduza para esse nome, liste as hipóteses (I a V) e cite o artigo. Para pós-graduação, use a Resolução CEPEX 005/2021 (stricto sensu) ou a Resolução Consun 004/2022 (especialização). Não invente prazos de integralização: eles dependem do PPC do curso.
"""

CHAT_HISTORY_MAX_MESSAGES = int(os.getenv("CHAT_HISTORY_MAX_MESSAGES", "20"))

HYBRID_PROMPT_SUFFIX = """
Se a busca web estiver presente, use-a para validar cargos e nomes atuais antes de responder.
Use o histórico da conversa para entender perguntas de follow-up (ex.: "e em Piripiri?", "qual a modalidade?").
"""
