SELECT 
    CASE 
        WHEN (SELECT COUNT(*) FROM raw_usuarios) != (SELECT COUNT(*) FROM silver_usuarios) 
        THEN (SELECT 'ERRO_VOLUMETRIA_USUARIOS' LIMIT 1) / 0 
    END AS status;