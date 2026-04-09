from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='static')

tasks = []

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/tasks', methods=['GET', 'POST'])
def manage_tasks():
    if request.method == 'POST':
        data = request.get_json()
        if not data or not data.get('title'):
            return jsonify({"error": "title is required"}), 400
        task = {"id": len(tasks) + 1, "title": data['title']}
        tasks.append(task)
        return jsonify(task), 201
    return jsonify(tasks)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
