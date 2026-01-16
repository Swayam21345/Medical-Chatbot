import csv
import os

class MultiLanguageMedicalChatbot:
    def __init__(self):
        self.disease_db = {}
        self.precaution_db = {}
        self.load_data()
        # High-priority symptoms for immediate safety warning
        self.emergencies = ['chest pain', 'difficulty breathing', 'stroke', 'unconscious', 'severe bleeding']

    def load_data(self):
        # 1. Load Symptoms & Treatments (Diseases_Symptoms.csv)
        s_path = os.path.join(os.path.dirname(__file__), 'Diseases_Symptoms.csv')
        if os.path.exists(s_path):
            with open(s_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name_key = row['Name'].strip().lower()
                    self.disease_db[name_key] = {
                        'display_name': row['Name'],
                        'symptoms': row['Symptoms'].lower(),
                        'treatment': row['Treatments'] if row['Treatments'] else "Consult a specialist.",
                        'is_contagious': row['Contagious'],
                        'is_chronic': row['Chronic']
                    }

        # 2. Load Actionable Advice (Disease precaution.csv)
        p_path = os.path.join(os.path.dirname(__file__), 'Disease precaution.csv')
        if os.path.exists(p_path):
            with open(p_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name_key = row['Disease'].strip().lower()
                    # Collect up to 4 precautions from your CSV columns
                    steps = [row[f'Precaution_{i}'].strip() for i in range(1, 5) 
                             if f'Precaution_{i}' in row and row[f'Precaution_{i}']]
                    self.precaution_db[name_key] = steps

    def chat(self, user_input, language=None, session=None):
        """
        Arguments:
        - user_input: The message from the user
        - language: Passed from routes.py (currently ignored)
        - session: Passed from routes.py (available for future personalization)
        """
        user_input = user_input.lower()

        # 1. Emergency Safety Check
        if any(e in user_input for e in self.emergencies):
            return {
                'message': "🚨 **EMERGENCY:** These symptoms appear critical. Please call emergency services or visit an ER immediately."
            }

        # 2. Keyword Matching Logic
        matches = []
        input_words = set(user_input.replace(',', ' ').split())
        
        for name, data in self.disease_db.items():
            # Count matches between user words and the symptom description
            score = sum(1 for word in input_words if len(word) > 3 and word in data['symptoms'])
            if score > 0:
                matches.append({'id': name, 'data': data, 'score': score})

        # 3. Generate the Structured Report
        if matches:
            # Rank by highest symptom match score
            best = sorted(matches, key=lambda x: x['score'], reverse=True)[0]
            d_id = best['id']
            d_data = best['data']
            
            # Fetch precautions from the second database
            precautions = self.precaution_db.get(d_id, [])
            p_list = "".join([f"<li>{p}</li>" for p in precautions]) if precautions else "<li>Consult a doctor for specific steps.</li>"

            report = f"### 🩺 Analysis: {d_data['display_name']}<br>"
            
            # Add status tags
            if d_data['is_contagious'].strip().lower() == 'true': 
                report += "⚠️ **Note:** This condition can be contagious.<br>"
            if d_data['is_chronic'].strip().lower() == 'true':
                report += "⏳ **Note:** This is typically a chronic condition.<br>"
            
            report += f"<br>**Primary Treatment:** {d_data['treatment']}<br>"
            report += f"<br>**Recommended Precautions:**<ul>{p_list}</ul>"
            report += "<br>*(Disclaimer: This is for educational purposes only and not a clinical diagnosis.)*"
            
            return {'message': report}

        return {
            'message': "I couldn't find a direct match. Please describe your symptoms more specifically (e.g., 'I have itchy skin and small blisters')."
        }