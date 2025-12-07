from app.models import User
from app import db, bcrypt

def test_home_redirects_when_logged_out(client):
    response = client.get('/', follow_redirects=True)
    assert response.status_code == 200
    assert b"Login" in response.data

def test_login_page_loads(client):
    response = client.get('/login')
    assert response.status_code == 200
    assert b"Login" in response.data

def test_login_successful(client, app):
    # Setup user
    with app.app_context():
        # Hash password manualy or use set_password if instance available, but here we construct directly or usage helper
        # Let's use the Model's method which is safer if we can.
        # But here we need to insert into DB before request.
        hashed_pw = bcrypt.generate_password_hash('password').decode('utf-8')
        user = User(username='testuser', password_hash=hashed_pw)
        db.session.add(user)
        db.session.commit()

    response = client.post('/login', data={'username': 'testuser', 'password': 'password'}, follow_redirects=True)
    assert response.status_code == 200
    # Should be on dashboard
    assert b"Dashboard" in response.data

def test_login_failed(client):
    response = client.post('/login', data={'username': 'wrong', 'password': 'wrong'}, follow_redirects=True)
    assert response.status_code == 200
    # Should still be on login page and show error
    assert b"Login Unsuccessful" in response.data
    assert b"Login" in response.data

def test_logout(client, app):
    with app.app_context():
        hashed_pw = bcrypt.generate_password_hash('password').decode('utf-8')
        user = User(username='logoutuser', password_hash=hashed_pw)
        db.session.add(user)
        db.session.commit()

    # Login first
    client.post('/login', data={'username': 'logoutuser', 'password': 'password'}, follow_redirects=True)
    
    # Logout
    response = client.get('/logout', follow_redirects=True)
    assert response.status_code == 200
    assert b"Login" in response.data
