from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from database import db
from models.models import Reserva, Servico, Quarto, TipoQuarto

admin_bp = Blueprint('admin', __name__)

#  PROTEÇÃO POR NÍVEL DE PERFIL
def proteger(perfil_min):
    if 'usuario' not in session:
        return redirect(url_for('auth.login'))
    if session['usuario']['perfil_id'] < perfil_min:
        return redirect(url_for('index'))

#  DASHBOARD ADMIN
@admin_bp.route('/dashboard')
def dashboard_admin():

    acesso = proteger(4)
    if acesso:
        return acesso

    #  RELATÓRIO FINANCEIRO (SOMA DAS RESERVAS CONFIRMADAS)
    total = db.session.query(db.func.sum(Reserva.valor_total)).scalar()
    financeiro = total if total else 0

    #  LISTAR TODAS AS RESERVAS
    reservas = Reserva.query.all()

    return render_template(
        'admin_dashboard.html',
        financeiro=financeiro,
        reservas=reservas
    )

#  CADASTRO DE SERVIÇO
@admin_bp.route('/cadastro-servico', methods=['GET', 'POST'])
def cadastro_servico():

    acesso = proteger(4)
    if acesso:
        return acesso

    if request.method == 'POST':
        nome = request.form.get('nome')
        preco = request.form.get('preco')

        novo = Servico(nome_servico=nome, preco=preco)
        db.session.add(novo)
        db.session.commit()

        flash(" Serviço cadastrado com sucesso!")
        return redirect(url_for('admin.cadastro_servico'))

    return render_template('cadastro_servico.html')

#  CADASTRO DE QUARTO
@admin_bp.route('/cadastro-quarto', methods=['GET', 'POST'])
def cadastro_quarto():

    acesso = proteger(4)
    if acesso:
        return acesso

    tipos = TipoQuarto.query.all()

    if request.method == 'POST':
        numero = request.form.get('numero')
        tipo = request.form.get('tipo')
        status = request.form.get('status')
        localizacao = request.form.get('localizacao')

        novo = Quarto(
            numero_quarto=numero,
            id_tipo=tipo,
            status_limpeza=status,
            localizacao=localizacao
        )

        db.session.add(novo)
        db.session.commit()

        flash(" Quarto cadastrado com sucesso!")
        return redirect(url_for('admin.cadastro_quarto'))

    return render_template('cadastro_quarto.html', tipos=tipos)
