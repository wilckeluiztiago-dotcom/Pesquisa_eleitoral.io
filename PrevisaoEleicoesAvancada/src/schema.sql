-- Schema para o Sistema de Previsão Eleitoral

CREATE TABLE IF NOT EXISTS partidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sigla TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    espectro TEXT -- Esquerda, Centro-Esquerda, Centro, Centro-Direita, Direita
);

CREATE TABLE IF NOT EXISTS candidatos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    partido_id INTEGER,
    cargo_disputado TEXT NOT NULL, -- Deputado Federal, Deputado Estadual
    estado TEXT NOT NULL,
    idade INTEGER,
    genero TEXT,
    escolaridade TEXT,
    incumbente BOOLEAN DEFAULT 0, -- Se já ocupa o cargo
    FOREIGN KEY (partido_id) REFERENCES partidos(id)
);

CREATE TABLE IF NOT EXISTS eleicoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ano INTEGER NOT NULL,
    tipo TEXT -- Ordinaria, Suplementar
);

CREATE TABLE IF NOT EXISTS resultados_historicos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    candidato_id INTEGER,
    eleicao_id INTEGER,
    votos INTEGER,
    eleito BOOLEAN,
    gasto_campanha REAL,
    FOREIGN KEY (candidato_id) REFERENCES candidatos(id),
    FOREIGN KEY (eleicao_id) REFERENCES eleicoes(id)
);

CREATE TABLE IF NOT EXISTS dados_demograficos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    estado TEXT NOT NULL,
    ano INTEGER NOT NULL,
    populacao INTEGER,
    idh REAL,
    pib_per_capita REAL,
    taxa_desemprego REAL,
    UNIQUE(estado, ano)
);

CREATE TABLE IF NOT EXISTS pesquisas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_pesquisa DATE,
    instituto TEXT,
    candidato_id INTEGER,
    intencao_votos REAL, -- Porcentagem
    margem_erro REAL,
    FOREIGN KEY (candidato_id) REFERENCES candidatos(id)
);
