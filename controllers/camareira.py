from flask import Blueprint, render_template, redirect, url_for, session, flash
from database import db
from models.models import Quarto

cama_bp = Blueprint('camareira', __name__)

#  PROTEÇÃO POR PERFIL
def proteger(perfil_min):
    if 'usuario' not in session:
        return redirect(url_for('auth.login'))
    if session['usuario']['perfil_id'] < perfil_min:
        return redirect(url_for('index'))

#  DASHBOARD CAMAREIRA
@cama_bp.route('/dashboard')
def dashboard_camareira():

    acesso = proteger(2)
    if acesso:
        return acesso

    quartos = Quarto.query.all()
    return render_template('camareira_dashboard.html', quartos=quartos)

#  ALTERAR STATUS DE LIMPEZA
@cama_bp.route('/limpar/<string:numero>')
def limpar_quarto(numero):

    acesso = proteger(2)
    if acesso:
        return acesso

    quarto = Quarto.query.filter_by(numero_quarto=numero).first()

    if quarto:
        # Alterna entre LIMPO e SUJO
        if quarto.status_limpeza == "SUJO":
            quarto.status_limpeza = "LIMPO"
        else:
            quarto.status_limpeza = "SUJO"

        db.session.commit()
        flash(" Status atualizado com sucesso!")

    return redirect(url_for('camareira.dashboard_camareira'))
