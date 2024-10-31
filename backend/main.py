from flask import Flask, jsonify, request
from flasgger import Swagger

#admin helper function imports
from admin.helper import db_submission_statuses, db_error_logs, db_custom

app = Flask(__name__)
Swagger(app)

# admin routes
@app.route('/api/admin/logs', methods=['GET'])
def get_error_logs():
    error_logs = db_error_logs(request.args)
    return jsonify(error_logs), 200

@app.route('/api/admin/statuses', methods=['GET'])
def get_submission_statuses():
    submission_statuses = db_submission_statuses()
    return jsonify(submission_statuses), 200

@app.route('/api/admin/db_query', methods=['POST'])
def post_db_query():
    query = request.json.get('query')
    if not query:
        return jsonify({'error': 'query parameter is required'}), 400
    
    db_result = db_custom(query)
    return jsonify(db_result), 200

if __name__ == "__main__":
    app.run(debug=True)