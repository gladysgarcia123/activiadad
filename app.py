from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

inscritos = []

@app.route('/')
def index():
    return render_template('index.html', inscritos=inscritos)

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        
        inscritos.append({'nombre': nombre, 'correo': correo})
        
        return redirect(url_for('index'))
    
    return render_template('registro.html')

if __name__ == '__main__':
    app.run(debug=True)