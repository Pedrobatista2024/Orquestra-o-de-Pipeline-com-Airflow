DELETE FROM gold_metricas_usuario;

INSERT INTO gold_metricas_usuario (user_id, nome_usuario, cidade, empresa, total_posts, media_palavras_titulo, primeiro_post_titulo, dt_processamento)
WITH base_calculada AS (
    SELECT 
        user_id,
        qtd_palavras_titulo,
        FIRST_VALUE(titulo) OVER (PARTITION BY user_id ORDER BY post_id ASC) as primeiro_titulo
    FROM silver_posts
)

SELECT 
    u.user_id,
    u.nome_completo AS nome_usuario,
    u.cidade,
    u.empresa,
    COUNT(p.user_id) AS total_posts,
    AVG(p.qtd_palavras_titulo) AS media_palavras_titulo,
    MAX(p.primeiro_titulo) AS primeiro_post_titulo,
    DATETIME('now', '-3 hours') AS dt_processamento
FROM silver_usuarios u
LEFT JOIN base_calculada p ON u.user_id = p.user_id
GROUP BY u.user_id, u.nome_completo, u.cidade, u.empresa;