import get_teas
import add_teas_plug
from flask import Flask, request
app = Flask("teashop_server")

def main():
    app.run(debug=True)

@app.route("/tea/<tea_id>", methods=["GET"])
def get_tea(tea_id):
    return get_teas.get_tea_info(tea_id)

@app.route("/tea", methods=["POST"])
def add_tea():
    body = request.get_json()
    result = add_teas_plug.add_new_tea(body["name"], body["composition"])
    return result
    
if __name__ == "__main__":
    main()

