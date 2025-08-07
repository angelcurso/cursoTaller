#inicializar el servidor
#inicializar
#l

from flask import Flask
from .models import db, Usuario
import os
from .routes.main_routes import main_bp    # importamos nuestra variable
from .routes.vacante_routes import vacante_bp

def create_app():               # FUNCION PARA PODER ACCEDER A LOS ARCHIVOS
    app = Flask(__name__)

    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, '..', 'base_vacantes.db') 
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)        

    with app.app_context():
        db.create_all()
        if not Usuario.query.filter_by(username='admin').first(): # CONSULTA SI YA EXISTE EL ALUMNO, EN CASO CONTRARIO LO AGREGA
            admin = Usuario(
                username='admin',
                email='admin@mycompany.com',
                password = 'admin123',
                estatus = 'Activo'
            )
            db.session.add(admin)
            db.session.commit()
    app.register_blueprint(main_bp)        
    
    return app                  # es para que nos devuelva algo la funcion