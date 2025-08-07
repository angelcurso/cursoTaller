from flask import Blueprint, render_template, session, redirect, url_for, flash
from..models import Usuario, Vacante

main_bp = Blueprint('main', __name__)     # para traer nuestras rutas

@main_bp.route('/')             # la arroba es un decoradpor de una funcion para tener nuestras rutas
def index():
    vacantes = Vacante.query.order_by(Vacante.fecha_publicacion.desc()).limit(3).all()  #en la vacante guardamos una query, esta query va estar ordenado por la vacante en la fecha publicada, recuperamos todos los registrod de la bd, pero aqui solo 3 recuperamos con .all

    return render_template('index.html', vacante=vacantes)

@main_bp.route('/acerca') 
def acerca():
    return render_template('acerca.html')