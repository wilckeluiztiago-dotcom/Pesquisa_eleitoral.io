import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns

class ChartManager:
    def __init__(self):
        # Configurar estilo
        plt.style.use('dark_background')
        sns.set_theme(style="darkgrid", rc={"axes.facecolor": "#2b2b2b", "figure.facecolor": "#2b2b2b", "text.color": "white"})

    def create_scatter_plot(self, parent, x, y, title="Dispersão", xlabel="X", ylabel="Y"):
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.scatterplot(x=x, y=y, ax=ax, color="#1f538d")
        ax.set_title(title, color='white')
        ax.set_xlabel(xlabel, color='white')
        ax.set_ylabel(ylabel, color='white')
        ax.tick_params(colors='white')
        
        return self._embed_figure(parent, fig)

    def create_bar_chart(self, parent, x, y, title="Barras", xlabel="X", ylabel="Y"):
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.barplot(x=x, y=y, ax=ax, palette="viridis")
        ax.set_title(title, color='white')
        ax.set_xlabel(xlabel, color='white')
        ax.set_ylabel(ylabel, color='white')
        ax.tick_params(colors='white')
        
        return self._embed_figure(parent, fig)

    def create_feature_importance_plot(self, parent, features, importance):
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.barplot(x=importance, y=features, ax=ax, palette="magma")
        ax.set_title("Importância das Variáveis", color='white')
        ax.set_xlabel("Importância Relativa", color='white')
        ax.tick_params(colors='white')
        
        return self._embed_figure(parent, fig)

    def _embed_figure(self, parent, fig):
        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        return canvas.get_tk_widget()
