from flask import Flask, render_template, request

# Crear la aplicación Flask
app = Flask(__name__)


# Ruta principal
@app.route("/")
def inicio():
    return render_template("index.html")


# Ruta que recibe los datos enviados por el formulario
@app.route("/saludar", methods=["POST"])
def saludar():

    # Recuperar el nombre
    nombre = request.form["nombre"]

    # Recuperar la categoría
    categoria = request.form.get("categoria")

    # Recuperar el tipo de actividad
    tipo = request.form.get("tipo")

    # Recuperar los pasatiempos seleccionados
    pasatiempos = request.form.getlist("pasatiempos")

    # Recuperar la descripción
    descripcion = request.form.get("descripcion")

    # Enviar los datos hacia saludar.html
    return render_template(
        "saludar.html",
        nombre=nombre,
        categoria=categoria,
        tipo=tipo,
        pasatiempos=pasatiempos,
        descripcion=descripcion
    )


# Iniciar el servidor de desarrollo
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)