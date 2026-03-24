from flask import Flask, request, jsonify


app = Flask(__name__)

@app.route("/api/hello", methods=["GET"])
def hello():
    lang = request.args.get("lang","english")
    if lang == "english" :
        return jsonify({
            "message": "Hello",
            "language" :"english"
        })
    elif lang == "french":
        return jsonify({
            "message":"bonjour",
            "langue":"francais"
        })
    else:
        return jsonify({
            "message" : "Language not supported"
        }),400
    


app.run(debug=True, port=5000)
