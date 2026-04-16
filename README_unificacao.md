# 📊 Unificação de Planilha

Script Python que lê uma planilha com dados de funcionários em formato bruto (texto não estruturado), extrai campos específicos usando **expressões regulares** e gera um novo arquivo Excel limpo e organizado.

---

## 📋 Sobre o Projeto

Muitas planilhas exportadas de sistemas legados ou ERPs armazenam múltiplas informações em uma única célula de texto, como:

```
123456 *João da Silva* *Analista* *12x36* 15/03/2019
```

Este script automatiza o processo de leitura e separação desses dados, transformando linhas brutas em uma planilha estruturada com colunas bem definidas, pronta para uso em relatórios, análises ou importações.

---

## 🧰 Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Pandas | Leitura e manipulação de planilhas Excel |
| Re (Regex) | Extração de campos do texto bruto |
| OpenPyXL | Geração do arquivo `.xlsx` de saída |

---

## ⚙️ Pré-requisitos

- Python 3.8+
- pip

---

## 📦 Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/KevenDebug/Unifica-o-de-Planilha.git
   cd Unifica-o-de-Planilha
   ```

2. **Instale as dependências:**
   ```bash
   pip install pandas openpyxl
   ```

---

## 🔧 Configuração

O script lê o arquivo `jojo.xlsx` por padrão. Para usar com outra planilha, altere o nome do arquivo na linha de leitura:

```python
# Altere o nome do arquivo de entrada aqui
cliente_df = pd.read_excel("seu_arquivo.xlsx", header=None)
```

E o nome do arquivo de saída aqui:

```python
# Altere o nome do arquivo de saída aqui
novo_df.to_excel("planilha_saida.xlsx", index=False)
```

---

## ▶️ Como Executar

```bash
python Unifica.py
```

Ao final da execução, será gerado o arquivo `planilha_exemplo.xlsx` com os dados estruturados.

---

## 🔄 Como Funciona

O script aplica expressões regulares em cada linha da planilha de entrada para extrair 5 campos:

| Campo | Padrão de Extração |
|---|---|
| **Matrícula** | 6 dígitos no início da linha (`^\d{6}`) |
| **Nome** | Primeiro valor entre asteriscos (`*Nome*`) |
| **Função** | Segundo valor entre asteriscos (`*Função*`) |
| **Escala** | Terceiro valor entre asteriscos (`*Escala*`) |
| **Data de Admissão** | Último padrão `dd/mm/aaaa` encontrado |

### Exemplo de transformação

**Entrada (célula bruta):**
```
123456 *João da Silva* *Analista de TI* *12x36* 15/03/2019
```

**Saída (planilha estruturada):**

| Matricula | Nome | Funcao | Escala | Data_Admissao |
|---|---|---|---|---|
| 123456 | João da Silva | Analista de TI | 12x36 | 15/03/2019 |

---

## 📁 Estrutura do Projeto

```
Unifica-o-de-Planilha/
│
├── Unifica.py               # Script principal
├── jojo.xlsx                # Planilha de entrada (dados brutos)
├── Base.xlsx                # Planilha base de referência
├── Funcionarios.xlsx        # Dados de funcionários
├── planilha_separada.xlsx   # Exemplo de planilha separada
└── README.md
```

> ⚠️ O arquivo `planilha_exemplo.xlsx` é gerado automaticamente na execução e não está versionado.

---

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir uma *issue* ou enviar um *pull request*.

---

## 👤 Autor

Desenvolvido por [KevenDebug](https://github.com/KevenDebug)
