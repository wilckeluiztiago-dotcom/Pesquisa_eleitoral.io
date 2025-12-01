# 🗳️ Sistema Avançado de Previsão Eleitoral

Sistema completo de previsão de votos para **Deputados Federais e Estaduais** do Brasil, utilizando Machine Learning avançado, interface gráfica moderna e banco de dados SQLite.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Funcional-success.svg)

## 📋 Índice

- [Visão Geral](#-visão-geral)
- [Características](#-características)
- [Tecnologias](#-tecnologias)
- [Instalação](#-instalação)
- [Uso](#-uso)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Modelo de Machine Learning](#-modelo-de-machine-learning)
- [Banco de Dados](#-banco-de-dados)
- [Capturas de Tela](#-capturas-de-tela)
- [Desenvolvedor](#-desenvolvedor)

## 🎯 Visão Geral

Este sistema oferece uma plataforma completa para **previsão eleitoral** no Brasil, combinando:

- **Interface Gráfica Moderna**: Desenvolvida com CustomTkinter (tema dark)
- **Modelo Ensemble de ML**: Gradient Boosting + Random Forest + Bayesian Ridge
- **Explicabilidade**: Sistema que explica as previsões baseado em importância de features
- **Banco de Dados**: SQLite com schema completo para dados eleitorais históricos
- **Visualizações**: Gráficos interativos com Matplotlib/Seaborn

O sistema permite prever quantos votos um candidato receberá com base em diversos fatores como:
- Gastos de campanha
- Características demográficas do estado
- Histórico do candidato (incumbência)
- Partido político e espectro ideológico
- Indicadores socioeconômicos (IDH, PIB per capita, desemprego)

## ✨ Características

### Interface Gráfica (CustomTkinter)

- ✅ **Dashboard Geral**: Métricas do modelo (R², MAE) e gráficos de importância de features
- ✅ **Nova Previsão**: Formulário intuitivo para entrada de dados do candidato
- ✅ **Análise de Dados**: Visualizações de correlações históricas
- ✅ **Tema Dark**: Interface moderna e elegante
- ✅ **Preenchimento Automático**: Botão para preencher exemplo rapidamente

### Modelo de Machine Learning

- ✅ **Ensemble Learning**: Combina 3 algoritmos robustos
  - Gradient Boosting (200 estimadores)
  - Random Forest (100 estimadores)
  - Bayesian Ridge (inferência probabilística)
- ✅ **Pré-processamento Inteligente**: Pipeline automático para dados numéricos e categóricos
- ✅ **Persistência**: Modelo salvo em formato joblib
- ✅ **Métricas de Avaliação**: R², MAE, RMSE

### Explicabilidade do Modelo

- ✅ **Feature Importance**: Identifica quais fatores mais influenciam a previsão
- ✅ **Explicações Textuais**: Análise contextual das previsões
- ✅ **Transparência**: Mostra o impacto de cada variável

### Banco de Dados

- ✅ **SQLite**: Banco leve e portátil
- ✅ **Schema Completo**: Tabelas para partidos, candidatos, eleições, resultados, demografia
- ✅ **Dados Simulados**: Geração de dados de exemplo para testes

## 🛠️ Tecnologias

### Core
- **Python 3.8+**
- **CustomTkinter**: Interface gráfica moderna

### Machine Learning
- **Scikit-learn**: Modelos e pipelines
- **NumPy**: Computação numérica
- **Pandas**: Manipulação de dados

### Visualização
- **Matplotlib**: Gráficos base
- **Seaborn**: Visualizações estatísticas

### Banco de Dados
- **SQLite3**: Banco de dados relacional

### Outros
- **Pillow**: Processamento de imagens
- **Statsmodels**: Análises estatísticas
- **Joblib**: Serialização de modelos

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. **Clone ou baixe o repositório**

```bash
cd PrevisaoEleicoesAvancada
```

2. **Crie um ambiente virtual (recomendado)**

```bash
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows
```

3. **Instale as dependências**

```bash
pip install -r requirements.txt
```

As dependências incluem:
- numpy
- pandas
- scikit-learn
- matplotlib
- seaborn
- customtkinter
- statsmodels
- packaging
- pillow

## 💻 Uso

### Executar o Sistema

```bash
python3 main.py
```

Ou, se estiver usando o ambiente virtual:

```bash
.venv/bin/python main.py
```

### Fluxo de Uso

#### 1. Dashboard Inicial

Ao abrir o sistema, você verá o **Dashboard** com:
- **Precisão do Modelo (R²)**: Indica o quão bem o modelo explica os dados
- **Erro Médio Absoluto (MAE)**: Erro médio em número de votos
- **Gráfico de Importância**: Top 5 features mais importantes

#### 2. Fazer uma Previsão

1. Clique em **"Nova Previsão"** no menu lateral
2. Preencha os dados do candidato:
   - Gasto de Campanha (R$)
   - Idade
   - População do Estado
   - IDH do Estado
   - PIB per Capita
   - Taxa de Desemprego (%)
   - Cargo (Federal ou Estadual)
   - Estado (UF)
   - Gênero
   - Escolaridade
   - Partido
   - Espectro Partidário
   - Incumbente (Sim/Não)
3. Ou clique em **"Preencher Exemplo"** para dados de exemplo
4. Clique em **"Calcular Previsão"**
5. Uma janela mostrará:
   - **Votos Previstos**
   - **Explicação do Modelo**: Top 3 fatores que influenciaram
   - **Análise Contextual**: Insights baseados nos dados inseridos

#### 3. Análise de Dados Históricos

Clique em **"Análise de Dados"** para ver:
- Gráficos de correlação entre gastos e votos
- Distribuições históricas
- Padrões eleitorais

## 📁 Estrutura do Projeto

```
PrevisaoEleicoesAvancada/
├── main.py                 # Ponto de entrada da aplicação
├── train.py                # Script para treinar modelo (se necessário)
├── requirements.txt        # Dependências Python
├── .venv/                  # Ambiente virtual (criado localmente)
│
├── src/
│   ├── database.py         # Gerenciador de banco SQLite
│   ├── model.py            # Classe do modelo de ML
│   ├── preprocessing.py    # Pipeline de pré-processamento
│   ├── explainability.py   # Sistema de explicação de previsões
│   ├── mock_data.py        # Geração de dados simulados
│   ├── schema.sql          # Schema do banco de dados
│   │
│   └── gui/
│       ├── main_window.py  # Janela principal da interface
│       └── charts.py       # Gerenciador de gráficos
│
├── data/
│   ├── model.joblib        # Modelo treinado salvo
│   └── eleicoes.db         # Banco de dados SQLite
│
├── docs/                   # Documentação adicional (se houver)
└── tests/                  # Testes unitários (se houver)
```

## 🧠 Modelo de Machine Learning

### Arquitetura do Ensemble

O modelo combina três algoritmos poderosos em um **VotingRegressor**:

#### 1. Gradient Boosting Regressor
```python
n_estimators=200
learning_rate=0.05
max_depth=4
```
- **Função**: Otimização sequencial de predições
- **Vantagem**: Captura relações complexas e não-lineares

#### 2. Random Forest Regressor
```python
n_estimators=100
max_depth=10
```
- **Função**: Ensemble de árvores de decisão
- **Vantagem**: Robustez contra overfitting

#### 3. Bayesian Ridge
```python
padrão scikit-learn
```
- **Função**: Regressão com inferência probabilística
- **Vantagem**: Quantifica incerteza nas previsões

### Pipeline de Pré-processamento

```
Dados Brutos → ColumnTransformer
    ├── Numéricos (StandardScaler)
    │   ├── gasto_campanha
    │   ├── idade
    │   ├── populacao
    │   ├── idh
    │   ├── pib_per_capita
    │   └── taxa_desemprego
    │
    └── Categóricos (OneHotEncoder)
        ├── cargo_disputado
        ├── estado
        ├── genero
        ├── escolaridade
        ├── partido_sigla
        └── partido_espectro
```

### Métricas Típicas

Baseado em dados simulados realistas:
- **R² (Coeficiente de Determinação)**: ~0.75-0.85
- **MAE (Erro Médio Absoluto)**: ~15.000-25.000 votos
- **RMSE (Raiz do Erro Quadrático Médio)**: ~20.000-35.000 votos

## 🗄️ Banco de Dados

### Schema SQLite

O sistema utiliza 6 tabelas principais:

#### 1. **partidos**
- id, sigla, nome, espectro

#### 2. **candidatos**
- id, nome, partido_id, cargo_disputado, estado, idade, genero, escolaridade, incumbente

#### 3. **eleicoes**
- id, ano, tipo

#### 4. **resultados_historicos**
- id, candidato_id, eleicao_id, votos, eleito, gasto_campanha

#### 5. **dados_demograficos**
- id, estado, ano, populacao, idh, pib_per_capita, taxa_desemprego

#### 6. **pesquisas**
- id, data_pesquisa, instituto, candidato_id, intencao_votos, margem_erro

### Exemplo de Consulta

```python
from src.database import DatabaseManager

db = DatabaseManager()
resultados = db.fetch_dataframe("SELECT * FROM resultados_historicos WHERE ano = 2022")
print(resultados.head())
```

## 📊 Capturas de Tela

> **Nota**: A interface utiliza CustomTkinter com tema dark, proporcionando uma experiência visual moderna e profissional.

### Funcionalidades Visuais

1. **Dashboard**: Exibe métricas do modelo e gráfico de importância de features
2. **Formulário de Previsão**: Interface limpa com validação automática
3. **Janela de Resultados**: Mostra previsão em destaque com explicação detalhada
4. **Gráficos de Análise**: Scatter plots e visualizações estatísticas

## 🔧 Treinamento do Modelo

Para retreinar o modelo com novos dados:

```bash
python3 train.py
```

O script `train.py`:
1. Carrega dados do banco de dados ou gera dados simulados
2. Aplica pré-processamento
3. Treina o modelo ensemble
4. Avalia métricas
5. Salva em `data/model.joblib`

## 🎓 Extensões Futuras

Possíveis melhorias:

- [ ] Integração com API do TSE para dados reais
- [ ] Sistema de autenticação de usuários
- [ ] Exportação de relatórios em PDF
- [ ] Dashboard web com Streamlit ou Flask
- [ ] Análise de séries temporais (ARIMA/LSTM)
- [ ] Previsão de probabilidade de eleição (classificação)
- [ ] Integração com dados de redes sociais
- [ ] Deploy em cloud (AWS, GCP, Azure)

## 📝 Licença

Este projeto é distribuído sob a licença MIT. Sinta-se livre para usar, modificar e distribuir.

## 👨‍💻 Desenvolvedor

Desenvolvido por **Luiz Tiago Wilcke**

---

## 🙏 Agradecimentos

- **Tribunal Superior Eleitoral (TSE)** - Inspiração para estrutura de dados
- **Scikit-learn Team** - Ferramentas robustas de ML
- **CustomTkinter** - Interface gráfica moderna e elegante
- **Comunidade Python** - Bibliotecas open-source

---

**Desenvolvido com ❤️ usando Python, CustomTkinter, Scikit-learn e SQLite**
