import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

class DataPreprocessor:
    def __init__(self, db_manager):
        self.db = db_manager
        self.preprocessor = None

    def load_data(self):
        """
        Carrega e une os dados das tabelas para formar o dataset de treino.
        """
        query = """
        SELECT 
            rh.votos, rh.eleito, rh.gasto_campanha,
            c.nome, c.cargo_disputado, c.estado, c.idade, c.genero, c.escolaridade, c.incumbente,
            p.sigla as partido_sigla, p.espectro as partido_espectro,
            dd.populacao, dd.idh, dd.pib_per_capita, dd.taxa_desemprego,
            e.ano as ano_eleicao
        FROM resultados_historicos rh
        JOIN candidatos c ON rh.candidato_id = c.id
        JOIN eleicoes e ON rh.eleicao_id = e.id
        JOIN partidos p ON c.partido_id = p.id
        LEFT JOIN dados_demograficos dd ON c.estado = dd.estado AND e.ano = dd.ano
        """
        df = self.db.fetch_dataframe(query)
        return df

    def prepare_features(self, df):
        """
        Define features (X) e target (y).
        """
        # Features numéricas
        numeric_features = ['gasto_campanha', 'idade', 'populacao', 'idh', 'pib_per_capita', 'taxa_desemprego']
        
        # Features categóricas
        categorical_features = ['cargo_disputado', 'estado', 'genero', 'escolaridade', 'partido_sigla', 'partido_espectro', 'incumbente']

        X = df[numeric_features + categorical_features]
        y = df['votos']
        
        return X, y, numeric_features, categorical_features

    def build_pipeline(self, numeric_features, categorical_features):
        """
        Cria o pipeline de pré-processamento.
        """
        numeric_transformer = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler', StandardScaler())
        ])

        categorical_transformer = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
            ('onehot', OneHotEncoder(handle_unknown='ignore'))
        ])

        self.preprocessor = ColumnTransformer(
            transformers=[
                ('num', numeric_transformer, numeric_features),
                ('cat', categorical_transformer, categorical_features)
            ])
        
        return self.preprocessor

    def get_train_test_data(self):
        df = self.load_data()
        X, y, num_feats, cat_feats = self.prepare_features(df)
        
        # Split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Fit preprocessor on train data
        pipeline = self.build_pipeline(num_feats, cat_feats)
        pipeline.fit(X_train)
        
        return X_train, X_test, y_train, y_test, pipeline
