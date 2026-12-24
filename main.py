# Import
from flask import Flask, abort, render_template



app = Flask(__name__)

# Página de contenidos en ejecución
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/habilidades/<int:habilidad_id>')
def skill_page(habilidad_id):
    skill_templates = {
        1: 'habilidades/python.html',
        2: 'habilidades/discord.html',
        3: 'habilidades/html.html',
        4: 'habilidades/bases_datos.html',
    }
    template = skill_templates.get(habilidad_id)
    if template is None:
        abort(404)
    return render_template(template)


if __name__ == "__main__":
    app.run(debug=True)
