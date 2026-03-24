from flask import Flask,request,jsonify

app = Flask(__name__)


@app.route("/calculate",methods=["POST"])
def calculate():

    if not request.is_json:
        return jsonify({
            "success" : False,
            "error":"Content-Type must be application/json"
        }),400
    data = request.get_json()



    match data["operation"]:
        case "add":
            return jsonify({
                "succes" : True,
                "result" : f"{data['a']} + {data['b']} = {int(data['a']) + int(data['b'])}"
            })
        case "subtract":
            return jsonify({
                "succes" : True,
                "result" : f"{data['a']} - {data['b']} = {int(data['a']) - int(data['b'])}"
            })
        case "multiply":
            return jsonify({
                "succes" : True,
                "result" : f"{data['a']} * {data['b']} = {int(data['a']) * int(data['b'])}"
            })
        case "divide":
            return jsonify({
                "succes" : True,
                "result" : f"{data['a']} / {data['b']} = {int(data['a']) / int(data['b'])}"
            })