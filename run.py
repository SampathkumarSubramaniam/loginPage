from app import app, db, bcrypt
from app.models import User

def create_admin():
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username='admin').first():
            user = User(username='admin')
            user.set_password('admin')
            db.session.add(user)
            db.session.commit()
            print("Admin user created!")

if __name__ == '__main__':
    create_admin()
    app.run(debug=True)
