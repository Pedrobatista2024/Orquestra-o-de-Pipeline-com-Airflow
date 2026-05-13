SELECT 
    CASE 
        WHEN COUNT(*) > 0 
        THEN (SELECT 'ERRO_POSTS_DUPLICADOS' LIMIT 1) / 0 
    END AS status
FROM (
    SELECT post_id FROM silver_posts GROUP BY post_id HAVING COUNT(*) > 1
);