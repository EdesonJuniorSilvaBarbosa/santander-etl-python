📊 Projeto ETL com Python — Santander Dev Week
📌 Descrição

Este projeto implementa um pipeline simples de ETL (Extract, Transform, Load) utilizando Python puro.

O sistema permite cadastrar clientes via terminal, processar os dados automaticamente e gerar mensagens personalizadas armazenadas em um arquivo CSV.

⚙️ Funcionalidades
✔ Cadastro de clientes via terminal
✔ Armazenamento de dados em arquivo CSV
✔ Processamento automático (ETL)
✔ Geração de mensagens personalizadas
✔ Atualização automática do arquivo de saída
✔ Exibição das mensagens no terminal
🧠 Conceito de ETL
📥 Extract (Extração)

Leitura dos dados armazenados no arquivo clientes.csv.

🔄 Transform (Transformação)

Criação de mensagens personalizadas para cada cliente.

Exemplo:

"Olá Ana, aproveite nossas dicas exclusivas para melhorar sua vida financeira!"

📤 Load (Carga)

Gravação das mensagens geradas no arquivo mensagens.csv.

🖥️ Como executar

Execute o arquivo principal:

python etl.py
📋 Menu do sistema
===== SISTEMA ETL =====

1 - Adicionar cliente
2 - Executar ETL manualmente
3 - Exibir mensagens
4 - Sair
🔁 Fluxo de uso
✔ Adicionar cliente

O cliente é salvo automaticamente no arquivo clientes.csv.

✔ Processamento ETL

As mensagens são geradas automaticamente e salvas em mensagens.csv.

✔ Exibição

As mensagens podem ser visualizadas diretamente no terminal.

📁 Estrutura do projeto
santander-etl-python/
│
├── etl.py
├── clientes.csv
├── mensagens.csv
└── README.md
💡 Exemplo de saída
✔ Cliente adicionado com sucesso!

✔ ETL executado com sucesso!
🚀 Melhorias implementadas
Automação do processo ETL após cadastro de clientes
Persistência de dados em CSV
Sistema interativo via terminal
Atualização dinâmica dos dados
Geração de mensagens personalizadas
👨‍💻 Autor

Projeto desenvolvido como parte do bootcamp Santander Dev Week, com foco em aprendizado de ETL utilizando Python.

📌 Conclusão

Este projeto demonstra de forma prática como funciona um pipeline de dados (ETL), desde a entrada de informações até sua transformação e armazenamento estruturado.