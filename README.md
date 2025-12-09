# 🔐 Anonimizador de Planilhas com Streamlit e Pandas

### 📋 Sobre o Projeto

Este projeto é um Aplicativo Web interativo desenvolvido em Python utilizando as bibliotecas Streamlit e Pandas. Seu objetivo principal é fornecer uma ferramenta simples e eficiente para a anonimização de dados contidos em arquivos CSV ou Excel.

A anonimização é uma prática crucial para garantir a privacidade dos dados e o compliance com regulamentações como a LGPD (Lei Geral de Proteção de Dados), permitindo que dados sensíveis sejam utilizados em ambientes de teste, desenvolvimento ou análise sem expor informações pessoais.

<img width="3029" height="3999" alt="image" src="https://github.com/user-attachments/assets/793f6a35-150d-41e2-91cd-64990f783e51" />

### ✨ Funcionalidades
O aplicativo permite ao usuário fazer upload de um arquivo e selecionar colunas para aplicar diferentes métodos de anonimização:

HASH (SHA256): Substitui o valor original por um hash criptográfico irreversível.

MÁSCARA (Masking): Oculta a maior parte do valor, deixando apenas os primeiros caracteres visíveis (ex: 123****).

RANDOMIZAÇÃO: Gera valores aleatórios para substituir os dados originais, preservando o formato.

### 🛠️ Tecnologias Utilizadas
Python: Linguagem de programação principal.

Streamlit: Framework para criação rápida de aplicações web interativas (Dashboard).

Pandas: Manipulação e processamento de dados tabulares (leitura e escrita de CSV/Excel).

Hashlib: Módulo nativo do Python para operações de hashing (SHA256).

### 🚀 Como Executar Localmente
Siga os passos abaixo para rodar o anonimizador em sua máquina:

1. Pré-requisitos
Certifique-se de ter o Python (versão 3.6+) instalado.

2. Clonar o Repositório
git clone https://github.com/BrunoMeloSlv/anonimizar_dados
cd anonimizar_dados

3. Instalar Dependências
Crie um ambiente virtual (opcional, mas recomendado) e instale as bibliotecas necessárias:
pip install streamlit pandas openpyxl

4. Rodar o Aplicativo
Execute o Streamlit a partir do terminal:
streamlit run anonimizar.py
