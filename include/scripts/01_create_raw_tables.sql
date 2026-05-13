CREATE TABLE IF NOT EXISTS raw_usuarios (
    id INTEGER PRIMARY KEY,
    name TEXT,            
    username TEXT,        
    email TEXT,           
    address_street TEXT,  
    address_city TEXT,    
    address_zipcode TEXT, 
    phone TEXT,           
    website TEXT,         
    company_name TEXT,    
    dl_load_timestamp DATETIME 
);

CREATE TABLE IF NOT EXISTS raw_posts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    title TEXT,            
    body TEXT,             
    dl_load_timestamp DATETIME 
);