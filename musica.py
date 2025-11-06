from flask import Flask, jsonify,request


app = Flask(__name__)
playlist = [
    {"id": 1,"titulo":"Bohemian Rhapsody","artista":"Queen","link":"https://www.youtube.com/watch?v=fJ9rUzIMcZQ"},
    {"id": 2,"titulo":"Hotel California","artista":"Eagles","link":"https://www.youtube.com/live/09839DpTctU"},
    {"id": 3,"titulo":"Stairway to Heaven","artista":"Led Zeppelin","link":"https://www.youtube.com/watch?v=UqqKKa9AJK4"},
    {"id": 4,"titulo":"Sweet Child O Mine","artista":"Guns N Roses","link":"https://www.youtube.com/watch?v=1w7OgIMMRc4"},
    {"id": 5,"titulo":"Smells Like Teen Spirit","artista":"Nirvana","link":"https://www.youtube.com/watch?v=hTWKbfoikeg"},
    {"id": 6,"titulo":"Imagine","artista":"John Lennon","link":"https://www.youtube.com/watch?v=YkgkThdzX-8"}
]
@app.route("/musicas", methods=["GET"])
def get_musicas():
    return jsonify({"playlist":playlist,"total": len(playlist)})
@app.route("/musicas",methods=["post"]) 
def add_musica():
    nova_musica = request.json

    nova_musica["id"] = len(playlist) + 1 

    playlist.append(nova_musica)
    return jsonify({"mensagem":"nova musica criada","musica":nova_musica}), 201


@app.route("/musicas/<int:id>")
def id_musicas(id):
    for musica in playlist:
        if id == musica["id"]:
            return musica

    return{"menssagem":"musica nao encontrada"}, 404



app.run(debug=True, host="0.0.0.0")