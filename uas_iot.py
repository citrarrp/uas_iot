from flask import Flask, request, jsonify
from pymongo import MongoClient
from flask_cors import CORS
from datetime import datetime as date
import os

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client['uas_iot']
collection = db['data_sensor']

@app.route("/data", methods=["POST"])
def add_Data():
    data = request.json
    doc = {
        "kelembapan" : data.get("kelembapan"),
        "suhu_air" : data.get("suhu_air"),
        "suhu_udara" : data.get("suhu_udara"),
        "tekanan" : data.get("tekanan"),
        "timestamp" : date.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    
    collection.insert_one(doc)
    return jsonify({"message": "Data berhasil disimpan ke cloud"}), 201

@app.route("/data", methods=["GET"])
def get_Data():
    result = []
    for item in collection.find().sort("timestamp", -1):
        item["_id"] = str(item["_id"])
        result.append(item)
    return jsonify(result), 200
