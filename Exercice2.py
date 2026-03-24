from flask import Flask,request,jsonify

app = Flask(__name__)

@app.route("/convert/temp", methods=["GET"])
def convert():
    value = float(request.args.get("value",""))
    unit = request.args.get("unit","c2f")

    if unit == "c2f":
        value = (value * 9/5) + 32
        return jsonify({
            "unit": "Fahrenheit",
            "value" : value
        })
    elif unit == "f2c":
        value = (value-32)/(5/9)
        return jsonify({
            "unit": "Celsius",
            "value" : value
        })
    

if __name__ == "__main__":
    app.run(debug=True)
