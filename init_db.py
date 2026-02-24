import os
from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

def init_db():
    app = create_app()
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if admin user already exists
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', email='admin@university.edu')
            admin.set_password('password')
            db.session.add(admin)
            db.session.commit()
            print("Admin user created: admin / password")
        else:
            print("Admin user already exists.")

        # Create dummy default.jpg if it doesn't exist
        upload_path = app.config['UPLOAD_FOLDER']
        if not os.path.exists(upload_path):
            os.makedirs(upload_path)
            
        default_img_path = os.path.join(upload_path, 'default.jpg')
        if not os.path.exists(default_img_path):
            # Create a simple placeholder image or just a blank file
            # For simplicity, we'll just check if it exists. 
            # In a real app, you'd provide a default image.
            print(f"Please place a 'default.jpg' in {upload_path}")

if __name__ == '__main__':
    init_db()
