import pandas as pd
import re

cliente_df = pd.read_excel("jojo.xlsx", header=None)

def extrair_campos(linha):
    if pd.isna(linha):
        return pd.Series([None]*5)
    
    texto = str(linha)
        
    matricula_match = re.match(r'^(\d{6})', texto)
    matricula = matricula_match.group(1) if matricula_match else None

    aspas = re.findall(r"*(.?)", texto)
    nome = aspas[0] if len(aspas) > 0 else None
    funcao = aspas[1] if len(aspas) > 1 else None
    escala = aspas[2] if len(aspas) > 2 else None

    datas = re.findall(r'\d{2}/\d{2}/\d{4}', texto)
    data_admissao = datas[-1] if datas else None

    return pd.Series([matricula, nome, funcao, escala, data_admissao])

novo_df = cliente_df[0].apply(extrair_campos)

novo_df.columns = ['Matricula', 'Nome', 'Funcao', 'Escala', 'Data_Admissao']

novo_df.to_excel("planilha_exemplo.xlsx", index=False)
