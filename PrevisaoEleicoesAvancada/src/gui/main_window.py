import customtkinter as ctk
from src.gui.charts import ChartManager
from src.database import DatabaseManager
from src.model import ElectionModel
from src.preprocessing import DataPreprocessor
from src.explainability import ModelExplainer
import pandas as pd
import threading

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema Avançado de Previsão Eleitoral")
        self.geometry("1200x800")

        # Inicializar componentes lógicos
        self.db = DatabaseManager()
        self.preprocessor = DataPreprocessor(self.db)
        self.model = ElectionModel(self.preprocessor)
        self.chart_manager = ChartManager()
        
        # Carregar modelo
        if not self.model.load():
            print("Modelo não encontrado, treinando novo modelo...")
            # Em produção, isso deveria ser assíncrono ou mostrar loading
            self._train_new_model()
            
        self.explainer = ModelExplainer(self.model.model, self.preprocessor.preprocessor)

        # Layout Principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._create_sidebar()
        self._create_main_area()

    def _train_new_model(self):
        X_train, X_test, y_train, y_test, pipeline = self.preprocessor.get_train_test_data()
        self.model.preprocessor = pipeline # Atualizar pipeline ajustado
        self.model.build_model()
        self.model.train(X_train, y_train)
        self.model.evaluate(X_test, y_test)
        self.model.save()

    def _create_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Previsão Eleitoral", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.btn_dashboard = ctk.CTkButton(self.sidebar_frame, text="Dashboard", command=self.show_dashboard)
        self.btn_dashboard.grid(row=1, column=0, padx=20, pady=10)

        self.btn_predict = ctk.CTkButton(self.sidebar_frame, text="Nova Previsão", command=self.show_prediction_view)
        self.btn_predict.grid(row=2, column=0, padx=20, pady=10)

        self.btn_analysis = ctk.CTkButton(self.sidebar_frame, text="Análise de Dados", command=self.show_analysis_view)
        self.btn_analysis.grid(row=3, column=0, padx=20, pady=10)

        # Créditos
        self.credits_label = ctk.CTkLabel(self.sidebar_frame, text="Desenvolvido por\nLuiz Tiago Wilcke", font=ctk.CTkFont(size=12, weight="bold"), text_color="gray")
        self.credits_label.grid(row=4, column=0, padx=20, pady=20, sticky="s")

    def _create_main_area(self):
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
        # Iniciar com Dashboard
        self.show_dashboard()

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_dashboard(self):
        self.clear_main_frame()
        
        title = ctk.CTkLabel(self.main_frame, text="Dashboard Geral", font=ctk.CTkFont(size=24, weight="bold"))
        title.pack(pady=10, anchor="w")

        # Métricas Rápidas
        metrics_frame = ctk.CTkFrame(self.main_frame)
        metrics_frame.pack(fill="x", pady=10)
        
        metrics = self.model.metrics
        r2 = metrics.get('R2', 0.0)
        mae = metrics.get('MAE', 0.0)
        
        ctk.CTkLabel(metrics_frame, text=f"Precisão do Modelo (R²): {r2:.2f}", font=ctk.CTkFont(size=16)).pack(side="left", padx=20, pady=20)
        ctk.CTkLabel(metrics_frame, text=f"Erro Médio Absoluto: {mae:.0f} votos", font=ctk.CTkFont(size=16)).pack(side="left", padx=20, pady=20)

        # Gráfico de Importância
        chart_frame = ctk.CTkFrame(self.main_frame)
        chart_frame.pack(fill="both", expand=True, pady=10)
        
        # Pegar feature importance do modelo (simplificado)
        try:
            gb = self.model.model.named_estimators_['gb']
            importances = gb.feature_importances_
            # Nomes fictícios para demo rápida se não conseguir extrair do pipeline fácil
            # Em produção, extrairíamos corretamente do ColumnTransformer
            top_indices = importances.argsort()[-5:][::-1]
            top_importances = importances[top_indices]
            # Placeholder names, idealmente viriam do pipeline
            feature_names = [f"Feature {i}" for i in top_indices] 
            
            chart = self.chart_manager.create_feature_importance_plot(chart_frame, feature_names, top_importances)
            chart.pack(fill="both", expand=True)
        except Exception as e:
            ctk.CTkLabel(chart_frame, text=f"Não foi possível carregar o gráfico: {e}").pack()

    def show_prediction_view(self):
        self.clear_main_frame()
        
        header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=10)

        title = ctk.CTkLabel(header_frame, text="Nova Previsão", font=ctk.CTkFont(size=24, weight="bold"))
        title.pack(side="left", anchor="w")

        btn_autofill = ctk.CTkButton(header_frame, text="Preencher Exemplo", command=self.autofill_form, fg_color="#1f538d")
        btn_autofill.pack(side="right")
        
        form_frame = ctk.CTkScrollableFrame(self.main_frame)
        form_frame.pack(fill="both", expand=True)

        # Campos do formulário
        self.inputs = {}
        
        # Definição dos campos com valores de exemplo (placeholder/default)
        self.fields_config = [
            ("Gasto de Campanha (R$)", "gasto_campanha", "number", "50000"),
            ("Idade", "idade", "number", "45"),
            ("População do Estado", "populacao", "number", "10000000"),
            ("IDH do Estado", "idh", "float", "0.755"),
            ("PIB per Capita", "pib_per_capita", "number", "35000"),
            ("Taxa de Desemprego (%)", "taxa_desemprego", "float", "8.5"),
            ("Cargo", "cargo_disputado", ["Deputado Federal", "Deputado Estadual"], "Deputado Federal"),
            ("Estado", "estado", ['SP', 'RJ', 'MG', 'RS', 'PR', 'BA', 'PE', 'CE'], "SP"),
            ("Gênero", "genero", ["M", "F"], "F"),
            ("Escolaridade", "escolaridade", ['Ensino Médio', 'Superior Completo', 'Superior Incompleto'], "Superior Completo"),
            ("Partido (Sigla)", "partido_sigla", ['PT', 'PL', 'MDB', 'PSDB', 'PSOL', 'PP', 'PDT', 'UNIÃO'], "MDB"),
            ("Espectro Partidário", "partido_espectro", ['Esquerda', 'Direita', 'Centro', 'Centro-Direita', 'Centro-Esquerda'], "Centro"),
            ("Incumbente (Já eleito?)", "incumbente", ["Sim", "Não"], "Não")
        ]

        for label_text, key, type_, example in self.fields_config:
            row = ctk.CTkFrame(form_frame, fg_color="transparent")
            row.pack(fill="x", pady=5)
            ctk.CTkLabel(row, text=label_text, width=200, anchor="w").pack(side="left")
            
            if isinstance(type_, list):
                widget = ctk.CTkComboBox(row, values=type_)
            else:
                widget = ctk.CTkEntry(row, placeholder_text=f"Ex: {example}")
            
            widget.pack(side="left", fill="x", expand=True)
            self.inputs[key] = widget

        btn_run = ctk.CTkButton(self.main_frame, text="Calcular Previsão", command=self.run_prediction, height=40, fg_color="green")
        btn_run.pack(pady=20, fill="x")

    def autofill_form(self):
        for _, key, type_, example in self.fields_config:
            widget = self.inputs[key]
            if isinstance(widget, ctk.CTkEntry):
                widget.delete(0, "end")
                widget.insert(0, example)
            elif isinstance(widget, ctk.CTkComboBox):
                widget.set(example)

    def run_prediction(self):
        # Coletar dados
        data = {}
        try:
            for key, widget in self.inputs.items():
                val = widget.get()
                if key == "incumbente":
                    data[key] = True if val == "Sim" else False
                else:
                    # Tentar converter para número se possível, mas o pipeline lida com tipos
                    # O ideal é converter aqui para garantir
                    try:
                        if "." in val:
                            data[key] = float(val)
                        else:
                            data[key] = int(val)
                    except:
                        data[key] = val # Deixar como string
            
            df_input = pd.DataFrame([data])
            
            # Prever
            prediction = self.model.predict(df_input)
            explanation = self.explainer.explain_prediction(df_input, prediction)
            
            self.show_results_window(prediction[0], explanation)
            
        except Exception as e:
            print(f"Erro na previsão: {e}")
            # Mostrar erro na UI seria melhor

    def show_results_window(self, prediction, explanation):
        window = ctk.CTkToplevel(self)
        window.title("Resultado da Previsão")
        window.geometry("600x500")
        
        ctk.CTkLabel(window, text="Votos Previstos", font=ctk.CTkFont(size=20)).pack(pady=10)
        ctk.CTkLabel(window, text=f"{int(prediction):,}", font=ctk.CTkFont(size=40, weight="bold"), text_color="#00ff00").pack(pady=10)
        
        ctk.CTkLabel(window, text="Explicação do Modelo", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(20, 10))
        
        textbox = ctk.CTkTextbox(window, width=500, height=200)
        textbox.pack(pady=10)
        textbox.insert("0.0", explanation)
        textbox.configure(state="disabled")

    def show_analysis_view(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Análise de Dados Históricos", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=10)
        
        # Carregar dados reais
        df = self.preprocessor.load_data()
        
        # Gráfico 1: Votos x Gasto
        chart1 = self.chart_manager.create_scatter_plot(
            self.main_frame, 
            x=df['gasto_campanha'], 
            y=df['votos'], 
            title="Correlação: Gasto de Campanha vs Votos",
            xlabel="Gasto (R$)",
            ylabel="Votos"
        )
        chart1.pack(fill="both", expand=True, pady=10)

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
