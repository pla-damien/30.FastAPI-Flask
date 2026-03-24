from flask import Flask,jsonify,request
import re 
app = Flask(__name__)
EMAIL_PATTERN = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

users_db = [
     {
    "username": "alice",
    "email": "alice@example.com",
    "password": "secret123",
    "age": 25
  },
  {
    "username": "mohamed",
    "email": "mohamed@test.com",
    "password": "azerty123",
    "age": 30
  },
]

def check_username_exists(username, exclude_id=None):
    """Check if username already exists"""
    for user in users_db:
        if user['username'].lower() == username.lower() and user['id'] != exclude_id:
            return True
    return False


@app.route("/register",methods = ["POST"])
def register():
    data = request.get_json()

    if len(data["username"]) < 2 or len(data["username"]) > 20 or check_username_exists(data["username"], exclude_id=None) is False:
        return({
            "success" : False,
            "message" : "username must be between 2 and 20 characters and doesn't exist"
        }),400

    if len(data["password"]) < 8:
        return jsonify({
            "success" : False,
            "message" : "Password must be > 8 characters"
        }),400        
    
    if not re.match(EMAIL_PATTERN, data["email"]):
        return jsonify({
            "success" : False,
            "message" : "Invalid email format"
        }),400   
    
    if int(data["age"]) < 18 or int(data['age']) > 100 :
        return jsonify({
            "success" : False,
            "message" : "age must be between 18 and 100 "
        }),400
    

    new_user = {
        "username" : data["username"],
        "email" : data["email"],
        "password": data["password"],
        "age": data["age"]
    }

    users_db.append(new_user)

    return jsonify({
        "succes" : True,
        "message" : "user created with success"
    })
if __name__ == "__main__":
    app.run(debug=True)