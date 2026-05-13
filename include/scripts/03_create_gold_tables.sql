CREATE TABLE IF NOT EXISTS gold_metricas_usuario (
    user_id INTEGER PRIMARY KEY,
    nome_usuario TEXT,
    cidade TEXT,
    empresa TEXT,
    total_posts INTEGER,
    media_palavras_titulo FLOAT,
    primeiro_post_titulo TEXT,
    dt_processamento DATE [cite: 196]
);