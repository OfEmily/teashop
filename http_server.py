import get_teas
import add_teas
from flask import Flask, request
app = Flask("teashop_server")

def main():
    app.run(debug=True) #Запустить код 1

@app.route("/tea/<tea_id>", methods=["GET"])
def get_tea(tea_id):
    return get_teas.get_tea_info(tea_id)

@app.route("/tea", methods=["GET"])
def get_all_teas():
    return get_teas.get_tea_info()

@app.route("/tea", methods=["POST"])
def add_tea():
    body = request.get_json()
    add_teas.add_new_tea(body["name"], body["composition"])
    return "ok"
    
if __name__ == "__main__": # Начало чтения кода
    main()

