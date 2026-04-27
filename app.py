from flask import Flask, render_template, request, jsonify
import json
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from simple_recommender import SimpleCareerRecommender

app = Flask(__name__, template_folder='.')

# Initialize the recommender
recommender = SimpleCareerRecommender()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # Get data from request
        data = request.get_json()
        
        # Parse test results
        test_results = []
        
        if 'tmms24' in data and data['tmms24']:
            test_results.append({
                'json_completo': json.dumps(data['tmms24'])
            })
        
        if 'hspq' in data and data['hspq']:
            test_results.append({
                'json_completo': json.dumps(data['hspq'])
            })
        
        if 'ippj' in data and data['ippj']:
            test_results.append({
                'json_completo': json.dumps(data['ippj'])
            })
        
        if not test_results:
            return jsonify({'error': 'No se proporcionaron datos de tests'}), 400
        
        # Generate recommendations
        report = recommender.generate_report(test_results)
        
        return jsonify(report)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/careers', methods=['GET'])
def get_careers():
    """API endpoint para obtener lista de carreras disponibles"""
    careers = []
    for career, data in recommender.career_data.items():
        careers.append({
            'name': career,
            'description': data['description'],
            'riasec': data['riasec']
        })
    return jsonify(careers)

@app.route('/api/universities', methods=['GET'])
def get_universities():
    """API endpoint para obtener lista de universidades"""
    universities = []
    for uni, data in recommender.university_data.items():
        universities.append({
            'name': uni,
            'location': data['location'],
            'type': data['type'],
            'carreras': data['carreras']
        })
    return jsonify(universities)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)