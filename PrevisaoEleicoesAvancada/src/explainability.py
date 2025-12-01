import pandas as pd
import numpy as np

class ModelExplainer:
    def __init__(self, model, preprocessor):
        self.model = model
        self.preprocessor = preprocessor

    def explain_prediction(self, input_data, prediction):
        """
        Gera uma explicação textual para a previsão baseada na importância das features.
        Nota: Como estamos usando um VotingRegressor, a extração direta de feature_importances_ 
        é complexa. Vamos usar uma abordagem simplificada baseada nos coeficientes do BayesianRidge 
        e feature importances do GradientBoosting (que são componentes do ensemble).
        """
        
        # Acessar os estimadores internos
        gb_model = self.model.named_estimators_['gb']
        
        # Obter nomes das features após o pré-processamento
        # Isso é um pouco chato com Pipelines, vamos tentar reconstruir
        numeric_features = ['gasto_campanha', 'idade', 'populacao', 'idh', 'pib_per_capita', 'taxa_desemprego']
        # As categóricas geram muitas colunas, vamos focar nas numéricas para explicação simplificada por enquanto
        # ou tentar pegar do encoder se possível.
        
        # Para simplificar a explicação na GUI, vamos focar no impacto relativo das variáveis numéricas
        # e algumas categóricas chaves se conseguirmos mapear.
        
        feature_importances = gb_model.feature_importances_
        
        # Tentar mapear feature names do transformer
        try:
            feature_names = self.preprocessor.get_feature_names_out()
        except:
            # Fallback se a versão do scikit-learn for antiga ou der erro
            feature_names = [f"Feature {i}" for i in range(len(feature_importances))]
            
        # Criar DataFrame de importância
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': feature_importances
        }).sort_values(by='importance', ascending=False)
        
        top_features = importance_df.head(3)
        
        explanation = f"Previsão de Votos: {int(prediction[0])}\n\n"
        explanation += "Principais fatores que influenciaram esta previsão:\n"
        
        for _, row in top_features.iterrows():
            feat_name = row['feature']
            # Limpar nome da feature para ficar mais legível
            if "num__" in feat_name:
                feat_name = feat_name.replace("num__", "").replace("_", " ").title()
            elif "cat__" in feat_name:
                feat_name = feat_name.replace("cat__", "").replace("_", " ").title()
                
            explanation += f"- {feat_name} (Impacto: {row['importance']:.2f})\n"
            
        explanation += "\nAnálise Contextual:\n"
        # Adicionar lógica de negócio simples
        gasto = input_data['gasto_campanha'].values[0]
        if gasto > 100000:
            explanation += "- O alto investimento de campanha contribuiu positivamente.\n"
        elif gasto < 10000:
            explanation += "- O baixo investimento de campanha pode ter limitado o alcance.\n"
            
        if input_data['incumbente'].values[0]:
            explanation += "- Ser incumbente (já eleito) historicamente aumenta as chances.\n"
            
        return explanation
