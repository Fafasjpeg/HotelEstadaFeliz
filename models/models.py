from database import db
from datetime import date


# PERFIS
class Perfil(db.Model):
    __tablename__ = "perfis"

    id_perfil = db.Column(db.Integer, primary_key=True)
    nome_perfil = db.Column(db.String(50), nullable=False)

    usuarios = db.relationship("Usuario", backref="perfil", lazy=True)


# USUÁRIOS
class Usuario(db.Model):
    __tablename__ = "usuarios"

    id_usuario = db.Column(db.Integer, primary_key=True)
    nome_completo = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha = db.Column(db.String(120), nullable=False)

    perfil_id = db.Column(db.Integer, db.ForeignKey("perfis.id_perfil"), nullable=False)

    hospede = db.relationship("Hospede", backref="usuario", uselist=False)


# TIPOS DE QUARTO
class TipoQuarto(db.Model):
    __tablename__ = "tipos_quarto"

    id_tipo = db.Column(db.Integer, primary_key=True)
    nome_tipo = db.Column(db.String(80), nullable=False)
    capacidade = db.Column(db.Integer, nullable=False)
    preco_diaria = db.Column(db.Numeric(10, 2), nullable=False)
    descricao = db.Column(db.String(200))

    quartos = db.relationship("Quarto", backref="tipo", lazy=True)


# QUARTOS
class Quarto(db.Model):
    __tablename__ = "quartos"

    numero_quarto = db.Column(db.String(10), primary_key=True)

    id_tipo = db.Column(db.Integer, db.ForeignKey("tipos_quarto.id_tipo"), nullable=False)

    status_limpeza = db.Column(db.String(20), nullable=False)  # SUJO | LIMPO
    localizacao = db.Column(db.String(50), nullable=False)     # ALA TERREO | ALA LESTE

    reservas = db.relationship("Reserva", backref="quarto", lazy=True)


# HÓSPEDES
class Hospede(db.Model):
    __tablename__ = "hospedes"

    id_hospede = db.Column(db.Integer, primary_key=True)
    nome_completo = db.Column(db.String(120), nullable=False)
    cpf = db.Column(db.String(20), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)

    id_usuario_sistema = db.Column(db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False)

    reservas = db.relationship("Reserva", backref="hospede", lazy=True)


# RESERVAS
class Reserva(db.Model):
    __tablename__ = "reservas"

    id_reserva = db.Column(db.Integer, primary_key=True)

    id_hospede = db.Column(db.Integer, db.ForeignKey("hospedes.id_hospede"), nullable=False)

    numero_quarto = db.Column(db.String(10), db.ForeignKey("quartos.numero_quarto"), nullable=False)

    data_checkin = db.Column(db.Date, nullable=False)
    data_checkout = db.Column(db.Date, nullable=False)
    status_reserva = db.Column(db.String(20), nullable=False)  # CONFIRMADA | CANCELADA
    valor_total = db.Column(db.Numeric(10, 2), nullable=False)

    fatura = db.relationship("Fatura", backref="reserva", uselist=False)


# SERVIÇOS
class Servico(db.Model):
    __tablename__ = "servicos"

    id_servico = db.Column(db.Integer, primary_key=True)
    nome_servico = db.Column(db.String(100), nullable=False)
    preco = db.Column(db.Numeric(10, 2), nullable=False)


# FATURAS
class Fatura(db.Model):
    __tablename__ = "faturas"

    id_fatura = db.Column(db.Integer, primary_key=True)
    
    id_reserva = db.Column(db.Integer, db.ForeignKey("reservas.id_reserva"), nullable=False)

    data_emissao = db.Column(db.Date, default=date.today, nullable=True)
    valor_servicos = db.Column(db.Numeric(10, 2), nullable=False)
    valor_diarias = db.Column(db.Numeric(10, 2), nullable=False)
    status_pagamento = db.Column(db.String(30), default="PAGO", nullable=False)

# ITEM FATURA
class ItemFatura(db.Model):
    __tablename__ = "itens_fatura"

    id_item = db.Column(db.Integer, primary_key=True)
    id_fatura = db.Column(db.Integer, db.ForeignKey("faturas.id_fatura"), nullable=False)
    id_servico = db.Column(db.Integer, db.ForeignKey("servicos.id_servico"), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)

    # ✅ RELACIONAMENTOS (OPCIONAL, MAS RECOMENDADO)
    fatura = db.relationship("Fatura", backref="itens")
    servico = db.relationship("Servico")

