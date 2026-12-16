/**
 * 衛星飛行操作｜測驗與課堂互動後端（綁定試算表）
 * 頁面：?page=quiz（預設）｜?page=wc&key=icebreaker｜?page=poll&key=orbit
 * 簡報讀結果（JSONP）：?action=wc_list|poll_list|quiz_stats&key=...&callback=fn
 */
const SHEET_SCORE = '成績';
const SHEET_WC = '文字雲';
const SHEET_POLL = '投票';

// 正確答案只放在伺服器端，學生端看不到
const ANSWER_KEY = ['A', 'B', 'C', 'B', 'C', 'B', 'A', 'D', 'B', 'A'];

const POLLS = {
  orbit: {
    q: '一顆 561 km 高的低軌衛星，一天大約繞地球幾圈？',
    options: ['約 1 圈', '約 5 圈', '約 15 圈', '約 50 圈']
  }
};

const WORDCLOUDS = {
  icebreaker: '衛星發射成功後，接下來最重要的事是什麼？（輸入一個詞）',
  reflect: '今天這堂課，讓你最意外的一件事？（輸入一個詞）'
};

function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.action) return jsonp_(p, handleAction_(p));
  const page = p.page || 'quiz';
  let t;
  if (page === 'wc' && WORDCLOUDS[p.key]) {
    t = HtmlService.createTemplateFromFile('wc');
    t.key = p.key; t.question = WORDCLOUDS[p.key];
  } else if (page === 'poll' && POLLS[p.key]) {
    t = HtmlService.createTemplateFromFile('poll');
    t.key = p.key; t.poll = POLLS[p.key];
  } else {
    t = HtmlService.createTemplateFromFile('quiz');
  }
  return t.evaluate()
    .setTitle('衛星飛行操作｜課堂互動')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function handleAction_(p) {
  if (p.action === 'wc_list') {
    const counts = {};
    rows_(SHEET_WC).forEach(r => { if (r[1] === p.key) counts[r[2]] = (counts[r[2]] || 0) + 1; });
    return { key: p.key, words: Object.keys(counts).map(w => [w, counts[w]]).sort((a, b) => b[1] - a[1]) };
  }
  if (p.action === 'poll_list') {
    const poll = POLLS[p.key];
    if (!poll) return { error: 'unknown poll' };
    const counts = poll.options.map(() => 0);
    rows_(SHEET_POLL).forEach(r => { if (r[1] === p.key && counts[r[2]] !== undefined) counts[r[2]]++; });
    return { key: p.key, q: poll.q, options: poll.options, counts: counts };
  }
  if (p.action === 'quiz_stats') {
    const scores = rows_(SHEET_SCORE).map(r => Number(r[2])).filter(n => !isNaN(n));
    const avg = scores.length ? scores.reduce((a, b) => a + b, 0) / scores.length : 0;
    return { n: scores.length, avg: Math.round(avg * 10) / 10 };
  }
  return { error: 'unknown action' };
}

/* ===== 給 google.script.run 呼叫 ===== */
function submitQuiz(studentId, answers) {
  const sid = String(studentId || '').trim().toUpperCase();
  if (!/^[A-Z0-9]{4,15}$/.test(sid)) throw new Error('學號格式不正確（4–15 碼英數字）');
  if (!Array.isArray(answers) || answers.length !== ANSWER_KEY.length) throw new Error('請完成全部 10 題');
  const correct = answers.map((a, i) => a === ANSWER_KEY[i]);
  const nRight = correct.filter(Boolean).length;
  const score = nRight * 10;
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const sh = sheet_(SHEET_SCORE, ['提交時間', '學號', '分數', '答對題數', '第幾次作答', 'Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8', 'Q9', 'Q10']);
    const attempt = rows_(SHEET_SCORE).filter(r => String(r[1]) === sid).length + 1;
    sh.appendRow([new Date(), sid, score, nRight, attempt].concat(answers));
    return { score: score, nRight: nRight, correct: correct, key: ANSWER_KEY, attempt: attempt };
  } finally { lock.releaseLock(); }
}

function submitWord(key, word) {
  if (!WORDCLOUDS[key]) throw new Error('未知的題目');
  const w = String(word || '').replace(/[\s<>"'=]/g, '').slice(0, 12);
  if (!w) throw new Error('請輸入文字');
  sheet_(SHEET_WC, ['提交時間', '題目', '詞']).appendRow([new Date(), key, w]);
  return true;
}

function submitVote(key, idx) {
  const poll = POLLS[key];
  if (!poll || !(idx >= 0 && idx < poll.options.length)) throw new Error('選項錯誤');
  sheet_(SHEET_POLL, ['提交時間', '題目', '選項序號', '選項']).appendRow([new Date(), key, idx, poll.options[idx]]);
  return true;
}

/* ===== 工具 ===== */
function sheet_(name, header) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(header);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, header.length).setFontWeight('bold').setBackground('#002B8A').setFontColor('#ffffff');
  }
  return sh;
}

function rows_(name) {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(name);
  if (!sh || sh.getLastRow() < 2) return [];
  return sh.getRange(2, 1, sh.getLastRow() - 1, sh.getLastColumn()).getValues();
}

function jsonp_(p, obj) {
  const cb = /^[A-Za-z_$][\w$]{0,40}$/.test(p.callback || '') ? p.callback : null;
  const body = JSON.stringify(obj);
  return cb
    ? ContentService.createTextOutput(cb + '(' + body + ')').setMimeType(ContentService.MimeType.JAVASCRIPT)
    : ContentService.createTextOutput(body).setMimeType(ContentService.MimeType.JSON);
}

/** 第一次在編輯器執行一次：建立三個工作表 */
function setup() {
  sheet_(SHEET_SCORE, ['提交時間', '學號', '分數', '答對題數', '第幾次作答', 'Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8', 'Q9', 'Q10']);
  sheet_(SHEET_WC, ['提交時間', '題目', '詞']);
  sheet_(SHEET_POLL, ['提交時間', '題目', '選項序號', '選項']);
}
