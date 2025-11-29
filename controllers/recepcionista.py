from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from datetime import datetime
from database import db
from models.models import Reserva, Quarto, Hospede, Servico, Fatura, ItemFatura, TipoQuarto

recep_bp = Blueprint('recep', __name__)

#  PROTEÇÃO POR PERFIL
def proteger(perfil_min):
    if 'usuario' not in session:
        return redirect(url_for('auth.login'))
    if session['usuario']['perfil_id'] < perfil_min:
        return redirect(url_for('index'))

#  DASHBOARD RECEPCIONISTA
@recep_bp.route('/dashboard')
def recepcionista_dashboard():

    acesso = proteger(3)
    if acesso:
        return acesso

    hoje = datetime.today().date()

    #  TODAS AS RESERVAS
    reservas = Reserva.query.all()

    #  ATUALIZA AUTOMATICAMENTE DISPONIBILIDADE DOS QUARTOS
    quartos = Quarto.query.all()

    for quarto in quartos:
        ocupado = Reserva.query.filter(
            Reserva.numero_quarto == quarto.numero_quarto,
            Reserva.status_reserva == "CONFIRMADA",
            Reserva.data_checkin <= hoje,
            Reserva.data_checkout >= hoje
        ).first()

        quarto.disponivel = not bool(ocupado)

    return render_template(
        'recepcionista_dashboard.html',
        reservas=reservas,
        quartos=quartos,
        hoje=hoje
    )

#  CADASTRO DE RESERVA
@recep_bp.route('/cadastro-reserva', methods=['GET', 'POST'])
def cadastro_reserva():

    acesso = proteger(3)
    if acesso:
        return acesso

    quartos = Quarto.query.all()
    servicos = Servico.query.all()

    if request.method == 'POST':
        cpf = request.form.get('cpf')
        numero_quarto = request.form.get('numero_quarto')
        data_checkin = request.form.get('checkin')
        data_checkout = request.form.get('checkout')
        servicos_selecionados = request.form.getlist('servicos')

        #  BUSCA O HOSPEDE PELO EMAIL
        hospede = Hospede.query.filter_by(cpf=cpf).first()
        if not hospede:
            flash("❌ Hóspede não encontrado!")
            return redirect(url_for('recep.cadastro_reserva'))

        #  BUSCA O QUARTO
        quarto = Quarto.query.filter_by(numero_quarto=numero_quarto).first()
        tipo = TipoQuarto.query.get(quarto.id_tipo)

        dias = (datetime.strptime(data_checkout, "%Y-%m-%d") -
                datetime.strptime(data_checkin, "%Y-%m-%d")).days

        valor_diarias = dias * float(tipo.preco_diaria)

        nova = Reserva(
            id_hospede=hospede.id_hospede,
            numero_quarto=numero_quarto,
            data_checkin=datetime.strptime(data_checkin, "%Y-%m-%d"),
            data_checkout=datetime.strptime(data_checkout, "%Y-%m-%d"),
            status_reserva="CONFIRMADA",
            valor_total=valor_diarias
        )

        db.session.add(nova)
        db.session.commit()
        
        hoje = datetime.today().date()

        #  CRIA FATURA AUTOMATICAMENTE
        fatura = Fatura(
            id_reserva=nova.id_reserva,
            data_emissao = hoje,
            valor_servicos=0,
            valor_diarias=valor_diarias,
            status_pagamento="PAGO"
        )

        db.session.add(fatura)
        db.session.commit()

        total_servicos = 0

        #  ADICIONA SERVIÇOS NA FATURA
        for servico_id in servicos_selecionados:
            servico = Servico.query.get(servico_id)

            item = ItemFatura(
                id_fatura=fatura.id_fatura,
                id_servico=servico.id_servico,
                quantidade=1
            )

            total_servicos += float(servico.preco)
            db.session.add(item)

        #  ATUALIZA FATURA
        fatura.valor_servicos = total_servicos
        nova.valor_total = valor_diarias + total_servicos

        db.session.commit()

        flash(" Reserva cadastrada com sucesso!")
        return redirect(url_for('recep.recepcionista_dashboard'))

    return render_template(
        'cadastro_reserva.html',
        quartos=quartos,
        servicos=servicos
    )

#  CANCELAR RESERVA
@recep_bp.route('/cancelar-reserva/<int:id_reserva>')
def cancelar_reserva(id_reserva):

    acesso = proteger(3)
    if acesso:
        return acesso

    reserva = Reserva.query.get(id_reserva)
    reserva.status_reserva = "CANCELADA"
    db.session.commit()

    flash(" Reserva cancelada!")
    return redirect(url_for('recep.recepcionista_dashboard'))
