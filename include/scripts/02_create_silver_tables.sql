CREATE TABLE IF NOT EXISTS silver_usuarios (
    user_id INTEGER PRIMARY KEY,
    nome_completo TEXT,
    email TEXT,
    cidade TEXT,
    empresa TEXT,
    dominio_email TEXT,
    dt_processamento DATE [cite: 180]
);

CREATE TABLE IF NOT EXISTS silver_posts (
    post_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    titulo TEXT,
    conteudo TEXT,
    qtd_palavras_titulo INTEGER,
    dt_processamento DATE [cite: 186]
);