# 🤖 RPA Portfolio — Automação de Aprovações em ERP

> Versão didática e sanitizada de um robô de RPA real, desenvolvido para automatizar um fluxo repetitivo de aprovações em um ERP corporativo (Totvs Datasul). Nomes de empresa, credenciais, caminhos internos e capturas de tela do sistema foram removidos ou generalizados — a **arquitetura e a lógica do robô são fiéis ao projeto original**.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)

---

## 📌 O problema

Antes da automação, a rotina exigia:

| Antes (manual) | Detalhe |
|---|---|
| ⏱️ Tempo por execução | 40 a 60 minutos |
| 🔁 Frequência ideal | 2x ao dia |
| 🖥️ Telas no ERP | 6 telas (uma delas um portal web externo) |
| 👤 Dependência | Disponibilidade do colaborador |

Era um processo 100% manual, repetitivo e sujeito a erro humano — exatamente o tipo de tarefa que RPA resolve bem.

## ✅ A solução

Um robô em **Python + PyAutoGUI** que:

- Localiza elementos na tela por reconhecimento de imagem (template matching)
- Executa o fluxo de aprovação nas telas do ERP de forma sequencial e autônoma
- **Mantém fora da automação** a única etapa que exige julgamento humano (uma tela que pode apresentar erros específicos e exige análise individual) — RPA bem feito automatiza o que é determinístico e preserva intervenção humana onde ela agrega valor
- Tem tratamento de exceção para quando um elemento esperado não é encontrado na tela (em vez de quebrar o script, segue um caminho alternativo: tenta um botão de fallback e, se necessário, encerra a etapa com segurança)
- Orquestra múltiplos robôs em sequência (encadeamento de scripts via `subprocess`), simulando uma esteira de automações

Como complemento, o repositório também traz um exemplo de **automação web** com Selenium/Playwright, para fluxos baseados em navegador (login, extração de dados, verificação de status em portais).

## 📊 Resultado real do projeto que inspirou este portfólio

| Métrica | Antes | Depois (RPA) | Ganho |
|---|---|---|---|
| Horas/mês na rotina | ~36,7h | ~3,7h | **~33h/mês economizadas** |
| Horas/ano na rotina | ~440h | ~44h | **~396h/ano economizadas** |
| Redução de tempo operacional | — | — | **~90%** |

*(Estimativa baseada em 50 min médios por execução, 2x/dia, 22 dias úteis/mês. A etapa de exceção continua sendo tratada manualmente, por isso o tempo "depois" não é zero.)*

## 🧱 Arquitetura

```
┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐  ┌──────────────┐
│ Tela 1 │→ │ Tela 2 │→ │ Tela 3 │→ │ Tela 4 │→ │ Tela 5 │→ │ Portal Web   │
└────────┘  └────────┘  └────────┘  └────────┘  └────────┘  └──────────────┘
      automatizadas pelo robô (PyAutoGUI) — sem intervenção humana

┌──────────────────────────────────────────┐
│ Tela de exceção (erros específicos)      │  ← mantida manual, fora do robô
│ exige análise e decisão humana individual│
└──────────────────────────────────────────┘

main.py
  └─ executa robo_aprovacao_erp.py
        └─ ao finalizar (ou em caso de exceção), aciona o próximo robô da esteira
```

## 📁 Estrutura do repositório

```
rpa-portfolio/
├── src/
│   ├── main.py                     # orquestrador: dispara os robôs em sequência
│   ├── robo_aprovacao_erp.py       # robô principal (PyAutoGUI) - versão sanitizada
│   ├── web_automation_example.py   # exemplo de automação web (Selenium/Playwright)
│   └── utils/
│       └── image_finder.py         # wrapper seguro para localizar imagens na tela
├── assets/
│   └── imagens/                    # pasta onde ficam os prints de referência (não incluídos)
├── docs/
│   └── resultados.md               # detalhamento dos cálculos de ganho de horas
├── .env.example
├── requirements.txt
├── LICENSE
└── README.md
```

## ⚙️ Tecnologias

- **Python 3** — linguagem principal dos robôs
- **PyAutoGUI** — automação desktop por reconhecimento de imagem
- **Selenium / Playwright** — automação de fluxos web
- **python-dotenv** — variáveis de ambiente e credenciais fora do código
- **openpyxl** — leitura/escrita de planilhas quando o fluxo precisa exportar dados

## ▶️ Como executar (modo demonstração)

> Este repositório é uma **referência de arquitetura e código**, não um robô plug-and-play — por confidencialidade, os prints de tela do ERP original não estão inclusos. Para rodar de verdade, você precisaria capturar os próprios prints da sua aplicação e salvar em `assets/imagens/`.

```bash
# 1. Clonar o repositório
git clone https://github.com/DOUG787/rpa-portfolio.git
cd rpa-portfolio

# 2. Criar e ativar um ambiente virtual (opcional, recomendado)
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Configurar variáveis de ambiente
cp .env.example .env
# edite o .env com suas credenciais

# 5. Executar o orquestrador
python src/main.py
```

## 🔒 Nota sobre confidencialidade

Este projeto é **inspirado em uma automação real**, implantada em ambiente corporativo. Para publicação como portfólio, foram removidos: nome da empresa, caminhos de rede internos, credenciais, nomes de telas/rotinas específicas do ERP e capturas de tela da interface. A lógica de automação, o tratamento de erros e os resultados de ganho de horas são representativos do projeto original.

## ✉️ Autor

**Douglas Henrique Filho**
- 💼 [LinkedIn](https://www.linkedin.com/in/douglas-henrique-filho-287a89214/)
- 🐙 [GitHub](https://github.com/DOUG787)
