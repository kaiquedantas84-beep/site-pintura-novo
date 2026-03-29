from app import app, db
from models import User
from dotenv import load_dotenv

load_dotenv()

with app.app_context():
    try:
        db.create_all()
        user = User.query.filter_by(username='admin').first()
        if not user:
            new_user = User(username='admin', password='123')
            db.session.add(new_user)
            db.session.commit()
            print("\n✅ SUCESSO: Banco criado e usuário 'admin' cadastrado!")
        else:
            print("\n✅ TUDO PRONTO: O banco e o usuário já existem.")
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
