from app.models import User

def test_password_hashing(app):
    u = User(username='testuser')
    u.set_password('secure_password')
    assert u.check_password('secure_password') is True
    assert u.check_password('wrong_password') is False
    assert u.password_hash != 'secure_password'

def test_user_creation(app):
    u = User(username='newuser')
    assert u.username == 'newuser'
