from flask import Flask, render_template, request, jsonify
import random
import os

app = Flask(__name__)

def load_names(filename):
    """Load names from a file and return as a list"""
    filepath = os.path.join('data', filename)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_names():
    data = request.get_json()
    
    name_type = data.get('nameType', 'filipino')
    gender = data.get('gender', 'male')
    quantity = int(data.get('quantity', 1))
    
    # Cap quantity at 1000 to prevent abuse
    quantity = min(quantity, 1000)
    
    generated_names = []
    
    if name_type == 'filipino':
        # Load Filipino names
        if gender == 'male':
            first_names = load_names('filipino_male_first.txt')
        else:
            first_names = load_names('filipino_female_first.txt')
        surnames = load_names('filipino_surnames.txt')
        
        # Generate names
        for _ in range(quantity):
            if first_names and surnames:
                first = random.choice(first_names)
                last = random.choice(surnames)
                generated_names.append(f"{first} {last}")
            else:
                generated_names.append("Error: Missing data files")
    
    else:  # RPW names
        # Load RPW names
        if gender == 'male':
            first_names = load_names('rpw_male_names.txt')
        else:
            first_names = load_names('rpw_female_names.txt')
        surnames = load_names('rpw_surnames.txt')
        
        # Generate names
        for _ in range(quantity):
            if first_names and surnames:
                first = random.choice(first_names)
                last = random.choice(surnames)
                generated_names.append(f"{first} {last}")
            else:
                generated_names.append("Error: Missing data files")
    
    return jsonify({'names': generated_names})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
