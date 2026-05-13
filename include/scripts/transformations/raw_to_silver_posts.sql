DELETE FROM silver_posts;

INSERT INTO silver_posts (post_id, user_id, titulo, conteudo, qtd_palavras_titulo, dt_processamento)
SELECT 
    id AS post_id,
    user_id,
    title AS titulo,
    SUBSTR(REPLACE(body, char(10), ' '), 1, 500) AS conteudo,
    (LENGTH(title) - LENGTH(REPLACE(title, ' ', '')) + 1) AS qtd_palavras_titulo,
    DATETIME('now', '-3 hours') AS dt_processamento
FROM raw_posts;