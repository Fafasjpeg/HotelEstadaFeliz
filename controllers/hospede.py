from flask import Blueprint, render_template, redirect, url_for, session
from datetime import datetime
from models.models import Quarto, Reserva, Hospede, Fatura
from database import db

hosp_bp = Blueprint('hospede', __name__)

#  PROTEÇÃO POR PERFIL
def proteger(perfil_min):
    if 'usuario' not in session:
        return redirect(url_for('auth.login'))
    if session['usuario']['perfil_id'] < perfil_min:
        return redirect(url_for('index'))

#  DASHBOARD DO HÓSPEDE
@hosp_bp.route('/dashboard')
def dashboard_hospede():

    acesso = proteger(1)
    if acesso:
        return acesso

    hoje = datetime.today().date()

    #  BUSCA O HÓSPEDE PELO USUÁRIO LOGADO
    hospede = Hospede.query.filter_by(
        id_usuario_sistema=session['usuario']['id_usuario']
    ).first()

    #  RESERVAS DO HÓSPEDE
    reservas = Reserva.query.filter_by(id_hospede=hospede.id_hospede).all()

    #  RESERVAS ATIVAS
    reservas_ativas = Reserva.query.filter(
        Reserva.id_hospede == hospede.id_hospede,
        Reserva.status_reserva == "CONFIRMADA",
        Reserva.data_checkin <= hoje,
        Reserva.data_checkout >= hoje
    ).all()

    #  HISTÓRICO (CANCELADAS OU FINALIZADAS)
    historico = Reserva.query.filter(
        Reserva.id_hospede == hospede.id_hospede,
        Reserva.status_reserva != "CONFIRMADA"
    ).all()

    #  FATURAS DO HÓSPEDE
    faturas = db.session.query(Fatura).join(Reserva).filter(
        Reserva.id_hospede == hospede.id_hospede
    ).all()

    #  QUARTOS DISPONÍVEIS (SEM RESERVA ATIVA)
    subquery = db.session.query(Reserva.numero_quarto).filter(
        Reserva.status_reserva == "CONFIRMADA",
        Reserva.data_checkin <= hoje,
        Reserva.data_checkout >= hoje
    )

    quartos_disponiveis = Quarto.query.filter(
        Quarto.numero_quarto.notin_(subquery)
    ).all()

    return render_template(
        'hospede_dashboard.html',
        quartos=quartos_disponiveis,
        reservas_ativas=reservas_ativas,
        historico=historico,
        faturas=faturas
    )
