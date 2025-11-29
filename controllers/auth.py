from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.models import Usuario, Hospede
from database import db

auth_bp = Blueprint('auth', __name__)

#  LOGIN
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        #  BUSCA USUÁRIO NO BANCO
        usuario = Usuario.query.filter_by(email=email, senha=senha).first()

        if usuario:
            session['usuario'] = {
                'id_usuario': usuario.id_usuario,
                'nome': usuario.nome_completo,
                'perfil_id': usuario.perfil_id
            }

            flash(' Login realizado com sucesso!')
            return redirect(url_for('index'))
        else:
            flash('❌ Email ou senha incorretos!')

    return render_template('login.html')


#  LOGOUT
@auth_bp.route('/logout')
def logout():
    session.clear()
    flash(' Deslogado com sucesso!')
    return redirect(url_for('auth.login'))


#  CADASTRO DE HÓSPEDE (PÚBLICO - PERFIL 1)
@auth_bp.route('/cadastro-hospede', methods=['GET', 'POST'])
def cadastro_hospede():

    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']
        cpf = request.form['cpf']
        telefone = request.form['telefone']

        #  VERIFICA SE O EMAIL JÁ EXISTE
        existe = Usuario.query.filter_by(email=email).first()
        if existe:
            flash("❌ Este email já está cadastrado!")
            return redirect(url_for('auth.cadastro_hospede'))

        #  CRIA USUÁRIO (PERFIL 1 = HÓSPEDE)
        novo_usuario = Usuario(
            nome_completo=nome,
            email=email,
            senha=senha,
            perfil_id=1
        )

        db.session.add(novo_usuario)
        db.session.commit()

        #  CRIA HÓSPEDE VINCULADO AO USUÁRIO
        novo_hospede = Hospede(
            nome_completo=nome,
            cpf=cpf,
            telefone=telefone,
            id_usuario_sistema=novo_usuario.id_usuario
        )

        db.session.add(novo_hospede)
        db.session.commit()

        flash(" Cadastro realizado com sucesso! Faça o login.")
        return redirect(url_for('auth.login'))

    return render_template('cadastro_hospede.html')
