// ── STATE ──
const state = {
  topic: 'python',
  count: 10,
  questions: [],
  current: 0,
  answers: {},
  timerInterval: null,
  seconds: 0
};

// ── ELEMENTS ──
const screens = {
  home:    document.getElementById('screen-home'),
  quiz:    document.getElementById('screen-quiz'),
  results: document.getElementById('screen-results')
};

// ── SCREEN SWITCH ──
function showScreen(name) {
  Object.values(screens).forEach(s => s.classList.remove('active'));
  screens[name].classList.add('active');
}

// ── LOADING ──
function showLoading() {
  const el = document.createElement('div');
  el.className = 'loading-overlay';
  el.id = 'loading';
  el.innerHTML = '<div class="spinner"></div>';
  document.body.appendChild(el);
}
function hideLoading() {
  document.getElementById('loading')?.remove();
}

// ── HOME SETUP ──
const topicBtns = document.querySelectorAll('.topic-btn');
topicBtns.forEach(btn => {
  btn.addEventListener('click', () => {
    topicBtns.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    state.topic = btn.dataset.topic;
  });
});

const slider  = document.getElementById('q-count');
const countEl = document.getElementById('count-val');
slider.addEventListener('input', () => {
  state.count = parseInt(slider.value);
  countEl.textContent = slider.value;
});

document.getElementById('start-btn').addEventListener('click', startQuiz);

// ── START QUIZ ──
async function startQuiz() {
  showLoading();
  try {
    const res = await fetch('/api/questions', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic: state.topic, count: state.count })
    });
    const data = await res.json();
    state.questions = data.questions;
    state.current   = 0;
    state.answers   = {};
    state.seconds   = 0;

    document.getElementById('quiz-topic-label').textContent =
      state.topic.charAt(0).toUpperCase() + state.topic.slice(1);

    hideLoading();
    showScreen('quiz');
    startTimer();
    renderQuestion();
  } catch (e) {
    hideLoading();
    alert('Failed to load questions. Make sure the server is running.');
  }
}

// ── TIMER ──
function startTimer() {
  clearInterval(state.timerInterval);
  state.timerInterval = setInterval(() => {
    state.seconds++;
    const m = String(Math.floor(state.seconds / 60)).padStart(2, '0');
    const s = String(state.seconds % 60).padStart(2, '0');
    document.getElementById('timer-display').textContent = `⏱ ${m}:${s}`;
  }, 1000);
}

// ── RENDER QUESTION ──
function renderQuestion() {
  const q   = state.questions[state.current];
  const num = state.current + 1;
  const tot = state.questions.length;

  document.getElementById('q-number').textContent = `Q${String(num).padStart(2, '0')}`;
  document.getElementById('q-text').textContent   = q.question;
  document.getElementById('progress-text').textContent = `${num} / ${tot}`;
  document.getElementById('progress-fill').style.width = `${(num / tot) * 100}%`;

  const letters = ['A', 'B', 'C', 'D'];
  const grid    = document.getElementById('options-grid');
  grid.innerHTML = '';

  q.options.forEach((opt, i) => {
    const btn = document.createElement('button');
    btn.className = 'option-btn';
    btn.innerHTML = `<span class="option-letter">${letters[i]}</span><span>${opt}</span>`;
    btn.addEventListener('click', () => selectAnswer(i));
    grid.appendChild(btn);
  });

  const nextBtn = document.getElementById('next-btn');
  nextBtn.disabled = true;
  document.getElementById('next-label').textContent =
    state.current === tot - 1 ? 'Submit Quiz →' : 'Next →';

  // Re-animate card
  const card = document.getElementById('question-card');
  card.style.animation = 'none';
  card.offsetHeight; // reflow
  card.style.animation = '';
}

// ── SELECT ANSWER ──
function selectAnswer(index) {
  const allBtns = document.querySelectorAll('.option-btn');
  // If already answered, ignore
  if ([...allBtns].some(b => b.classList.contains('selected') || b.classList.contains('correct'))) return;

  state.answers[state.current] = index;

  allBtns.forEach(b => b.disabled = true);
  allBtns[index].classList.add('selected');

  document.getElementById('next-btn').disabled = false;
}

// ── NEXT QUESTION ──
document.getElementById('next-btn').addEventListener('click', () => {
  state.current++;
  if (state.current < state.questions.length) {
    renderQuestion();
  } else {
    submitQuiz();
  }
});

// ── SUBMIT ──
async function submitQuiz() {
  clearInterval(state.timerInterval);
  showLoading();

  try {
    const res = await fetch('/api/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answers: state.answers })
    });
    const data = await res.json();
    hideLoading();
    renderResults(data);
    showScreen('results');
  } catch (e) {
    hideLoading();
    alert('Failed to submit. Please try again.');
  }
}

// ── RENDER RESULTS ──
function renderResults(data) {
  document.getElementById('score-frac').textContent = `${data.score}/${data.total}`;
  document.getElementById('grade-label').textContent = data.grade;
  document.getElementById('stat-correct').textContent = data.score;
  document.getElementById('stat-wrong').textContent   = data.total - data.score;
  document.getElementById('stat-pct').textContent     = `${data.percentage}%`;

  // Animate ring
  const circumference = 427;
  const offset = circumference - (data.percentage / 100) * circumference;
  setTimeout(() => {
    document.getElementById('ring-progress').style.strokeDashoffset = offset;
  }, 200);

  // Colour ring by grade
  const ring = document.getElementById('ring-progress');
  if (data.percentage >= 80)      ring.style.stroke = 'var(--green)';
  else if (data.percentage >= 60) ring.style.stroke = 'var(--accent2)';
  else                            ring.style.stroke = 'var(--red)';

  // Build review list
  const list = document.getElementById('review-list');
  list.innerHTML = '';
  const letters = ['A', 'B', 'C', 'D'];

  data.results.forEach((r, i) => {
    const div = document.createElement('div');
    div.className = `review-item ${r.is_correct ? 'correct' : 'wrong'}`;

    const userAns    = r.user_answer !== null ? letters[r.user_answer] + '. ' + r.options[r.user_answer] : 'Not answered';
    const correctAns = letters[r.correct_answer] + '. ' + r.options[r.correct_answer];

    div.innerHTML = `
      <div class="review-q">Q${i + 1}. ${r.question}</div>
      <div class="review-ans">
        Your answer: <span class="${r.is_correct ? 'correct-ans' : 'wrong-ans'}">${userAns}</span><br>
        ${!r.is_correct ? `Correct: <span class="correct-ans">${correctAns}</span>` : ''}
      </div>
      <div class="review-exp">💡 ${r.explanation}</div>
    `;
    list.appendChild(div);
  });
}

// ── RETRY / HOME ──
document.getElementById('retry-btn').addEventListener('click', startQuiz);
document.getElementById('home-btn').addEventListener('click', () => showScreen('home'));
