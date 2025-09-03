from flask import Flask, jsonify, request
from flask_cors import CORS
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

playlist = [
    {"id":1, "titulo":"assobio derruba eliopolis", "artista":"DJ KS 011", "link":"https://www.youtube.com/watch?v=v65IRDceHes&list=RDv65IRDceHes&start_radio=1"},
    {"id":2, "titulo":"rap do naruto e sasuke", "artista":"Dazai Vorgh", "link":"https://www.youtube.com/watch?v=c-Z6zWSPRaI&list=RDc-Z6zWSPRaI&start_radio=1"
     }
    ]


@app.route("/musicas", methods=['GET'])
def get_musicas():
    return jsonify({"playlist":playlist, "total":len(playlist)})

@app.route("/musicas/<int:id>", methods=["GET"])
def get_musica(id):
    for musica in playlist:
        if musica["id"] == id:
            return jsonify(musica), 200
    return "",204    


@app.route("/musicas", methods=['POST'])
def add_musica():
    nova_musica = request.json
    nova_musica["id"] = len(playlist) + 1

    playlist.append(nova_musica)
    return jsonify({"mensagem": "Nova música adicionada!", "musica":nova_musica}), 201

app.run(host="0.0.0.0", debug=True)