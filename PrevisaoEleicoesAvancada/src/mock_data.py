import random
import numpy as np
from src.database import DatabaseManager

class MockDataGenerator:
    def __init__(self, db_manager):
        self.db = db_manager
        self.estados = ['SP', 'RJ', 'MG', 'RS', 'PR', 'BA', 'PE', 'CE']
        self.partidos = [
            {'sigla': 'PT', 'nome': 'Partido dos Trabalhadores', 'espectro': 'Esquerda'},
            {'sigla': 'PL', 'nome': 'Partido Liberal', 'espectro': 'Direita'},
            {'sigla': 'MDB', 'nome': 'Movimento Democrático Brasileiro', 'espectro': 'Centro'},
            {'sigla': 'PSDB', 'nome': 'Partido da Social Democracia Brasileira', 'espectro': 'Centro-Direita'},
            {'sigla': 'PSOL', 'nome': 'Partido Socialismo e Liberdade', 'espectro': 'Esquerda'},
            {'sigla': 'PP', 'nome': 'Progressistas', 'espectro': 'Direita'},
            {'sigla': 'PDT', 'nome': 'Partido Democrático Trabalhista', 'espectro': 'Centro-Esquerda'},
            {'sigla': 'UNIÃO', 'nome': 'União Brasil', 'espectro': 'Centro-Direita'}
        ]
        self.cargos = ['Deputado Federal', 'Deputado Estadual']

    def generate_partidos(self):
        print("Gerando partidos...")
        # Verifica se já existem partidos
        df = self.db.fetch_dataframe("SELECT * FROM partidos")
        if not df.empty:
            return
        self.db.insert_many('partidos', self.partidos)

    def generate_demographics(self):
        print("Gerando dados demográficos...")
        anos = [2018, 2022, 2026]
        dados = []
        for estado in self.estados:
            base_pop = random.randint(3000000, 45000000)
            base_idh = random.uniform(0.650, 0.850)
            for ano in anos:
                fator_crescimento = 1.0 + (random.uniform(0.005, 0.02) * (ano - 2018))
                dados.append({
                    'estado': estado,
                    'ano': ano,
                    'populacao': int(base_pop * fator_crescimento),
                    'idh': min(1.0, base_idh + (random.uniform(0.001, 0.005) * (ano - 2018))),
                    'pib_per_capita': random.uniform(20000, 50000) * fator_crescimento,
                    'taxa_desemprego': random.uniform(5.0, 15.0)
                })
        
        # Limpa dados antigos para evitar duplicatas no unique constraint se rodar varias vezes
        self.db.execute_query("DELETE FROM dados_demograficos")
        self.db.insert_many('dados_demograficos', dados)

    def generate_eleicoes(self):
        print("Gerando eleições...")
        eleicoes = [
            {'ano': 2018, 'tipo': 'Ordinaria'},
            {'ano': 2022, 'tipo': 'Ordinaria'}
        ]
        self.db.execute_query("DELETE FROM eleicoes")
        self.db.insert_many('eleicoes', eleicoes)

    def generate_candidatos_e_historico(self):
        print("Gerando candidatos e histórico...")
        # Recuperar IDs
        partidos_df = self.db.fetch_dataframe("SELECT id, sigla, espectro FROM partidos")
        eleicoes_df = self.db.fetch_dataframe("SELECT id, ano FROM eleicoes")
        
        candidatos = []
        historico = []
        
        nomes_base = ["Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves", "Pereira", "Lima", "Gomes"]
        prenomes = ["José", "Maria", "João", "Ana", "Antônio", "Francisca", "Carlos", "Adriana", "Paulo", "Juliana"]
        
        for _ in range(200): # Gerar 200 candidatos
            nome = f"{random.choice(prenomes)} {random.choice(nomes_base)}"
            partido = partidos_df.sample(1).iloc[0]
            estado = random.choice(self.estados)
            cargo = random.choice(self.cargos)
            incumbente = random.choice([True, False])
            
            candidato_data = {
                'nome': nome,
                'partido_id': int(partido['id']),
                'cargo_disputado': cargo,
                'estado': estado,
                'idade': random.randint(25, 75),
                'genero': random.choice(['M', 'F']),
                'escolaridade': random.choice(['Ensino Médio', 'Superior Completo', 'Superior Incompleto']),
                'incumbente': incumbente
            }
            candidatos.append(candidato_data)
        
        # Inserir candidatos primeiro para pegar os IDs
        self.db.execute_query("DELETE FROM candidatos")
        self.db.insert_many('candidatos', candidatos)
        candidatos_df = self.db.fetch_dataframe("SELECT id, partido_id, incumbente FROM candidatos")
        
        # Gerar histórico para cada eleição
        for _, eleicao in eleicoes_df.iterrows():
            for _, cand in candidatos_df.iterrows():
                # Lógica simplificada de votos
                base_votos = random.randint(1000, 50000)
                if cand['incumbente']:
                    base_votos *= random.uniform(1.5, 3.0)
                
                # Gasto de campanha correlacionado com votos
                gasto = base_votos * random.uniform(5, 20) 
                
                eleito = False
                if base_votos > 20000: # Limiar arbitrário
                    eleito = True
                
                historico.append({
                    'candidato_id': int(cand['id']),
                    'eleicao_id': int(eleicao['id']),
                    'votos': int(base_votos),
                    'eleito': eleito,
                    'gasto_campanha': gasto
                })
        
        self.db.execute_query("DELETE FROM resultados_historicos")
        self.db.insert_many('resultados_historicos', historico)

    def run(self):
        self.generate_partidos()
        self.generate_demographics()
        self.generate_eleicoes()
        self.generate_candidatos_e_historico()
        print("Geração de dados concluída!")

if __name__ == "__main__":
    db = DatabaseManager()
    gen = MockDataGenerator(db)
    gen.run()
