import json

with open('quiz_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

js = 'const QUIZ_DATA = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n'

with open('quiz_data.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("quiz_data.js written successfully.")
unit1_mcq = len(data['unit1']['mcq'])
unit2_mcq = len(data['unit2']['mcq'])
unit3_mcq = len(data['unit3']['mcq'])
unit1_p   = sum(len(p['questions']) for p in data['unit1']['passages'])
unit2_p   = sum(len(p['questions']) for p in data['unit2']['passages'])
unit3_p   = sum(len(p['questions']) for p in data['unit3']['passages'])
print(f"Unit1: {unit1_mcq} MCQ, {unit1_p} passage questions")
print(f"Unit2: {unit2_mcq} MCQ, {unit2_p} passage questions")
print(f"Unit3: {unit3_mcq} MCQ, {unit3_p} passage questions")
