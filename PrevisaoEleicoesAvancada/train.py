from src.database import DatabaseManager
from src.preprocessing import DataPreprocessor
from src.model import ElectionModel
import pandas as pd

def main():
    print("Iniciando pipeline de treinamento...")
    
    # 1. Inicializar Banco de Dados
    db = DatabaseManager()
    
    # 2. Pré-processamento
    preprocessor = DataPreprocessor(db)
    X_train, X_test, y_train, y_test, pipeline = preprocessor.get_train_test_data()
    
    print(f"Dados de treino: {X_train.shape}")
    print(f"Dados de teste: {X_test.shape}")
    
    # 3. Modelagem
    model = ElectionModel(pipeline)
    model.build_model()
    model.train(X_train, y_train)
    
    # 4. Avaliação
    metrics, _ = model.evaluate(X_test, y_test)
    
    # 5. Salvar Modelo
    model.save()
    
    print("Pipeline concluído com sucesso!")

if __name__ == "__main__":
    main()
