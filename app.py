from flask import Flask, render_template, request, redirect, url_for

# Crear aplicación Flask
app = Flask(__name__)

# Lista de tareas
tareas = [
    {"id": 1, "nombre": "Aprender Python", "completada": False},
    {"id": 2, "nombre": "Conocer Flask", "completada": False},
    {"id": 3, "nombre": "Crear mi primera aplicación web", "completada": False}
]

# Ruta Principal
@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        nombre_tarea = request.form.get("nombre_tarea", "").strip()

        if nombre_tarea:
            nuevo_id = max([tarea["id"] for tarea in tareas], default = 0) + 1

            tareas.append({
                "id": nuevo_id,
                "nombre": nombre_tarea,
                "completada": False
            })
        return redirect(url_for("inicio"))
    return render_template("index.html", tareas=tareas)


@app.route("/completar/<int:id_tarea>", methods=["POST"])
def completar_tarea(id_tarea):

    for tarea in tareas:
        if tarea["id"] == id_tarea:
            tarea["completada"] = not tarea["completada"]
            break

    return redirect(url_for("inicio"))

@app.route("/eliminar/<int:id_tarea>", methods=["POST"])
def eliminar_tarea(id_tarea):
    global tareas
    tareas = [tarea for tarea in tareas 
              if tarea["id"] != id_tarea]
    return redirect(url_for("inicio"))

# Iniciar servidor 
if __name__ == "__main__":
    app.run(debug=True)
