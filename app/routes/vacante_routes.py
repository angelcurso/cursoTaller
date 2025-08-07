from flask import Blueprint, render_template, request, redirect, url_for, session
from ..models import Vacante
from datetime import datetime

vacante_bp = Blueprint('vacante', __name__)         # para indentificar el archivo de bajo

@vacante_bp.route('/detalle/<int:id>')              # esto es www.sitio.com/detalle/3
def detalle(id):                                    # lo recibe de la web, la linea de arriba o web de arriba
    vacante = Vacante.query.get_or_404(id)          # obteniendo el ID de la vacante
    return render_template('detalle.html', vacante=vacante)     # se retorna a vita
