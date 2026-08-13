from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
reports = []


@app.get("/")
def citizen_page():
    return render_template("index.html")


@app.get("/dispatch")
def dispatcher_page():
    return render_template("dispatcher.html")


@app.post("/api/reports")
def create_report():
    data = request.get_json(silent=True) or {}
    emergency_type = data.get("type", "").strip()
    description = data.get("description", "").strip()
    location = data.get("location", "").strip()

    if not emergency_type or not description or not location:
        return jsonify({"error": "Type, description, and location are required."}), 400

    report = {
        "id": len(reports) + 1,
        "type": emergency_type,
        "description": description,
        "location": location,
    }
    reports.append(report)
    return jsonify(report), 201


@app.get("/api/reports")
def get_reports():
    return jsonify(reports)


if __name__ == "__main__":
    app.run(debug=True)
