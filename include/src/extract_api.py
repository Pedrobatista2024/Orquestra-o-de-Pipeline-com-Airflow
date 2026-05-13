import requests
import pandas as pd
from datetime import datetime, timedelta

URL_USERS = "https://jsonplaceholder.typicode.com/users"
URL_POSTS = "https://jsonplaceholder.typicode.com/posts"

def fetch_usuarios() -> list[dict]:
    try:
        response = requests.get(URL_USERS)
        response.raise_for_status() 
        return response.json()
    except Exception as e:
        print(f"Erro ao buscar usuários: {e}")
        return []

def fetch_posts() -> list[dict]:
    try:
        response = requests.get(URL_POSTS)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Erro ao buscar posts: {e}")
        return []

def flatten_usuario(usuario: dict) -> dict:
    
    return {
        "id": usuario.get("id"),
        "name": usuario.get("name"),
        "username": usuario.get("username"),
        "email": usuario.get("email"),
        "address_street": usuario.get("address", {}).get("street"),
        "address_city": usuario.get("address", {}).get("city"),
        "address_zipcode": usuario.get("address", {}).get("zipcode"),
        "phone": usuario.get("phone"),
        "website": usuario.get("website"),
        "company_name": usuario.get("company", {}).get("name")
    }

def extract_usuarios() -> pd.DataFrame:
    
    dados_brutos = fetch_usuarios()
    dados_achatados = [flatten_usuario(u) for u in dados_brutos]
    
    df = pd.DataFrame(dados_achatados)
    df["dl_load_timestamp"] = df["dl_load_timestamp"] = (datetime.now() - timedelta(hours=3)).strftime('%Y-%m-%d %H:%M:%S')
    return df

def extract_posts() -> pd.DataFrame:
    dados_brutos = fetch_posts()
    
    df = pd.DataFrame(dados_brutos)
    if "userId" in df.columns:
        df = df.rename(columns={"userId": "user_id"})
        
    df["dl_load_timestamp"] = df["dl_load_timestamp"] = (datetime.now() - timedelta(hours=3)).strftime('%Y-%m-%d %H:%M:%S')
    return df