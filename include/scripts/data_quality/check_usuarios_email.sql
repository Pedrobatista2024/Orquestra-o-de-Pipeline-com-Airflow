SELECT 
    CASE 
        WHEN COUNT(*) > 0 
        THEN (SELECT 'ERRO_EMAILS_INVALIDOS' LIMIT 1) / 0 
    END AS status
FROM silver_usuarios
WHERE email IS NULL OR email NOT LIKE '%@%';