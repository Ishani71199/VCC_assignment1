from flask import Flask, request, jsonify
import redis

app = Flask(__name__)

# Redis connection (VM1 IP)
r = redis.Redis(
    host="192.168.56.102",
    port=6379,
    decode_responses=True
)

@app.route("/api/users", methods=["POST"])
def add_user():
    data = request.json
    name = data.get("name")
    age = data.get("age")

    if not name or not age:
        return jsonify({"error": "Invalid input"}), 400

    r.set(name, age)
    return jsonify({"message": "User stored successfully"}), 201


@app.route("/api/users/<name>", methods=["GET"])
def get_user(name):
    age = r.get(name)
    if age is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"name": name, "age": age})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
