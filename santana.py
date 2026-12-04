from flask import Flask, flash, render_template, request, redirect, url_for, flash
from models.entities.User import User 
from flask_mysqldb import MySQL
from flask_login import LoginManager , login_user, login_required, current_user, logout_user
from config import config
from werkzeug.security import generate_password_hash
from models.ModelUser import ModelUser
from flask_mail import Message, Mail
from html import escape

tallerApp = Flask(__name__)
tallerApp.config.from_object(config['Development'])
db = MySQL(tallerApp)
adminUsuario = LoginManager(tallerApp)
mail = Mail(tallerApp)

@adminUsuario.user_loader
def agregarUsuario(id):
    return ModelUser.get_by_id(db, id)


@tallerApp.route('/')
def home():
    return render_template('/home.html')

@tallerApp.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave   = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuario (nombre,correo,clave) VALUES (%s, %s, %s)", (nombre,correo,claveCifrada))
        db.connection.commit()
        regUsuario.close()
        try:
            correo_bienvenida(correo, nombre)
        except Exception as e:
            print(f"No se pudo enviar el correo correctamente: {e}")

        return redirect(url_for('home'))
    else:
        return render_template('home.html')


@tallerApp.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':

        usuario = User(
            0,
            None,
            request.form['correo'],
            request.form['clave'],
            None
        )

        usuarioAutenticado = ModelUser.signin(db, usuario)

        
        if usuarioAutenticado is not None:

            
            if usuarioAutenticado.clave:

                login_user(usuarioAutenticado)

                
                if usuarioAutenticado.perfil == 'A':
                    return redirect(url_for('home_admin'))
                else:
                    return redirect(url_for('home_user'))

            else:
                flash('Contraseña incorrecta')
                return redirect(url_for('home'))

        else:
            flash('Usuario inexistente')
            return redirect(url_for('home'))

    return render_template('home.html')


@tallerApp.route('/signout', methods=['GET', 'POST'])
def signout():
    logout_user()
    return redirect(url_for('home'))

@tallerApp.route('/home_admin', methods=['GET', 'POST'])
def home_admin():
        if current_user.perfil == 'A':
            return render_template('admin.html')
        else:
                flash('No tiene permisos para acceder a esta página')
                return redirect(url_for('home'))
    

@tallerApp.route('/home_user', methods=['GET', 'POST'])
def home_user():
    selServicio = db.connection.cursor()
    selServicio.execute("SELECT * FROM servicio")
    p = selServicio.fetchall()
    selServicio.close()
    return render_template('user.html', servicios=p)


@tallerApp.route('/sUsuario', methods=['GET', 'POST'])
@login_required
def sUsuario():
    if current_user.perfil == 'A':
        selUsurio = db.connection.cursor()
        selUsurio.execute("SELECT * FROM usuario")
        u= selUsurio.fetchall()
        selUsurio.close()
        return render_template('users.html', usuarios=u)
    else:
        flash('No tienes permisos para acceder a esta página')
        return redirect(url_for('home'))

@tallerApp.route('/iUsuario', methods=['GET', 'POST'])
@login_required
def iUsuario():
        if request.method == 'POST' and current_user.perfil == 'A':
            nombre = request.form['nombre']
            correo = request.form['correo']
            clave = request.form['clave']
            perfil = request.form['perfil']
            claveCifrada = generate_password_hash(clave)
            regUsuario = db.connection.cursor()
            regUsuario.execute("INSERT INTO usuario (nombre, correo, clave, perfil) VALUES (%s,%s,%s,%s)", (nombre, correo, claveCifrada, perfil))
            db.connection.commit()
            regUsuario.close()
            flash('Usuario registrado correctamente')
            return redirect(url_for('sUsuario'))
        else:
            return redirect(url_for('home'))
        
