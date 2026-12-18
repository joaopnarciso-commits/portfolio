Controle de Gastos Pessoais

Projeto desenvolvido em Python com o objetivo de praticar lógica de programação e criar uma aplicação simples para gerenciamento de despesas pessoais.

O programa funciona pelo terminal e permite registrar gastos, consultar despesas cadastradas e acompanhar os valores por categoria. Os dados são armazenados em um arquivo JSON, permitindo que as informações permaneçam salvas mesmo após o encerramento da aplicação.

Funcionalidades
Cadastro de despesas com descrição, valor e categoria.
Listagem dos gastos registrados.
Cálculo do valor total das despesas.
Consulta dos gastos separados por categoria.
Classificação dos gastos em baixo, médio e alto.
Validação de campos obrigatórios e valores positivos.
Armazenamento dos dados em arquivo JSON.
Recuperação automática dos dados ao iniciar o programa.
Tecnologias utilizadas
Python 3
Biblioteca json para armazenamento e leitura dos dados.
Biblioteca os para manipulação de caminhos e verificação de arquivos.
Conceitos aplicados

Durante o desenvolvimento, foram utilizados conceitos fundamentais de programação:

Variáveis e tipos de dados.
Listas e tuplas.
Funções e parâmetros.
Estruturas condicionais.
Laços de repetição.
Manipulação de arquivos.
Conversão e armazenamento de dados em JSON.
Organização e reutilização de código.
Estrutura do projeto
text
jubs/
├── main.py
├── README.md
└── gastos.json


O arquivo gastos.json é criado automaticamente quando os dados são salvos pela primeira vez.

Como executar

É necessário ter o Python 3 instalado no computador.

Abra o terminal na pasta do projeto.
Execute o comando:
bash
python main.py

Menu da aplicação
text
1 - cadastrar gasto
2 - listar gastos
3 - ver total
4 - ver por categoria
0 - sair

Armazenamento dos dados

Os gastos são armazenados localmente no arquivo gastos.json, utilizando o formato JSON.

Ao iniciar a aplicação, os registros anteriores são carregados automaticamente. Quando um novo gasto é cadastrado, as informações são atualizadas no arquivo.

Melhorias futuras

Algumas funcionalidades que pretendo implementar conforme avançar nos estudos:

Permitir editar e excluir gastos.
Melhorar o tratamento de entradas inválidas.
Implementar filtros por período.
Criar relatórios de despesas.
Desenvolver uma interface gráfica.

Autor: João Paulo

Estudante de Ciência da Computação — Descomplica Faculdade Digital.

Projeto desenvolvido como parte dos estudos práticos de programação em Python.