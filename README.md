# 📊 Pipeline de Análise de Vendas em Python

Projeto de automação em Python para ingestão, limpeza, análise de indicadores de vendas e exportação de relatórios para Excel.

## 🚀 Funcionalidades

- **Ingestão de dados:** leitura automatizada de base bruta em CSV (`vendas_2026_1000_registros.csv`).
- **Limpeza e tratamento:**
  - Remoção de registros duplicados.
  - Preenchimento de valores nulos na coluna `cliente` com `"Não informado"`.
  - Remoção de linhas com valores ausentes em `quantidade` ou `preco_unitario`.
  - Padronização de datas em formatos mistos (`YYYY-MM-DD` e `DD/MM/YYYY`).
  - Conversão de tipos numéricos (`int` e `float`).
- **Análise de métricas e KPIs:**
  - Cálculo de `faturamento` por venda.
  - Agrupamento por **categoria** e por **produto** com quantidade total, faturamento total e ticket médio, ordenados do maior para o menor faturamento.
  - Geração de resumo executivo (`Resumo_Geral`) com Faturamento Total, Total de Pedidos, Quantidade Total de Itens e Faturamento Médio.
- **Exportação para Excel:** geração automática do arquivo `relatorio_vendas.xlsx` (aba `Vendas`) pronto para consumo.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Pandas** (manipulação, limpeza e agregação de dados)
- **Openpyxl** (exportação para `.xlsx`)

## 📁 Estrutura do Projeto

```text
.
├── ingestao.py
├── PipelineRelátoriosVendas.ipynb
├── vendas_2026_1000_registros.csv
└── README.md
```

## ⚙️ Como Executar

1. Clone o repositório:
```bash
git clone [https://github.com/victorlssantos-dev/nome-do-repositorio.git](https://github.com/victorlssantos-dev/nome-do-repositorio.git)
cd nome-do-repositorio
```

2. Instale as dependências:
```bash
pip install pandas openpyxl
```

3. Execute o pipeline:
```bash
python ingestao.py
```

Ao final da execução, o resumo dos KPIs será exibido no terminal e o arquivo `relatorio_vendas.xlsx` será gerado na raiz do projeto.

## 👤 Autor

**Victor Lucas**  
GitHub: [@victorlssantos-dev](https://github.com/victorlssantos-dev)
