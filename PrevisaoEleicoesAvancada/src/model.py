import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor, VotingRegressor
from sklearn.linear_model import BayesianRidge
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib
import os

class ElectionModel:
    def __init__(self, preprocessor):
        self.preprocessor = preprocessor
        self.model = None
        self.metrics = {}

    def build_model(self):
        """
        Constrói um modelo de Ensemble combinando Gradient Boosting, Random Forest e Bayesian Ridge.
        """
        gb = GradientBoostingRegressor(n_estimators=200, learning_rate=0.05, max_depth=4, random_state=42)
        rf = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
        br = BayesianRidge()

        # Ensemble
        self.model = VotingRegressor(estimators=[
            ('gb', gb),
            ('rf', rf),
            ('br', br)
        ])

    def train(self, X_train, y_train):
        print("Treinando modelo...")
        # Aplicar pré-processamento
        X_train_processed = self.preprocessor.transform(X_train)
        self.model.fit(X_train_processed, y_train)
        print("Treinamento concluído.")

    def evaluate(self, X_test, y_test):
        print("Avaliando modelo...")
        X_test_processed = self.preprocessor.transform(X_test)
        y_pred = self.model.predict(X_test_processed)
        
        self.metrics['R2'] = r2_score(y_test, y_pred)
        self.metrics['MAE'] = mean_absolute_error(y_test, y_pred)
        self.metrics['RMSE'] = np.sqrt(mean_squared_error(y_test, y_pred))
        
        print(f"Métricas: {self.metrics}")
        return self.metrics, y_pred

    def predict(self, input_data):
        """
        Faz previsões para novos dados.
        input_data: DataFrame com as mesmas colunas de X.
        """
        processed_data = self.preprocessor.transform(input_data)
        return self.model.predict(processed_data)

    def save(self, path="data/model.joblib"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump({'model': self.model, 'preprocessor': self.preprocessor, 'metrics': self.metrics}, path)
        print(f"Modelo salvo em {path}")

    def load(self, path="data/model.joblib"):
        if os.path.exists(path):
            data = joblib.load(path)
            self.model = data['model']
            self.preprocessor = data['preprocessor']
            self.metrics = data.get('metrics', {})
            print(f"Modelo carregado de {path}")
        else:
            print("Modelo não encontrado.")
            return False
        return True
