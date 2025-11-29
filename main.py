from flask import Flask, redirect, url_for, session

from controllers.auth import auth_bp
from controllers.admin import admin_bp
from controllers.recepcionista import recep_bp
from controllers.camareira import cama_bp
from controllers.hospede import hosp_bp

from database import db

app = Flask(__name__)

# ✅ CONFIGURAÇÕES
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hotel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = "segredo"

# ✅ INICIALIZA O BANCO CORRETAMENTE
db.init_app(app)

# ✅ REGISTRO DOS BLUEPRINTS
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(recep_bp, url_prefix='/recepcionista')
app.register_blueprint(cama_bp, url_prefix='/camareira')
app.register_blueprint(hosp_bp, url_prefix='/hospede')

# ✅ ROTA PRINCIPAL COM REDIRECIONAMENTO POR PERFIL
@app.route('/')
def index():
    if 'usuario' in session:
        perfil = session['usuario']['perfil_id']

        if perfil == 4:
            return redirect(url_for('admin.dashboard_admin'))

        elif perfil == 3:
            return redirect(url_for('recep.recepcionista_dashboard'))

        elif perfil == 2:
            return redirect(url_for('camareira.dashboard_camareira'))

        elif perfil == 1:
            return redirect(url_for('hospede.dashboard_hospede'))

    return redirect(url_for('auth.login'))

# ✅ INICIALIZA O APP
if __name__ == '__main__':
    app.run(debug=True)
