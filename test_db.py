from sqlalchemy import create_engine

url = "SUA_DATABASE_URL"

engine = create_engine(url)

try:
    with engine.connect() as conn:
        print("✅ Conectado com sucesso!")
except Exception as e:
    print("❌ Erro:", e)