from flask import Flask, render_template

app = Flask(__name__)

items = [
    {
        "id": 1,
        "nome": "Calabresa",
        "img": "calabresa.jpeg",
        "preco": 35.90,
        "descricao": "Molho, Queijo, Calabresa e Orégano."
    },
    {
        "id": 2,
        "img": "portuguesa.jpeg",
        "nome": "Portuguesa",
        "preco": 42.90,
        "descricao": "Molho, Queijo, Presunto, Ovo e Orégano."
    },
    {
        "id": 3,
        "img": "queijo.jpeg",
        "nome": "Quatro Queijos",
        "preco": 46.90,
        "descricao": "Molho, Queijo, Parmesão e Mozzarella."
    },
    {
        "id": 4,
        "img": "frango.jpeg",
        "nome": "Frango com Catupiry",
        "preco": 44.90,
        "descricao": "Molho, Queijo, Tomate e Manjericão."
    },
    {
        "id": 5,
        "img": "peperone.jpeg",
        "nome": "Pepperoni",
        "preco": 49.90,
        "descricao": "Molho, Queijo, Pepperoni e Orégano."
    }
]

@app.route("/")
def inicio():
    return render_template("inicio.html", Itens=items)

@app.route("/carrinho")
def carrinho():
    return render_template("carrinho.html")

if __name__ == "__main__":
    app.run(debug=True)