// ============================================================
// OE QUIZ — APP LOGIC
// ============================================================

const LETTERS = ['A', 'B', 'C', 'D'];
let currentUnit = 1;
let currentSection = 'mcq';

// Track answers: { unit -> section -> questionId -> { answered, correct } }
const state = {
  1: { mcq: {}, passage: {} },
  2: { mcq: {}, passage: {} },
  3: { mcq: {}, passage: {} }
};

// ---- UNIT / SECTION SWITCHING ----
function switchUnit(u) {
  currentUnit = u;
  document.querySelectorAll('.unit-tab').forEach(t => t.classList.toggle('active', +t.dataset.unit === u));
  renderCurrentView();
  updateSectionTitles();
}

function switchSection(s) {
  currentSection = s;
  document.querySelectorAll('.section-tab').forEach(t => t.classList.toggle('active', t.id === 'tab-' + s));
  document.querySelectorAll('.content-section').forEach(el => el.classList.remove('active'));
  document.getElementById('section-' + s).classList.add('active');
  renderCurrentView();
  updateSectionTitles();
}

function updateSectionTitles() {
  document.getElementById('mcq-title').textContent = `Unit ${currentUnit} — Multiple Choice Questions`;
  document.getElementById('passage-title').textContent = `Unit ${currentUnit} — Passage Based Questions`;
}

function renderCurrentView() {
  if (currentSection === 'mcq') renderMCQ();
  else renderPassage();
  updateScores();
  updateGlobalStats();
}

// ---- RENDER MCQ ----
function renderMCQ() {
  const container = document.getElementById('mcq-container');
  container.innerHTML = '';
  const questions = QUIZ_DATA[`unit${currentUnit}`].mcq;
  questions.forEach((q, idx) => {
    const id = `mcq_${currentUnit}_${idx}`;
    container.appendChild(buildCard(q, idx, id, 'mcq'));
  });
}

// ---- RENDER PASSAGE ----
function renderPassage() {
  const container = document.getElementById('passage-container');
  container.innerHTML = '';
  const passages = QUIZ_DATA[`unit${currentUnit}`].passages;
  passages.forEach((p, pIdx) => {
    const block = document.createElement('div');
    block.className = 'passage-block';

    // Passage text
    const textBox = document.createElement('div');
    textBox.className = 'passage-text-box';
    textBox.innerHTML = `<div class="passage-label">📖 Passage ${pIdx + 1}</div>${escapeHtml(p.passage)}`;
    block.appendChild(textBox);

    // Questions grid
    const grid = document.createElement('div');
    grid.className = 'passage-questions-grid';
    p.questions.forEach((q, qIdx) => {
      const id = `passage_${currentUnit}_${pIdx}_${qIdx}`;
      grid.appendChild(buildCard(q, qIdx, id, 'passage'));
    });
    block.appendChild(grid);
    container.appendChild(block);
  });
}

// ---- BUILD QUESTION CARD ----
function buildCard(q, idx, id, section) {
  const saved = state[currentUnit][section][id];
  const div = document.createElement('div');
  div.className = 'mcq-card';
  div.id = 'card_' + id;
  if (saved) {
    div.classList.add(saved.correct ? 'answered-correct' : 'answered-wrong');
  }

  const resultIcon = document.createElement('span');
  resultIcon.className = 'result-icon';
  resultIcon.textContent = saved ? (saved.correct ? '✅' : '❌') : '';
  div.appendChild(resultIcon);

  const qNum = document.createElement('span');
  qNum.className = 'q-number';
  qNum.textContent = `Q${idx + 1}`;
  div.appendChild(qNum);

  const qText = document.createElement('p');
  qText.className = 'q-text';
  qText.textContent = q.question;
  div.appendChild(qText);

  const optList = document.createElement('div');
  optList.className = 'options-list';

  q.options.forEach((opt, oIdx) => {
    if (!opt) return;
    const btn = document.createElement('button');
    btn.className = 'option-btn';
    btn.id = `opt_${id}_${oIdx}`;
    btn.innerHTML = `<span class="option-letter">${LETTERS[oIdx]}</span>${escapeHtml(opt)}`;
    btn.onclick = () => handleAnswer(id, oIdx + 1, q.correct, q.options, section);

    if (saved) {
      btn.disabled = true;
      const isCorrect = (oIdx + 1) === q.correct;
      const wasChosen = (oIdx + 1) === saved.chosen;
      if (wasChosen && saved.correct) btn.classList.add('correct');
      else if (wasChosen && !saved.correct) btn.classList.add('wrong');
      else if (isCorrect && !saved.correct) btn.classList.add('reveal-correct');
    }
    optList.appendChild(btn);
  });

  div.appendChild(optList);
  return div;
}

// ---- HANDLE ANSWER ----
function handleAnswer(id, chosen, correct, options, section) {
  const isCorrect = chosen === correct;
  state[currentUnit][section][id] = { correct: isCorrect, chosen };

  // Update card
  const card = document.getElementById('card_' + id);
  card.classList.add(isCorrect ? 'answered-correct' : 'answered-wrong');
  card.querySelector('.result-icon').textContent = isCorrect ? '✅' : '❌';

  // Update buttons
  options.forEach((_, oIdx) => {
    const btn = document.getElementById(`opt_${id}_${oIdx}`);
    if (!btn) return;
    btn.disabled = true;
    const isC = (oIdx + 1) === correct;
    const wasC = (oIdx + 1) === chosen;
    if (wasC && isCorrect) btn.classList.add('correct');
    else if (wasC && !isCorrect) btn.classList.add('wrong');
    else if (isC && !isCorrect) btn.classList.add('reveal-correct');
  });

  showToast(isCorrect ? '✅ Correct!' : '❌ Wrong! Correct answer highlighted.', isCorrect);
  updateScores();
  updateGlobalStats();
}

// ---- SCORES ----
function updateScores() {
  ['mcq', 'passage'].forEach(sec => {
    const s = state[currentUnit][sec];
    const total = Object.keys(s).length;
    const correct = Object.values(s).filter(v => v.correct).length;
    document.getElementById(`${sec}-score`).textContent = `Score: ${correct} / ${total}`;
  });
}

function updateGlobalStats() {
  let total = 0, correct = 0;
  [1, 2, 3].forEach(u => {
    ['mcq', 'passage'].forEach(sec => {
      const s = state[u][sec];
      total += Object.keys(s).length;
      correct += Object.values(s).filter(v => v.correct).length;
    });
  });
  document.getElementById('totalAnswered').textContent = `${total} Answered`;
  document.getElementById('totalCorrect').textContent = `${correct} Correct`;
  document.getElementById('totalWrong').textContent = `${total - correct} Wrong`;
}

// ---- RESET ----
function resetSection(section) {
  if (!confirm(`Reset all ${section.toUpperCase()} answers for Unit ${currentUnit}?`)) return;
  state[currentUnit][section] = {};
  renderCurrentView();
}

// ---- TOAST ----
let toastTimer;
function showToast(msg, isCorrect) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = 'toast show ' + (isCorrect ? 'correct-toast' : 'wrong-toast');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.className = 'toast'; }, 2200);
}

// ---- UTILS ----
function escapeHtml(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

// ---- INIT ----
window.addEventListener('DOMContentLoaded', () => {
  updateSectionTitles();
  renderMCQ();
});
