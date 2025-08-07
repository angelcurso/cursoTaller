#CREAR UN SERVIDOR

from app import create_app                       # importar create app

app = create_app()                              # y lo estamos guardando en la variable app


if __name__ == "__main__":
    app.run(debug=True)                          # aqui llamamos el metodopython run.pycls
    