from main import app
from database import db
from models.models import Usuario, Quarto, Reserva, Servico, Fatura, Hospede, TipoQuarto, Perfil
from datetime import date
from decimal import Decimal

with app.app_context():
    
    # ✅ APAGA TUDO E CRIA NOVAMENTE (OPCIONAL)
    db.drop_all()
    db.create_all()

    # PERFIS
    perfil_hospede = Perfil(id_perfil=1, nome_perfil="Hóspede")
    perfil_camareira = Perfil(id_perfil=2, nome_perfil="Camareira")
    perfil_recepcionista = Perfil(id_perfil=3, nome_perfil="Recepcionista")
    perfil_admin = Perfil(id_perfil=4, nome_perfil="Administrador")

    db.session.add_all([
        perfil_hospede,
        perfil_camareira,
        perfil_recepcionista,
        perfil_admin
    ])

    # USUÁRIOS (6 TOTAL)
    # 3 HÓSPEDES
    u1 = Usuario(
        nome_completo="João da Silva",
        email="joao@gmail.com",
        senha="123",
        perfil_id=1
    )

    u2 = Usuario(
        nome_completo="Maria Oliveira",
        email="maria@gmail.com",
        senha="123",
        perfil_id=1
    )

    u3 = Usuario(
        nome_completo="Carlos Pereira",
        email="carlos@gmail.com",
        senha="123",
        perfil_id=1
    )

    # 1 CAMAREIRA
    u4 = Usuario(
        nome_completo="Ana Camareira",
        email="camareira@gmail.com",
        senha="123",
        perfil_id=2
    )

    # 1 RECEPCIONISTA
    u5 = Usuario(
        nome_completo="Paulo Recepção",
        email="recep@gmail.com",
        senha="123",
        perfil_id=3
    )

    # 1 ADMIN
    u6 = Usuario(
        nome_completo="Admin do Sistema",
        email="admin@gmail.com",
        senha="123",
        perfil_id=4
    )

    db.session.add_all([u1, u2, u3, u4, u5, u6])
    db.session.commit()

    # HÓSPEDES (VINCULADOS AOS 3 USUÁRIOS HÓSPEDES)
    h1 = Hospede(
        nome_completo="João da Silva",
        cpf="111.111.111-11",
        telefone="1199999-1111",
        id_usuario_sistema=u1.id_usuario
    )

    h2 = Hospede(
        nome_completo="Maria Oliveira",
        cpf="222.222.222-22",
        telefone="1199999-2222",
        id_usuario_sistema=u2.id_usuario
    )

    h3 = Hospede(
        nome_completo="Carlos Pereira",
        cpf="333.333.333-33",
        telefone="1199999-3333",
        id_usuario_sistema=u3.id_usuario
    )

    db.session.add_all([h1, h2, h3])

    # TIPOS DE QUARTO
    tipo1 = TipoQuarto(
        nome_tipo="Simples",
        capacidade=2,
        preco_diaria=Decimal("120.00"),
        descricao="Quarto simples para até 2 pessoas."
    )

    tipo2 = TipoQuarto(
        nome_tipo="Luxo",
        capacidade=4,
        preco_diaria=Decimal("250.00"),
        descricao="Quarto luxo para até 4 pessoas."
    )

    db.session.add_all([tipo1, tipo2])
    db.session.commit()

    # QUARTOS (10 DISPONÍVEIS)
    quartos = [
        Quarto(numero_quarto="101", id_tipo=tipo1.id_tipo, status_limpeza="LIMPO", localizacao="ALA TERREO"),
        Quarto(numero_quarto="102", id_tipo=tipo1.id_tipo, status_limpeza="LIMPO", localizacao="ALA TERREO"),
        Quarto(numero_quarto="103", id_tipo=tipo1.id_tipo, status_limpeza="LIMPO", localizacao="ALA TERREO"),
        Quarto(numero_quarto="201", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
        Quarto(numero_quarto="202", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
        Quarto(numero_quarto="203", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
        Quarto(numero_quarto="301", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
        Quarto(numero_quarto="302", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
        Quarto(numero_quarto="303", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
        Quarto(numero_quarto="304", id_tipo=tipo2.id_tipo, status_limpeza="LIMPO", localizacao="ALA LESTE"),
    ]

    db.session.add_all(quartos)

    # SERVIÇOS (2)
    s1 = Servico(
        nome_servico="Café da Manhã",
        preco=Decimal("35.00")
    )

    s2 = Servico(
        nome_servico="Lavanderia",
        preco=Decimal("25.00")
    )

    db.session.add_all([s1, s2])

    db.session.commit()

    print("✅ BANCO POPULADO COM SUCESSO!")
