from app import create_app
from app.extensions import db, bcrypt
from app.models import User

app = create_app()

def init_database():
    with app.app_context():
        db.create_all()
        # Create default admin if not exists
        admin_email = 'shagunsharmadis@gmail.com'
        admin = User.query.filter_by(email=admin_email).first()
        if not admin:
            hashed_pw = bcrypt.generate_password_hash('admin123').decode('utf-8')
            default_admin = User(
                name='System Administrator',
                email=admin_email,
                password=hashed_pw,
                role='Admin'
            )
            db.session.add(default_admin)
            db.session.commit()
            print(f"Created default admin: {admin_email} / admin123")
        else:
            print(f"Admin {admin_email} already exists.")

if __name__ == '__main__':
    init_database()
