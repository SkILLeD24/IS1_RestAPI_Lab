from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson.json_util import dumps
from bson.objectid import ObjectId

app = Flask(__name__)

# Pune aici URL-ul tau real din MongoDB Atlas
client = MongoClient("mongodb+srv://giku24:17aprilie2004@cluster0.hjyxvrj.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

db = client["lab8_code_db"]
collection = db["students_code"]


@app.route("/entries", methods=["GET"])
def get_all_entries():
    entries = collection.find()
    return dumps(entries), 200


@app.route("/entries", methods=["POST"])
def add_entry():
    data = request.get_json()
    result = collection.insert_one(data)
    return jsonify({"_id": str(result.inserted_id)}), 201


@app.route("/entries/<entry_id>", methods=["GET"])
def get_one_entry(entry_id):
    entry = collection.find_one({"_id": ObjectId(entry_id)})

    if entry:
        return dumps(entry), 200
    else:
        return jsonify({"message": "Entry not found"}), 404


@app.route("/entries/<entry_id>", methods=["PUT"])
def update_entry(entry_id):
    data = request.get_json()

    result = collection.update_one(
        {"_id": ObjectId(entry_id)},
        {"$set": data}
    )

    if result.matched_count > 0:
        return jsonify({"message": "Entry updated successfully"}), 200
    else:
        return jsonify({"message": "Entry not found"}), 404


@app.route("/entries/<entry_id>", methods=["DELETE"])
def delete_entry(entry_id):
    result = collection.delete_one({"_id": ObjectId(entry_id)})

    if result.deleted_count > 0:
        return jsonify({"message": "Entry deleted successfully"}), 200
    else:
        return jsonify({"message": "Entry not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
