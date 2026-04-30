import pandas as pd
import json

def clean(val):
    if pd.isna(val):
        return ''
    s = str(val).strip()
    return s

# ==============================
# UNIT 1 MCQ
# ==============================
df = pd.read_excel('Unit-1 MCQ.xlsx', sheet_name='Option 1')
df.columns = df.columns.str.strip()
mcq1 = []
for _, r in df.iterrows():
    q = clean(r.get('Question', ''))
    if not q:
        continue
    opts = [
        clean(r.get('Option- 1', '')),
        clean(r.get('Option- 2', '')),
        clean(r.get('Option- 3', '')),
        clean(r.get('Option- 4', ''))
    ]
    try:
        correct = int(r.get('Correct Answer', 1))
    except:
        correct = 1
    mcq1.append({'question': q, 'options': opts, 'correct': correct})
print(f"Unit1 MCQ count: {len(mcq1)}")

# ==============================
# UNIT 2 MCQ
# ==============================
df = pd.read_excel('Unit-2 MCQ.xlsx', sheet_name='Option 1')
df.columns = df.columns.str.strip()
mcq2 = []
for _, r in df.iterrows():
    q = clean(r.get('Question Statement', ''))
    if not q:
        continue
    opts = [
        clean(r.get('option1', '')),
        clean(r.get('option2', '')),
        clean(r.get('option3', '')),
        clean(r.get('option4', ''))
    ]
    try:
        correct = int(r.get('Correct choice - mandatory', 1))
    except:
        correct = 1
    mcq2.append({'question': q, 'options': opts, 'correct': correct})
print(f"Unit2 MCQ count: {len(mcq2)}")

# ==============================
# UNIT 3 MCQ
# ==============================
df = pd.read_excel('Unit-3 MCQ.xlsx', sheet_name='Option 1')
df.columns = df.columns.str.strip()
mcq3 = []
q_col = 'Question Statement - mandatory'
for _, r in df.iterrows():
    q = clean(r.get(q_col, ''))
    if not q:
        continue
    opts = [
        clean(r.get('Option 1', '')),
        clean(r.get('Option 2', '')),
        clean(r.get('Option 3', '')),
        clean(r.get('Option 4', ''))
    ]
    try:
        correct = int(r.get('Correct option', 1))
    except:
        correct = 1
    mcq3.append({'question': q, 'options': opts, 'correct': correct})
print(f"Unit3 MCQ count: {len(mcq3)}")

# ==============================
# UNIT 1 PASSAGE
# ==============================
df = pd.read_excel('Unit-1 Passage.xls', engine='xlrd', sheet_name='Option 1')
df.columns = df.columns.str.strip()
print("Unit1 Passage cols:", list(df.columns))

# The actual passage text column
passage_col = 'Passage Text - only for passage based questions'
q_col = 'Question Statement'
opt_cols = ['option 1', 'option 2', 'option 3', 'option 4']
ans_col = 'Correct option'

passages1 = {}
current_passage = None
for _, r in df.iterrows():
    p_text = clean(r.get(passage_col, ''))
    if p_text:
        current_passage = p_text
    if current_passage is None:
        continue
    if current_passage not in passages1:
        passages1[current_passage] = []
    q = clean(r.get(q_col, ''))
    if not q:
        continue
    opts = [clean(r.get(c, '')) for c in opt_cols]
    try:
        correct = int(r.get(ans_col, 1))
    except:
        correct = 1
    passages1[current_passage].append({'question': q, 'options': opts, 'correct': correct})

passage1_list = [{'passage': p, 'questions': qs} for p, qs in passages1.items() if p and qs]
print(f"Unit1 passages: {len(passage1_list)}")
for p in passage1_list:
    print(f"  - {p['passage'][:80]}... ({len(p['questions'])} qs)")

# ==============================
# UNIT 2 PASSAGE
# ==============================
df = pd.read_excel('Unit -2 passage.xls', engine='xlrd', sheet_name='Option 1')
df.columns = df.columns.str.strip()

passage_col = 'Passage Text - only for passage based questions'
q_col = 'Question Statement - mandatory (statement delivered to the candidate)'
opt_cols = ['Option-1', 'Option-2', 'Option-3', 'Option-4']
ans_col = 'Correct option'

passages2 = {}
current_passage = None
for _, r in df.iterrows():
    p_text = clean(r.get(passage_col, ''))
    if p_text:
        current_passage = p_text
    if current_passage is None:
        continue
    if current_passage not in passages2:
        passages2[current_passage] = []
    q = clean(r.get(q_col, ''))
    if not q:
        continue
    opts = [clean(r.get(c, '')) for c in opt_cols]
    try:
        correct = int(r.get(ans_col, 1))
    except:
        correct = 1
    passages2[current_passage].append({'question': q, 'options': opts, 'correct': correct})

passage2_list = [{'passage': p, 'questions': qs} for p, qs in passages2.items() if p and qs]
print(f"Unit2 passages: {len(passage2_list)}")
for p in passage2_list:
    print(f"  - {p['passage'][:80]}... ({len(p['questions'])} qs)")

# ==============================
# UNIT 3 PASSAGE
# ==============================
df = pd.read_excel('Unit -3 Passage.xls', engine='xlrd', sheet_name='Option 1')
df.columns = df.columns.str.strip()
print("Unit3 Passage cols:", list(df.columns))

q_col = 'Question Statement'
opt_cols = ['Option 1', 'Option 2', 'Option 3', 'Option 4']
ans_col = 'Correct choice - mandatory'

# Unit 3 passages - the passage text might be embedded in the question type or there's no passage text column
# group all under one
passages3_questions = []
for _, r in df.iterrows():
    q = clean(r.get(q_col, ''))
    if not q:
        continue
    opts = [clean(r.get(c, '')) for c in opt_cols]
    try:
        correct = int(r.get(ans_col, 1))
    except:
        correct = 1
    passages3_questions.append({'question': q, 'options': opts, 'correct': correct})

passages3 = [{'passage': 'Read the following passage carefully and answer the questions below.', 'questions': passages3_questions}]
print(f"Unit3 passage questions: {len(passages3_questions)}")

# ==============================
# Save all data
# ==============================
all_data = {
    'unit1': {'mcq': mcq1, 'passages': passage1_list},
    'unit2': {'mcq': mcq2, 'passages': passage2_list},
    'unit3': {'mcq': mcq3, 'passages': passages3}
}

with open('quiz_data.json', 'w', encoding='utf-8') as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print("\nDone! quiz_data.json written.")
print(f"Unit1: {len(mcq1)} MCQ, {len(passage1_list)} passage groups")
print(f"Unit2: {len(mcq2)} MCQ, {len(passage2_list)} passage groups")
print(f"Unit3: {len(mcq3)} MCQ, {len(passages3)} passage groups")
