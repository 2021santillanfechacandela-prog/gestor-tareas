from flask import Flask, request, redirect, render_template

app = Flask(__name__)
app.jinja_env.globals['enumerate'] = enumerate

tareas = []

def agregar_tarea(tareas, nombre):
    tarea = {"nombre": nombre, "completada": False}
    tareas.append(tarea)

def completar_tarea(tareas, numero):
    if 1 <= numero <= len(tareas):
        tareas[numero - 1]["completada"] = True

@app.route("/")
def index():
    return render_template("index.html", tareas=tareas)

@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form["nombre"]
    if nombre.strip():
        agregar_tarea(tareas, nombre)
    return redirect("/")

@app.route("/completar/<int:numero>", methods=["POST"])
def completar(numero):
    completar_tarea(tareas, numero)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
  
