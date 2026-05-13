🚀 Entrega de Teste Técnico - Pipeline de Dados (Airflow)
Esta entrega foca em portabilidade e facilidade de execução. Optei por uma solução alternativa de infraestrutura para garantir que você possa rodar o projeto completo imediatamente após o unzip, sem necessidade de configurações manuais de banco de dados externo ou criação de conexões na UI do Airflow.

💡 Destaques da Solução:
Plug-and-Play: Todas as conexões (sqlite_db) são injetadas automaticamente via variáveis de ambiente (.env).

Persistência Local: Utilizei SQLite com armazenamento na pasta /include, permitindo que o banco de dados seja criado e populado dinamicamente no seu sistema de arquivos local.

Data Quality (DQ): Implementei um "gatekeeper" na camada Silver. O pipeline interrompe a execução caso os dados não passem nos testes de volumetria, duplicidade ou integridade de e-mail.

Idempotência: O projeto foi desenhado para ser executado múltiplas vezes sem duplicar dados ou quebrar esquemas (limpeza automática das tabelas de destino).

🛠️ Como Executar o Projeto
Para rodar este pipeline, você precisará apenas do Docker Desktop e do Astro CLI instalados.

Extraia o conteúdo do arquivo .zip para uma pasta de sua preferência.

Abra o terminal dentro desta pasta.

Inicie o ambiente com o comando:

Bash
astro dev start
Acesse a interface do Airflow em: http://localhost:8080

Usuário: admin

Senha: admin

📂 Estrutura do Pipeline
dag_raw_extract: Extração de usuários e posts da API JSONPlaceholder.

dag_silver_transform: Limpeza, padronização e Testes de Qualidade (DQ).

dag_gold_aggregate: Geração de tabelas agregadas para consumo analítico.# Orquestra-o-de-Pipeline-com-Airflow