@tallerApp.route('/uUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def uUsuario(id):
        if request.method == 'POST' and current_user.perfil == 'A':
            nombre = request.form['nombre']
            correo = request.form['correo']
            perfil = request.form['perfil']
            actUsuario = db.connection.cursor()
            actUsuario.execute(
            "UPDATE usuario SET nombre=%s, correo=%s, perfil=%s WHERE id=%s",
        (nombre, correo, perfil, id)
)
            db.connection.commit()
            actUsuario.close()
            flash("Usuario correctamente actualizado")
            return redirect(url_for('sUsuario'))
        else:
             return redirect(url_for('home'))

@tallerApp.route('/dUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def dUsuario(id):
        if request.method == 'POST' and current_user.perfil == 'A':
            delUsuario = db.connection.cursor()
            delUsuario.execute(
            "DELETE FROM usuario WHERE id=%s",
            (id,)
)
            db.connection.commit()
            delUsuario.close()
            flash("Usuario correctamente eliminado")
            return redirect(url_for('sUsuario'))
        else:
             return redirect(url_for('home'))

@tallerApp.route('/sServicios')
def sServicio():
    selServicio = db.connection.cursor()
    selServicio.execute("SELECT * FROM servicio") 
    s=selServicio.fetchall()
    selServicio.close()
    return render_template('servicio.html', servicios=s)


@tallerApp.route('/iServicio', methods=['GET', 'POST'])
@login_required
def iServicio():
    if request.method == 'POST' and current_user.perfil == 'A':
        nombre = request.form['nombre']
        categoria = request.form['categoria']
        descripcion = request.form['descripcion']
        precio_base = request.form['precio_base']
        imagen = request.form['imagen']
        regServicio = db.connection.cursor()
        regServicio.execute(
            "INSERT INTO servicio (nombre, categoria, descripcion, precio_base, imagen) VALUES (%s,%s,%s,%s,%s)",
            (nombre, categoria, descripcion, precio_base, imagen)
        )
        db.connection.commit()
        regServicio.close()
        flash('Servicio registrado correctamente')
        return redirect(url_for('sServicio'))
    else:
        return redirect(url_for('home'))


@tallerApp.route('/dServicio/<int:id>', methods=['GET', 'POST'])
@login_required
def dServicio(id):
    if request.method == 'POST' and current_user.perfil == 'A':
        delServicio = db.connection.cursor()
        delServicio.execute("DELETE FROM servicio WHERE id_servicio=%s", (id,))
        db.connection.commit()
        delServicio.close()
        flash('Servicio correctamente eliminado')
        return redirect(url_for('sServicio'))
    else:
        return redirect(url_for('home'))

    
def correo_bienvenida(correo, nombre):

    nombre_html = escape(nombre)

    msg = Message(
        subject=f"¡Bienvenido a nuestra plataforma, {nombre}!",
        recipients=[correo],
        body=f"""
Hola {nombre},

Gracias por registrarte.
Nos alegra tenerte con nosotros.

¡Bienvenido!
        """
    )

    msg.html = f"""
    <div style="
        font-family: Arial, sans-serif;
        max-width: 600px;
        margin: auto;
        padding: 25px;
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        color: #333;
    ">

        <h2 style="color: #2c3e50;">
            ¡Hola, {nombre_html}! 👋
        </h2>

        <p style="color: #555; font-size: 16px; line-height: 1.6;">
            ¡Bienvenido a bordo! Tu cuenta ha sido creada
            exitosamente y ya puedes empezar a explorar
            todo lo que tenemos para ofrecerte.
        </p>

        <div style="text-align: center; margin: 30px 0;">
            <a href="https://tusitio.com"
               style="
                   background-color: #007bff;
                   color: white;
                   padding: 12px 24px;
                   text-decoration: none;
                   border-radius: 6px;
                   font-weight: bold;
               ">
                Ir a mi cuenta
            </a>
        </div>

        <p style="color: #888; font-size: 12px;
                  border-top: 1px solid #eee; padding-top: 15px;">
            Si no creaste esta cuenta, puedes ignorar
            este mensaje de forma segura.
        </p>

    </div>
    """

    mail.send(msg)



if __name__ == "__main__":
    tallerApp.run(port=5000, debug=True)