from flask import Flask, jsonify, request

# criar a aplicação Flask
app = Flask(__name__)

# armazenar dados em memória para simplicidade
livros = [
    {"id": 1, "titulo": "O segredo de Ser Feliz", "autor": "Manuel Armando"},
    {"id": 2, "titulo": "Peixe pequeno", "autor": "Jeremias Filipe"},
    {"id": 3, "titulo": "O dinheiro vivo", "autor": "Joao Sales"},
    {"id": 4, "titulo": "A maravilha do Sol", "autor": "Maria Vitorino"},
    {"id": 5, "titulo": "O Sinal do amor", "autor": "Jose Ndelemunha"},
]

# criar rota para obter todos os livros
@app.route('/livros', methods=['GET'])
def obter_livros():
    return jsonify(livros)

# criar rota para obter um livro por ID
@app.route('/livros/<int:id>', methods=['GET'])
def obter_livro_por_id(id):
    livro = next((livro for livro in livros if livro["id"] == id), None)
    if livro:
        return jsonify(livro)
    return jsonify({"mensagem": "Livro não encontrado"}), 404

# criar rota para adicionar um novo livro
@app.route('/livros', methods=['POST'])
def adicionar_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)
    return jsonify(novo_livro), 201

# criar rota para atualizar um livro existente
@app.route('/livros/<int:id>', methods=['PUT'])
def atualizar_livro(id):
    livro_atualizado = request.get_json()
    for i, livro in enumerate(livros):
        if livro["id"] == id:
            livros[i] = livro_atualizado
            return jsonify(livro_atualizado)
    return jsonify({"mensagem": "Livro não encontrado"}), 404

# criar rota para deletar um livro
@app.route('/livros/<int:id>', methods=['DELETE'])
def deletar_livro(id):
    for i, livro in enumerate(livros):
        if livro["id"] == id:
            del livros[i]
            return jsonify({"mensagem": "Livro deletado"})
    return jsonify({"mensagem": "Livro não encontrado"}), 404

# criar rota para adicionar um novo livro
app.run(port=5000,host='localhost',debug=True)

