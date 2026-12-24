html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MARITEST Vol. 1B — Full English Randomized Maritime Assessment</title>
  <style>
    :root {
      --bg-dark: #060d1f;
      --bg-card: #0f1b33;
      --bg-card-hover: #162646;
      --border: #1e335c;
      --cyan: #38bdf8;
      --emerald: #10b981;
      --amber: #f59e0b;
      --red: #ef4444;
      --text: #f1f5f9;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; }
    body {
      background: radial-gradient(circle at top right, #0c1f3d, var(--bg-dark) 60%);
      color: var(--text);
      min-height: 100vh;
      line-height: 1.5;
    }
    /* 48-Hour Auto-Expire Banner */
    #sessionBanner {
      display: none;
      background: linear-gradient(90deg, #d97706, #f59e0b);
      color: #020617;
      text-align: center;
      padding: 8px 14px;
      font-size: 13px;
      font-weight: 700;
      position: sticky;
      top: 0;
      z-index: 1000;
      box-shadow: 0 2px 10px rgba(0,0,0,0.4);
    }
    /* Expire Overlay */
    #expireOverlay {
      display: none;
      position: fixed;
      inset: 0;
      background: radial-gradient(circle at center, #0f172a, #020617);
      z-index: 99999;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 24px;
    }
    #expireOverlay .expire-box {
      max-width: 500px;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 36px 28px;
      box-shadow: 0 20px 50px rgba(0,0,0,0.6);
    }
    /* Login Modal */
    #loginModal {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(2, 6, 23, 0.85);
      z-index: 9000;
      align-items: center;
      justify-content: center;
      padding: 20px;
      backdrop-filter: blur(4px);
    }
    .modal-card {
      width: 100%;
      max-width: 420px;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 28px;
      box-shadow: 0 20px 45px rgba(0,0,0,0.5);
    }
    .modal-card h2 { color: var(--cyan); margin-bottom: 6px; font-size: 22px; }
    .modal-card p { color: var(--muted); font-size: 13px; margin-bottom: 18px; }
    .form-group { margin-bottom: 14px; }
    .form-group label { display: block; font-size: 12px; color: var(--muted); margin-bottom: 5px; font-weight: 600; }
    .form-group input, .form-group select {
      width: 100%;
      padding: 10px 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: #071226;
      color: var(--text);
      font-size: 14px;
    }
    /* Header / Nav */
    header {
      background: rgba(10, 20, 42, 0.9);
      border-bottom: 1px solid var(--border);
      padding: 14px 24px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }
    .brand { display: flex; align-items: center; gap: 12px; }
    .brand-logo {
      width: 40px; height: 40px; border-radius: 10px;
      background: linear-gradient(135deg, #0284c7, #38bdf8);
      display: grid; place-items: center; font-weight: 900; color: #020617; font-size: 18px;
    }
    .brand-title h1 { font-size: 20px; letter-spacing: 1px; color: #fff; }
    .brand-title span { font-size: 11px; color: var(--cyan); display: block; }
    .nav-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
    .btn {
      border: 1px solid var(--border);
      background: var(--bg-card);
      color: var(--text);
      padding: 8px 14px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
      font-weight: 600;
      transition: 0.2s;
    }
    .btn:hover { background: var(--bg-card-hover); border-color: var(--cyan); }
    .btn-primary { background: #0284c7; border-color: #38bdf8; color: #fff; }
    .btn-primary:hover { background: #0369a1; }
    .btn-success { background: #059669; border-color: #10b981; color: #fff; }
    .btn-success:hover { background: #047857; }
    .btn-amber { background: #d97706; border-color: #f59e0b; color: #020617; }
    .btn-sm { padding: 5px 10px; font-size: 12px; }
    /* Container */
    main { max-width: 1180px; margin: 0 auto; padding: 24px 18px 60px; }
    .view { display: none; }
    .view.active { display: block; }
    /* Hero / Stats */
    .hero {
      background: linear-gradient(135deg, rgba(14, 165, 233, 0.12), rgba(15, 27, 51, 0.9));
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 24px;
      margin-bottom: 24px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
    }
    .hero h2 { font-size: 24px; margin-bottom: 6px; }
    .hero p { color: var(--muted); font-size: 14px; max-width: 700px; }
    .voice-control-strip {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 16px;
      margin-bottom: 20px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }
    .voice-control-strip label { font-size: 13px; font-weight: 600; color: var(--cyan); }
    .voice-control-strip select {
      padding: 7px 12px; border-radius: 8px; border: 1px solid var(--border);
      background: #071226; color: var(--text); font-size: 13px;
    }
    .stats-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-bottom: 24px; }
    .stat-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }
    .stat-card .label { font-size: 12px; color: var(--muted); }
    .stat-card .val { font-size: 26px; font-weight: 800; color: var(--cyan); margin-top: 4px; }
    /* Level Sections */
    .level-block { margin-bottom: 26px; }
    .level-header {
      display: flex; align-items: center; justify-content: space-between;
      margin-bottom: 12px; border-left: 4px solid var(--cyan); padding-left: 12px;
    }
    .level-header h3 { font-size: 17px; }
    .level-header span { font-size: 12px; color: var(--muted); }
    .tracks-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 12px; }
    .track-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px;
      cursor: pointer;
      transition: 0.2s;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
    }
    .track-card:hover { transform: translateY(-2px); border-color: var(--cyan); background: var(--bg-card-hover); }
    .track-card .badge {
      display: inline-block; font-size: 10px; font-weight: 700; padding: 2px 7px; border-radius: 99px;
      background: rgba(56, 189, 248, 0.15); color: var(--cyan); width: fit-content;
    }
    .track-card .badge.ready { background: rgba(16, 185, 129, 0.18); color: #34d399; }
    .track-card h4 { font-size: 14px; }
    .track-card p { font-size: 12px; color: var(--muted); }
    .track-card .meta { display: flex; justify-content: space-between; font-size: 11px; color: var(--amber); margin-top: 4px; }
    /* Quiz Simulator */
    .quiz-top {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 18px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
    }
    .timer { font-size: 20px; font-weight: 800; color: var(--amber); font-variant-numeric: tabular-nums; }
    .quiz-layout { display: grid; grid-template-columns: 1fr 270px; gap: 16px; }
    @media (max-width: 820px) { .quiz-layout { grid-template-columns: 1fr; } }
    .question-box {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
    }
    .q-meta { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }
    .pill { font-size: 11px; padding: 3px 9px; border-radius: 6px; background: #162646; color: var(--cyan); font-weight: 600; }
    .pill.shuffle { background: rgba(16, 185, 129, 0.15); color: #34d399; }
    .audio-bar {
      background: #071226;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 14px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
    }
    .audio-bar select {
      padding: 5px 8px; border-radius: 6px; border: 1px solid var(--border);
      background: var(--bg-card); color: var(--text); font-size: 12px;
    }
    .q-text { font-size: 17px; font-weight: 600; margin-bottom: 16px; }
    .options-list { display: flex; flex-direction: column; gap: 10px; margin-bottom: 18px; }
    .opt-btn {
      text-align: left;
      padding: 12px 14px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: #09152b;
      color: var(--text);
      cursor: pointer;
      font-size: 14px;
      transition: 0.15s;
    }
    .opt-btn:hover { border-color: var(--cyan); background: #102344; }
    .opt-btn.selected { border-color: var(--cyan); background: rgba(56, 189, 248, 0.2); font-weight: 600; }
    .glossary-box {
      display: none;
      background: rgba(245, 158, 11, 0.1);
      border: 1px dashed var(--amber);
      border-radius: 10px;
      padding: 12px;
      margin-bottom: 16px;
      font-size: 13px;
      color: #fde68a;
    }
    .glossary-box.show { display: block; }
    .q-footer { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px; padding-top: 12px; border-top: 1px solid var(--border); }
    .nav-panel {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      height: fit-content;
    }
    .nav-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin: 12px 0 16px; }
    .nav-num {
      padding: 7px 0;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #071226;
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }
    .nav-num.answered { background: #0284c7; color: #fff; border-color: #38bdf8; }
    .nav-num.current { outline: 2px solid var(--amber); color: #fff; }
    /* Results */
    .result-hero {
      text-align: center;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 28px;
      margin-bottom: 20px;
    }
    .score-big { font-size: 56px; font-weight: 900; color: var(--emerald); }
    .review-item {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      margin-bottom: 12px;
    }
    .review-item.correct { border-left: 4px solid var(--emerald); }
    .review-item.wrong { border-left: 4px solid var(--red); }
    /* SMCP Library */
    .lib-controls { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 16px; }
    .lib-controls input, .lib-controls select {
      padding: 9px 12px; border-radius: 8px; border: 1px solid var(--border);
      background: var(--bg-card); color: var(--text); font-size: 14px;
    }
    .lib-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px; }
    .lib-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }
    .lib-card h4 { color: var(--cyan); font-size: 15px; margin-bottom: 6px; }
    .lib-card p { font-size: 13px; color: var(--muted); margin-bottom: 8px; }
    footer {
      text-align: center;
      padding: 22px 16px;
      color: var(--muted);
      font-size: 12px;
      border-top: 1px solid var(--border);
      margin-top: 40px;
    }
    footer strong { color: var(--cyan); }
  </style>
</head>
<body>

  <!-- 48-Hour Auto-Expire Banner (Active only on Web/GitHub; Bypassed on file://) -->
  <div id="sessionBanner">
    ⏳ MARITEST Vol. 1B Free Trial Active — Time Remaining: <span id="sessionCountdown">--:--:--</span> | Created by Rafael Sukirno, CE
  </div>

  <!-- 48-Hour Expired Overlay -->
  <div id="expireOverlay">
    <div class="expire-box">
      <div style="font-size:44px;margin-bottom:10px;">🔒</div>
      <h1 style="font-size:26px;color:#38bdf8;margin-bottom:10px;">Free Trial Session Has Expired</h1>
      <p style="color:#94a3b8;font-size:14px;margin-bottom:18px;">
        The 48-hour trial access for <b>MARITEST Vol. 1B</b> has ended. Please contact the administrator to request an extension or access for the next batch.
      </p>
      <div style="padding-top:14px;border-top:1px solid #1e335c;font-size:12px;color:#cbd5e1;">
        Created by: <strong style="color:#38bdf8;">Rafael Sukirno, CE</strong><br/>
        Marine Engineering · Electrical · Electronics · Automation · Hydraulic &amp; Pneumatic
      </div>
    </div>
  </div>

  <!-- Member Login Modal -->
  <div id="loginModal">
    <div class="modal-card">
      <h2>MARITEST Member Login</h2>
      <p>Enter your name, academy/company, and access code to track your randomized assessment scores.</p>
      <div class="form-group">
        <label>Full Name</label>
        <input type="text" id="loginName" placeholder="e.g., Budi Santoso" />
      </div>
      <div class="form-group">
        <label>Maritime Academy / Company</label>
        <input type="text" id="loginOrg" placeholder="e.g., PIP / Poltekpel / Shipping Company" />
      </div>
      <div class="form-group">
        <label>Access Code (Default: MEIL2026)</label>
        <input type="password" id="loginPin" placeholder="Enter access code..." />
      </div>
      <div id="loginError" style="color:#ef4444;font-size:12px;margin-bottom:10px;display:none;"></div>
      <div style="display:flex;gap:8px;justify-content:flex-end;">
        <button class="btn" onclick="closeLogin()">Cancel</button>
        <button class="btn btn-primary" onclick="submitLogin()">Sign In</button>
      </div>
    </div>
  </div>

  <!-- Header -->
  <header>
    <div class="brand">
      <div class="brand-logo">M</div>
      <div class="brand-title">
        <h1>MARITEST Vol. 1B</h1>
        <span>Full English · Randomized Questions &amp; Choices · Male/Female Voice · Rafael Sukirno, CE</span>
      </div>
    </div>
    <div class="nav-actions">
      <button class="btn" onclick="showView('dashboardView')">Dashboard</button>
      <button class="btn" onclick="showView('libraryView')">SMCP Library</button>
      <button class="btn" onclick="showView('historyView')">Score History</button>
      <button class="btn btn-amber" id="memberBtn" onclick="openLogin()">Member Login</button>
    </div>
  </header>

  <main>
    <!-- DASHBOARD VIEW -->
    <section id="dashboardView" class="view active">
      <div class="hero">
        <div>
          <h2>Full English Randomized Maritime Assessment</h2>
          <p>
            <strong>Vol. 1B Edition</strong> features a <strong>brand-new expanded question bank</strong> different from Vol. 1A, automatic <strong>question &amp; option shuffling (randomization)</strong> every attempt, and selectable <strong>Male (Engine Room default) / Female speaker voices</strong>. Developed by <strong>Rafael Sukirno, CE</strong>.
          </p>
        </div>
        <button class="btn btn-primary" onclick="startTrack(1, 1)">Start Randomized Test (Lv 1)</button>
      </div>

      <!-- Global Voice Selection Strip -->
      <div class="voice-control-strip">
        <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
          <label for="voiceGenderSelect">🎙️ Speaker Voice (Engine Room Audio):</label>
          <select id="voiceGenderSelect" onchange="syncVoiceSelect(this.value)">
            <option value="male" selected>Male Voice (Default — Engine Room)</option>
            <option value="female">Female Voice (Clear Briefing)</option>
          </select>
        </div>
        <button class="btn btn-sm" onclick="speakText('Engine room standby. All parameters normal.', 1.0)">🔊 Test Speaker Voice</button>
      </div>

      <div class="stats-row">
        <div class="stat-card">
          <div class="label">Tests Completed</div>
          <div class="val" id="statTests">0</div>
        </div>
        <div class="stat-card">
          <div class="label">Average Score</div>
          <div class="val" id="statAvg">0%</div>
        </div>
        <div class="stat-card">
          <div class="label">Highest Score</div>
          <div class="val" id="statBest">0%</div>
        </div>
        <div class="stat-card">
          <div class="label">Member Status</div>
          <div class="val" id="statUser" style="font-size:16px;color:#f59e0b;margin-top:10px;">Guest</div>
        </div>
      </div>

      <div id="levelsContainer"></div>
    </section>

    <!-- QUIZ SIMULATOR VIEW -->
    <section id="quizView" class="view">
      <div class="quiz-top">
        <div>
          <strong id="quizTitle" style="color:var(--cyan);font-size:16px;">Level 1 · Track 1</strong>
          <div id="quizProgressText" style="font-size:12px;color:var(--muted);">Question 1 of 20</div>
        </div>
        <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;">
          <button class="btn btn-sm" id="teacherModeBtn" onclick="toggleGlossary()">Glossary Note (ID): OFF</button>
          <div class="timer" id="quizTimer">20:00</div>
          <button class="btn btn-success btn-sm" onclick="finishTest()">Submit &amp; Score</button>
        </div>
      </div>

      <div class="quiz-layout">
        <div class="question-box">
          <div class="q-meta">
            <span class="pill" id="qCategory">Listening</span>
            <span class="pill" id="qPillar">Pillar 1: Mechanical</span>
            <span class="pill" id="qLevelBadge">Basic</span>
            <span class="pill shuffle">🔀 Shuffled Order</span>
          </div>

          <div class="audio-bar" id="audioBar">
            <button class="btn btn-primary btn-sm" onclick="playAudio(1.0)">▶ Play (1.0x)</button>
            <button class="btn btn-sm" onclick="playAudio(0.8)">🐢 Slow (0.8x)</button>
            <button class="btn btn-sm" onclick="stopAudio()">■ Stop</button>
            <select id="quizVoiceSelect" onchange="syncVoiceSelect(this.value)" title="Select Speaker Gender">
              <option value="male" selected>👨 Male Voice</option>
              <option value="female">👩 Female Voice</option>
            </select>
          </div>

          <div class="q-text" id="qText">Loading question...</div>

          <div class="glossary-box" id="glossaryBox">
            <strong>📘 Technical Term Note (Bantuan Istilah):</strong>
            <div id="glossaryContent" style="margin-top:4px;"></div>
          </div>

          <div class="options-list" id="optionsList"></div>

          <div class="q-footer">
            <button class="btn" id="prevBtn" onclick="prevQuestion()">← Previous</button>
            <div style="display:flex;gap:8px;">
              <button class="btn btn-primary" id="nextBtn" onclick="nextQuestion()">Next →</button>
              <button class="btn btn-success" id="finishBtn" style="display:none;" onclick="finishTest()">✓ Submit &amp; Score</button>
            </div>
          </div>
        </div>

        <aside class="nav-panel">
          <strong style="font-size:13px;">Question Navigator</strong>
          <div class="nav-grid" id="navGrid"></div>
          <div style="font-size:12px;color:var(--muted);margin-bottom:10px;">
            Answered: <span id="answeredCount" style="color:var(--emerald);font-weight:700;">0</span> / <span id="totalCount">20</span>
          </div>
          <button class="btn btn-success" style="width:100%;" onclick="finishTest()">Submit &amp; Score Now</button>
          <button class="btn" style="width:100%;margin-top:8px;" onclick="exitQuiz()">Back to Dashboard</button>
        </aside>
      </div>
    </section>

    <!-- RESULTS VIEW -->
    <section id="resultView" class="view">
      <div class="result-hero">
        <div style="font-size:13px;color:var(--muted);margin-bottom:6px;" id="resultSubtitle">MARITEST Vol. 1B Result</div>
        <div class="score-big" id="resultScore">0%</div>
        <div id="resultStatus" style="font-size:16px;font-weight:700;margin:6px 0 14px;">—</div>
        <div id="resultSummary" style="font-size:13px;color:var(--muted);margin-bottom:18px;"></div>
        <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;">
          <button class="btn btn-primary" onclick="retakeSameTrack()">🔀 Retake (Re-Shuffle)</button>
          <button class="btn" onclick="showView('dashboardView')">Back to Dashboard</button>
          <button class="btn" onclick="showView('historyView')">Score History</button>
        </div>
      </div>
      <h3 style="margin-bottom:12px;">Answer Review &amp; STCW / SMCP Explanation</h3>
      <div id="reviewContainer"></div>
    </section>

    <!-- LIBRARY VIEW -->
    <section id="libraryView" class="view">
      <h2 style="margin-bottom:6px;">IMO SMCP &amp; Technical Phrase Library</h2>
      <p style="color:var(--muted);font-size:14px;margin-bottom:16px;">Listen to standard marine engineering &amp; ETO phrases using your selected Male/Female speaker voice.</p>
      <div class="lib-controls">
        <input type="text" id="libSearch" placeholder="Search phrase or keyword..." oninput="renderLibrary()" style="min-width:240px;" />
        <select id="libFilter" onchange="renderLibrary()">
          <option value="all">All Categories</option>
          <option value="Engine Room">Engine Room Operations</option>
          <option value="Emergency">Emergency &amp; Safety</option>
          <option value="ETO & Electrical">ETO &amp; Electrical</option>
          <option value="Automation">Control &amp; Automation</option>
        </select>
      </div>
      <div class="lib-grid" id="libGrid"></div>
    </section>

    <!-- HISTORY VIEW -->
    <section id="historyView" class="view">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;">
        <h2>Score History &amp; Progress</h2>
        <button class="btn btn-sm" onclick="clearHistory()">Clear History</button>
      </div>
      <div id="historyContainer"></div>
    </section>
  </main>

  <footer>
    <strong>MARITEST Vol. 1B</strong> · Full English Randomized Simulator · Developed by <strong>Rafael Sukirno, CE</strong><br/>
    <em>Understand the System. Control the Machine. Master the Technology.</em>
  </footer>

  <script>
    // =========================================================================
    // 1. 48-HOUR AUTO-EXPIRE (WEB ONLY; BYPASSED ON LOCAL FILE://)
    // =========================================================================
    (function () {
      if (location.protocol === 'file:') return;
      const EXPIRE_TIME = new Date('2026-12-26T09:48:00+07:00').getTime();
      const banner = document.getElementById('sessionBanner');
      const countdown = document.getElementById('sessionCountdown');
      const overlay = document.getElementById('expireOverlay');
      function checkSession() {
        const diff = EXPIRE_TIME - Date.now();
        if (diff <= 0) {
          banner.style.display = 'none';
          overlay.style.display = 'flex';
          document.body.style.overflow = 'hidden';
          return;
        }
        banner.style.display = 'block';
        const h = String(Math.floor(diff / 3600000)).padStart(2, '0');
        const m = String(Math.floor((diff % 3600000) / 60000)).padStart(2, '0');
        const s = String(Math.floor((diff % 60000) / 1000)).padStart(2, '0');
        countdown.textContent = `${h}h ${m}m ${s}s`;
      }
      checkSession();
      setInterval(checkSession, 1000);
    })();

    // =========================================================================
    // 2. SPEAKER VOICE SELECTION (MALE DEFAULT FOR ENGINE ROOM / FEMALE OPTION)
    // =========================================================================
    let selectedGender = 'male';
    let availableVoices = [];

    function loadVoices() {
      if ('speechSynthesis' in window) {
        availableVoices = window.speechSynthesis.getVoices();
      }
    }
    loadVoices();
    if ('speechSynthesis' in window && window.speechSynthesis.onvoiceschanged !== undefined) {
      window.speechSynthesis.onvoiceschanged = loadVoices;
    }

    function syncVoiceSelect(gender) {
      selectedGender = gender;
      const gSel = document.getElementById('voiceGenderSelect');
      const qSel = document.getElementById('quizVoiceSelect');
      if (gSel) gSel.value = gender;
      if (qSel) qSel.value = gender;
    }

    function getBestVoice(gender) {
      if (!availableVoices.length) loadVoices();
      const enVoices = availableVoices.filter(v => v.lang && v.lang.toLowerCase().startsWith('en'));
      if (!enVoices.length) return null;

      const maleKeywords = ['david', 'daniel', 'george', 'mark', 'james', 'guy', 'richard', 'alex', 'fred', 'male', 'arthur', 'oliver', 'ryan'];
      const femaleKeywords = ['zira', 'hazel', 'susan', 'catherine', 'aria', 'samantha', 'karen', 'moira', 'tessa', 'fiona', 'victoria', 'female', 'jenny', 'sonia'];

      const targets = gender === 'male' ? maleKeywords : femaleKeywords;
      for (const kw of targets) {
        const match = enVoices.find(v => v.name.toLowerCase().includes(kw));
        if (match) return match;
      }
      return enVoices[0];
    }

    function speakText(text, rate = 1.0) {
      if (!('speechSynthesis' in window)) {
        alert('Your browser does not support Web Speech API.');
        return;
      }
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      const voice = getBestVoice(selectedGender);
      if (voice) {
        u.voice = voice;
        u.lang = voice.lang;
      } else {
        u.lang = 'en-GB';
      }
      // Subtle pitch tuning fallback so male always sounds deeper & female clearer
      u.pitch = selectedGender === 'male' ? 0.85 : 1.12;
      u.rate = rate;
      window.speechSynthesis.speak(u);
    }

    function playAudio(rate) {
      const text = activeQuestions[currentIndex]?.audio;
      if (!text) return;
      speakText(text, rate);
    }
    function stopAudio() {
      if ('speechSynthesis' in window) window.speechSynthesis.cancel();
    }

    // =========================================================================
    // 3. FISHER-YATES RANDOMIZER (SHUFFLES QUESTIONS & MULTIPLE CHOICE OPTIONS)
    // =========================================================================
    function shuffleArray(arr) {
      const a = [...arr];
      for (let i = a.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [a[i], a[j]] = [a[j], a[i]];
      }
      return a;
    }

    function prepareRandomizedQuestions(sourceList) {
      return shuffleArray(sourceList).map(item => {
        const indexedOpts = item.opts.map((text, idx) => ({ text, isCorrect: idx === item.ans }));
        const shuffledOpts = shuffleArray(indexedOpts);
        return {
          ...item,
          opts: shuffledOpts.map(o => o.text),
          ans: shuffledOpts.findIndex(o => o.isCorrect)
        };
      });
    }

    // =========================================================================
    // 4. EXPANDED SMCP & TECHNICAL LIBRARY (VOL. 1B)
    // =========================================================================
    const LIBRARY_DATA = [
      { cat: "Engine Room", en: "Confirm main engine lubrication oil sump level is normal before starting.", id: "Konfirmasi level oli di sump mesin induk normal sebelum start." },
      { cat: "Engine Room", en: "Change over fuel oil service tank from Heavy Fuel Oil to Marine Gas Oil.", id: "Pindahkan tangki bahan bakar dari HFO ke MGO." },
      { cat: "Engine Room", en: "Blow through the main engine indicator cocks before turning gear engagement.", id: "Tiup/buang kotoran melalui indicator cock sebelum engaging turning gear." },
      { cat: "Engine Room", en: "Verify sea chest suction valve is fully open prior to starting the cooling pump.", id: "Pastikan katup isap sea chest terbuka penuh sebelum menyalakan pompa pendingin." },
      { cat: "Emergency", en: "Scavenge air box fire detected in cylinder number four. Reduce RPM immediately.", id: "Terdeteksi kebakaran scavenge air box silinder no. 4. Turunkan RPM segera." },
      { cat: "Emergency", en: "Activate the CO2 flooding alarm and evacuate the engine room immediately.", id: "Aktifkan alarm pelepasan CO2 dan evakuasi kamar mesin segera." },
      { cat: "Emergency", en: "Bilge well high-level alarm active in the forward engine room.", id: "Alarm level tinggi got (bilge) aktif di kamar mesin bagian depan." },
      { cat: "ETO & Electrical", en: "Isolate the circuit breaker and apply Lockout Tagout before maintenance.", id: "Isolasi circuit breaker dan pasang Lockout/Tagout (LOTO) sebelum perawatan." },
      { cat: "ETO & Electrical", en: "Measure phase-to-phase voltage across terminals U, V, and W.", id: "Ukur tegangan antar-fasa pada terminal U, V, dan W." },
      { cat: "ETO & Electrical", en: "The shore power phase sequence indicator shows reversed rotation.", id: "Indikator urutan fasa listrik darat menunjukkan arah putaran terbalik." },
      { cat: "Automation", en: "Recalibrate the exhaust gas thermocouple sensor on cylinder three.", id: "Kalibrasi ulang sensor thermocouple gas buang pada silinder tiga." },
      { cat: "Automation", en: "Verify the PLC digital input LED illuminates when the float switch trips.", id: "Pastikan LED input digital PLC menyala saat float switch aktif." }
    ];

    // =========================================================================
    // 5. NEW EXPANDED QUESTION BANK — VOL. 1B (DIFFERENT FROM VOL. 1A)
    // =========================================================================
    const Q_L1_B = [
      { cat: "Listening", pillar: "Pillar 1: Mechanical", audio: "Chief, the main engine turning gear is still engaged. Do not start the engine.", q: "What warning did the speaker give?", opts: ["Increase engine speed immediately", "Do not start the engine because the turning gear is still engaged", "Open the fuel oil quick closing valve", "Start the ballast pump"], ans: 1, exp: "Starting a marine engine with the turning gear engaged will cause catastrophic mechanical damage to the flywheel and gear.", gloss: "Turning gear = Alat pemutar poros engkol perlahan saat perawatan." },
      { cat: "Vocabulary", pillar: "Pillar 1: Mechanical", audio: "", q: "Which device removes water and solid sludge from fuel oil or lubricating oil using centrifugal force?", opts: ["Air compressor", "Purifier / Centrifugal separator", "Heat exchanger", "Fresh water generator"], ans: 1, exp: "A purifier spins at high RPM to separate water and heavy impurities from oil.", gloss: "Purifier = Separator sentrifugal pemisah air & lumpur dari oli/BBM." },
      { cat: "Time & Numbers", pillar: "Pillar 2: Electrical", audio: "Shore connection frequency is fifty hertz, line voltage four hundred volts.", q: "What electrical supply values were reported for shore power?", opts: ["60 Hz, 440 V", "50 Hz, 400 V", "50 Hz, 220 V", "60 Hz, 380 V"], ans: 1, exp: "'Fifty hertz' = 50 Hz; 'four hundred volts' = 400 V.", gloss: "Shore connection = Koneksi listrik dari darat saat kapal sandar." },
      { cat: "Vocabulary", pillar: "Pillar 2: Electrical", audio: "", q: "Which safety procedure ensures electrical equipment cannot be accidentally energized during maintenance?", opts: ["Auto-synchronizing", "Lockout / Tagout (LOTO)", "Preferential tripping", "Load shedding"], ans: 1, exp: "LOTO physically locks the breaker open and attaches a warning tag identifying the worker.", gloss: "LOTO = Kunci fisik & label peringatan saat perbaikan listrik." },
      { cat: "Listening", pillar: "Pillar 6: Fluid Power", audio: "Open the bilge suction valve for the port side engine room well.", q: "Which valve should be opened?", opts: ["Starboard sea chest valve", "Port side engine room bilge suction valve", "Fuel oil transfer valve", "Fresh water expansion valve"], ans: 1, exp: "'Port side' means the left side of the vessel facing forward.", gloss: "Port = Kiri; Starboard = Kanan." },
      { cat: "Grammar", pillar: "Pillar 1: Mechanical", audio: "", q: "The engineers ___ overhauling the cylinder head since 08:00 hours.", opts: ["have been", "has been", "is being", "was"], ans: 0, exp: "Plural subject 'The engineers' with 'since' requires present perfect continuous: 'have been'.", gloss: "Overhauling = Pembongkaran & perbaikan menyeluruh komponen mesin." },
      { cat: "Vocabulary", pillar: "Pillar 3: Electronics", audio: "", q: "Which temperature sensor consists of two dissimilar metals joined together to generate a small voltage?", opts: ["Thermocouple", "Bourdon tube", "Sight glass", "Float switch"], ans: 0, exp: "Thermocouples (such as Type K) are rugged and commonly measure high exhaust gas temperatures.", gloss: "Thermocouple = Sensor suhu gas buang berbasis dua logam berbeda." },
      { cat: "Time & Numbers", pillar: "Pillar 1: Mechanical", audio: "Exhaust gas temperature on cylinder number five is three hundred and eighty degrees Celsius.", q: "Which cylinder and temperature were reported?", opts: ["Cylinder 5, 380°C", "Cylinder 4, 308°C", "Cylinder 5, 280°C", "Cylinder 3, 380°C"], ans: 0, exp: "'Cylinder number five' = Cylinder 5; 'three hundred and eighty' = 380°C.", gloss: "Exhaust gas temperature = Suhu gas buang tiap silinder." },
      { cat: "Listening", pillar: "Pillar 7: Protection", audio: "High level alarm activated in the sludge tank. Stop the purifier discharge immediately.", q: "What immediate action is requested?", opts: ["Start the bow thruster", "Stop the purifier discharge immediately", "Drain the drinking water tank", "Close the funnel dampers"], ans: 1, exp: "Stopping the discharge prevents sludge tank overflow and engine room pollution.", gloss: "Sludge tank = Tangki penampung limbah lumpur oli/BBM." },
      { cat: "Vocabulary", pillar: "Pillar 6: Fluid Power", audio: "", q: "Which valve allows fluid to flow in one direction only and prevents backflow?", opts: ["Non-return valve (Check valve)", "Globe valve", "Needle valve", "Ball valve"], ans: 0, exp: "A non-return (check) valve automatically prevents reverse fluid flow.", gloss: "Non-return valve = Katup satu arah pencegah aliran balik." },
      { cat: "Grammar", pillar: "Pillar 2: Electrical", audio: "", q: "Before touching any busbar, you must ___ that the circuit is completely dead.", opts: ["verify", "verifying", "verified", "verifies"], ans: 0, exp: "Modal verb 'must' is always followed by the base infinitive verb 'verify'.", gloss: "Dead circuit = Rangkaian sudah benar-benar tidak bertegangan." },
      { cat: "Vocabulary", pillar: "Pillar 5: Actuation", audio: "", q: "Which device protects hydraulic pipelines from excessive pressure by opening to dump oil back to the tank?", opts: ["Pressure relief valve", "Thermometer", "Flow indicator", "Coupling"], ans: 0, exp: "A pressure relief valve opens at a set pressure limit to protect pumps and hoses from bursting.", gloss: "Relief valve = Katup pengaman pelepas tekanan berlebih." },
      { cat: "Listening", pillar: "Pillar 2: Electrical", audio: "Phase sequence on the shore power box is reversed. Do not close the main breaker.", q: "Why must the shore power breaker stay open?", opts: ["Voltage is too low", "Phase sequence is reversed, which would make 3-phase motors spin backward", "Frequency is 60 Hz", "The cable is too short"], ans: 1, exp: "Reversed phase rotation causes pumps, fans, and compressors to run in the wrong direction.", gloss: "Phase sequence = Urutan fasa RST / L1-L2-L3." },
      { cat: "Vocabulary", pillar: "Pillar 1: Mechanical", audio: "", q: "Which heat exchanger transfers heat from engine fresh cooling water to seawater?", opts: ["Central cooler / Heat exchanger", "Air receiver", "Oily water separator", "Economizer"], ans: 0, exp: "Sea water cools the fresh water inside a plate or shell-and-tube heat exchanger.", gloss: "Heat exchanger = Alat penukar panas (cooler)." },
      { cat: "Time & Numbers", pillar: "Pillar 6: Fluid Power", audio: "Control air pressure has dropped to five point five bar.", q: "What is the current control air pressure?", opts: ["0.55 bar", "5.5 bar", "15.5 bar", "55 bar"], ans: 1, exp: "'Five point five bar' = 5.5 bar, slightly below typical 7 bar control air pressure.", gloss: "Control air = Udara bertekanan untuk sistem pneumatik/kontrol." },
      { cat: "Vocabulary", pillar: "Pillar 4: Automation", audio: "", q: "Which switch detects liquid level in a bilge well or tank using a buoyant object?", opts: ["Float switch", "Limit switch", "Toggle switch", "Selector switch"], ans: 0, exp: "A float switch rises or falls with liquid level to open or close an alarm/pump contact.", gloss: "Float switch = Sakelar pelampung pendeteksi level cairan." },
      { cat: "Reading", pillar: "Pillar 7: Protection", audio: "", q: "Read: 'Oily Water Separator overboard valve must remain locked closed when inside a Special Area.' Where must the valve stay locked?", opts: ["Only during dry-dock", "When sailing inside a Special Area", "Whenever the generator runs", "During bunkering only"], ans: 1, exp: "MARPOL Annex I strictly regulates oily water discharge inside Special Areas.", gloss: "Overboard valve = Katup pembuangan ke laut." },
      { cat: "Grammar", pillar: "Pillar 4: Automation", audio: "", q: "The alarm buzzer will stop as soon as the watchkeeper ___ the Acknowledge button.", opts: ["presses", "pressed", "pressing", "will press"], ans: 0, exp: "Time clauses starting with 'as soon as' use simple present ('presses') to refer to the future.", gloss: "Watchkeeper = Perwira/masinis jaga." },
      { cat: "Vocabulary", pillar: "Pillar 2: Electrical", audio: "", q: "Which portable instrument measures AC current without disconnecting the wire?", opts: ["Clamp meter", "Ohmmeter", "Barometer", "Hydrometer"], ans: 0, exp: "A clamp meter senses the magnetic field around a single conductor to measure current safely.", gloss: "Clamp meter = Tang ampere." },
      { cat: "Listening", pillar: "Pillar 1: Mechanical", audio: "Change over the lube oil duplex filter and clean the dirty element.", q: "What maintenance task was ordered?", opts: ["Replace the main engine piston", "Switch the duplex lube oil filter to the clean side and clean the dirty cartridge", "Pump out the sewage tank", "Paint the deck cranes"], ans: 1, exp: "Duplex filters allow one side to remain in service while the other element is cleaned.", gloss: "Duplex filter = Saringan ganda (bisa dipindah tanpa mematikan mesin)." }
    ];

    const Q_L2_B = [
      { cat: "Listening", pillar: "Pillar 7: Protection", audio: "Scavenge air box fire detected in unit three. Slow down and monitor exhaust temperatures closely.", q: "Which unit has a scavenge air box fire?", opts: ["Unit 1", "Unit 2", "Unit 3", "Unit 6"], ans: 2, exp: "Scavenge fires occur when unburned fuel/oil accumulates and ignites inside the scavenge space.", gloss: "Scavenge air box = Ruang udara bilas mesin 2-tak." },
      { cat: "Vocabulary", pillar: "Pillar 1: Mechanical", audio: "", q: "Why is a 'Sea Chest' fitted with a strainer box before the seawater cooling pump?", opts: ["To increase salt content", "To trap marine debris and protect cooling pumps and heat exchangers from blockage", "To store drinking water", "To heat the seawater"], ans: 1, exp: "Sea strainers prevent plastic, seaweed, and shellfish from entering cooling systems.", gloss: "Sea chest = Kotak masuk air laut di bawah garis air kapal." },
      { cat: "Reading", pillar: "Pillar 2: Electrical", audio: "", q: "A 3-phase induction motor hums loudly and fails to start while drawing very high current. What is the most probable electrical fault?", opts: ["Single phasing (one fuse blown or loose phase)", "Battery charger off", "High insulation resistance", "Normal standby condition"], ans: 0, exp: "Single phasing removes one phase, preventing starting torque and causing rapid overheating.", gloss: "Single phasing = Kehilangan salah satu fasa pada motor 3-fasa." },
      { cat: "Time & Numbers", pillar: "Pillar 1: Mechanical", audio: "Fuel oil viscosity at the main engine inlet is twelve centistokes.", q: "What fuel oil viscosity was reported?", opts: ["2 cSt", "12 cSt", "20 cSt", "120 cSt"], ans: 1, exp: "'Twelve centistokes' = 12 cSt, the typical target injection viscosity for Heavy Fuel Oil.", gloss: "Viscosity = Kekentalan bahan bakar (diukur dalam cSt)." },
      { cat: "Vocabulary", pillar: "Pillar 4: Automation", audio: "", q: "What is the purpose of an 'Interlock' circuit on a generator Air Circuit Breaker?", opts: ["Increase engine RPM", "Prevent unsafe operations such as closing an ACB out of phase or onto a dead short", "Mute fire alarms", "Charge emergency batteries"], ans: 1, exp: "Electrical/mechanical interlocks block hazardous switching actions automatically.", gloss: "Interlock = Sistem pengunci pengaman logika." },
      { cat: "Grammar", pillar: "Pillar 6: Fluid Power", audio: "", q: "If the hydraulic oil level drops too low, air ___ into the suction line causing cavitation.", opts: ["will be drawn", "was drawn", "drawing", "draws"], ans: 0, exp: "First conditional passive voice: 'will be drawn'.", gloss: "Cavitation = Terbentuknya gelembung udara/uap yang merusak pompa." },
      { cat: "Listening", pillar: "Pillar 3: Electronics", audio: "The exhaust gas thermocouple on cylinder two shows an open circuit reading.", q: "What is wrong with the cylinder two thermocouple?", opts: ["It is reading 500°C", "Its circuit is open (broken wire or loose terminal)", "Its coolant is leaking", "Its bearing is worn"], ans: 1, exp: "Open circuit indicates a disconnected or broken sensor wire.", gloss: "Open circuit = Rangkaian terputus." },
      { cat: "Vocabulary", pillar: "Pillar 2: Electrical", audio: "", q: "What does a 'Zero Volt / Dead Bus' relay allow during a total blackout recovery?", opts: ["Allows the first available generator to close onto the de-energized busbar without synchronizing", "Locks out all generators forever", "Starts the cargo crane", "Opens the quick closing valves"], ans: 0, exp: "Synchronizing is impossible against a dead busbar; dead-bus interlock permits safe first-breaker closure.", gloss: "Dead bus = Busbar utama tanpa tegangan sama sekali (blackout)." }
    ];

    const Q_L3_B = [
      { cat: "Reading", pillar: "Pillar 2: Electrical", audio: "", q: "During a megger test on a 440V motor, you obtain a reading of 0.3 MΩ. What should be the immediate action?", opts: ["Start the motor immediately", "Do NOT energize; inspect for moisture, dry/clean windings, and re-test", "Replace the main switchboard", "Bypass the thermal overload relay"], ans: 1, exp: "0.3 MΩ is below the safe minimum threshold (typically ≥ 1 MΩ) and risks short circuit or winding burnout.", gloss: "Energize = Memberi tegangan listrik ke peralatan." },
      { cat: "Listening", pillar: "Pillar 1: Mechanical", audio: "Crankcase pressure is rising and white smoke is coming from the breather pipe. Suspect piston blow-by.", q: "What mechanical issue is indicated?", opts: ["Turbocharger overspeed", "Piston blow-by past worn or broken piston rings", "Fresh water leak", "Blocked air filter"], ans: 1, exp: "Hot combustion gases leaking past piston rings pressurize the crankcase and create oil mist/smoke.", gloss: "Blow-by = Kebocoran gas pembakaran melewati ring piston ke crankcase." },
      { cat: "Vocabulary", pillar: "Pillar 4: Automation", audio: "", q: "Why is 'Hysteresis' (deadband) programmed into a pressure switch controlling an air compressor?", opts: ["To make the compressor stop permanently", "To prevent rapid, repetitive start/stop cycling around the setpoint", "To increase electrical resistance", "To bypass safety valves"], ans: 1, exp: "Deadband keeps start and stop pressures separated (e.g., start at 22 bar, stop at 30 bar) to avoid short-cycling.", gloss: "Deadband / Hysteresis = Selisih rentang tekanan cut-in dan cut-out." },
      { cat: "Reading", pillar: "Pillar 6: Fluid Power", audio: "", q: "A hydraulic steering gear pump develops normal pressure when idle, but loses pressure under load. Which internal fault is most likely?", opts: ["Excessive internal leakage past worn pump seals or relief valve seat", "Broken battery charger", "Dirty bridge window", "Loose lamp bulb"], ans: 0, exp: "High internal slip/leakage allows oil to bypass under pressure load.", gloss: "Internal leakage = Kebocoran dalam di antara seal/katup hidrolik." },
      { cat: "Grammar", pillar: "Pillar 7: Protection", audio: "", q: "Were the emergency generator to fail during sea trials, the battery bank ___ essential lighting.", opts: ["would supply", "will supply", "supplied", "supplies"], ans: 0, exp: "Inverted second conditional ('Were + S + to V') takes 'would + base verb'.", gloss: "Sea trials = Uji coba pelayaran kapal." },
      { cat: "Vocabulary", pillar: "Pillar 3: Electronics", audio: "", q: "What is the role of a 'Flyback Diode' connected across a DC relay or solenoid coil?", opts: ["Increase coil heat", "Suppress destructive high-voltage inductive kickback when the coil de-energizes", "Convert AC to 3-phase", "Measure current in amps"], ans: 1, exp: "A flyback diode safely dissipates inductive energy and protects PLC transistor outputs.", gloss: "Inductive kickback = Lonjakan tegangan balik saat kumparan diputus." },
      { cat: "Listening", pillar: "Pillar 2: Electrical", audio: "Generator two is experiencing hunting during parallel operation. Check the governor gain and damping.", q: "What does 'hunting' mean in generator operation?", opts: ["Searching for spare parts", "Rhythmic, unstable oscillation of engine speed and electrical load", "Smooth constant load sharing", "Total blackout"], ans: 1, exp: "Hunting is caused by unstable governor PID/gain tuning or mechanical fuel linkage play.", gloss: "Hunting = Putaran/beban generator berayun naik-turun tidak stabil." },
      { cat: "Vocabulary", pillar: "Pillar 5: Actuation", audio: "", q: "On a Pneumatic Control Valve, what converts a 4–20 mA signal into a proportional 0.2–1.0 bar air signal?", opts: ["I/P Converter (Current-to-Pressure transducer)", "Check valve", "Transformer", "Circuit breaker"], ans: 0, exp: "An I/P converter bridges electronic PLC/controller outputs to pneumatic valve positioners.", gloss: "I/P Converter = Pengubah sinyal arus (4–20 mA) ke tekanan udara (0.2–1.0 bar)." }
    ];

    const Q_L4_B = [
      { cat: "Reading", pillar: "Pillar 7: Protection", audio: "", q: "During a PSC inspection, an inspector asks why a 'Quick Closing Valve' wire is tied open with a wooden wedge. What is the correct regulatory assessment?", opts: ["Acceptable temporary measure", "Major detainable deficiency violating SOLAS safety requirements", "Normal harbor practice", "Only relevant for passenger ships"], ans: 1, exp: "Disabling Quick Closing Valves prevents remote fuel isolation during an engine room fire and is a serious detainable deficiency.", gloss: "Detainable deficiency = Temuan pelanggaran berat yang bisa menahan kapal." },
      { cat: "Listening", pillar: "Pillar 1: Mechanical", audio: "Main engine shows black exhaust smoke, rising exhaust temperatures, and low scavenge air pressure. Suspect turbocharger fouling.", q: "What performance fault is described?", opts: ["Healthy combustion", "Insufficient combustion air due to fouled turbocharger/air cooler", "Excessive lube oil level", "High battery voltage"], ans: 1, exp: "Low scavenge pressure starves cylinders of oxygen, causing incomplete combustion (black smoke) and high exhaust temps.", gloss: "Fouling = Penumpukan jelaga/kotoran pada turbocharger atau air cooler." },
      { cat: "Vocabulary", pillar: "Pillar 4: Automation", audio: "", q: "What is 'Blackout Recovery' vs 'Dead Ship Start' under Class rules?", opts: ["Both require shore power", "Dead Ship Start restores propulsion and power from a completely cold ship using only emergency air/batteries/emergency generator", "They have no regulatory difference", "Dead Ship Start only tests navigation lights"], ans: 1, exp: "SOLAS requires ships to demonstrate Dead Ship Start capability without external shore assistance.", gloss: "Dead Ship Start = Menghidupkan kembali kapal dari kondisi mati total tanpa bantuan luar." },
      { cat: "Reading", pillar: "Pillar 2: Electrical", audio: "", q: "When paralleling two generators of equal kW rating, why must both share the same voltage droop and speed droop settings?", opts: ["To turn off the AMS", "To ensure proportional sharing of both active (kW) and reactive (kVAR) loads automatically", "To stop the emergency generator", "To reduce engine cooling water"], ans: 1, exp: "Matched droop characteristics prevent circulating currents and uneven thermal/mechanical loading.", gloss: "Droop = Karakteristik penurunan frekuensi/tegangan saat beban naik." },
      { cat: "Grammar", pillar: "Pillar 7: Protection", audio: "", q: "Not only ___ the fire pump start automatically, but the remote dampers also closed within seconds.", opts: ["did", "was", "has", "is"], ans: 0, exp: "Sentence-initial 'Not only' requires inversion with auxiliary 'did' in past simple.", gloss: "Remote dampers = Katup udara ventilasi kamar mesin jarak jauh." },
      { cat: "Vocabulary", pillar: "Pillar 3: Electronics", audio: "", q: "Why are 'UPS' (Uninterruptible Power Supply) units installed for ECR automation computers and alarm servers?", opts: ["To run the bow thruster", "To bridge momentary blackout gaps and prevent data loss or PLC reboot during power transfer", "To heat fuel oil", "To charge starting air bottles"], ans: 1, exp: "UPS units maintain clean, continuous power during generator changeover or blackout events.", gloss: "UPS = Catu daya cadangan sementara tanpa jeda saat listrik padam." },
      { cat: "Reading", pillar: "Pillar 6: Fluid Power", audio: "", q: "In an Electro-Hydraulic Steering Gear, what must be tested before every departure under SOLAS Chapter V?", opts: ["Galley oven temperature", "Main & auxiliary steering gear, remote/local control, communication with Bridge, and rudder angle indicators", "Anchor chain paint color", "Cabin television"], ans: 1, exp: "Mandatory pre-departure steering gear checks must be completed within 12 hours before sailing and logged.", gloss: "Pre-departure check = Pemeriksaan wajib sebelum kapal bertolak." },
      { cat: "Listening", pillar: "Pillar 7: Protection", audio: "Class surveyor requires evidence that the Oily Water Separator 15 PPM alarm stops overboard discharge automatically.", q: "What must happen when simulated oil content exceeds 15 PPM?", opts: ["The 3-way diverting valve switches back to the bilge holding tank and stops overboard discharge", "Overboard discharge doubles", "Main engine shuts down", "All cabin lights turn off"], ans: 0, exp: "MARPOL requires an automatic stopping device / 3-way valve returning oily water to bilge/slop tank above 15 ppm.", gloss: "15 PPM = Batas maksimal kandungan minyak dalam air buangan ke laut." }
    ];

    const LEVELS = [
      { id: 1, name: "Level 1: Basic (Foundation)", desc: "Vol. 1B New Bank · Shuffled questions & options · Daily engine room & SMCP", badge: "Basic" },
      { id: 2, name: "Level 2: Intermediate (Operational)", desc: "Junior Engineer / ATT III & ETO Cadet · Alarms, interlocks & diagnostics", badge: "Intermediate" },
      { id: 3, name: "Level 3: Advanced (Management)", desc: "2nd Engineer / ATT II & ETO Officer · Megger, blow-by, PID & I/P converters", badge: "Advanced" },
      { id: 4, name: "Level 4: Expert (Mastery)", desc: "Chief Engineer / ATT I & Senior ETO · PSC, Dead Ship Start & MARPOL 15 PPM", badge: "Expert" }
    ];

    const TRACK_LABELS = [
      "Track 1: Randomized Core",
      "Track 2: Mechanical & Fluids",
      "Track 3: Electrical & ETO",
      "Track 4: Control & Automation",
      "Track 5: Safety & SMCP Drill"
    ];

    function getSourceBank(lvl) {
      if (lvl === 1) return Q_L1_B;
      if (lvl === 2) return Q_L2_B;
      if (lvl === 3) return Q_L3_B;
      return Q_L4_B;
    }

    // =========================================================================
    // 6. STATE & STORAGE (SEPARATE KEY FOR VOL 1B)
    // =========================================================================
    let currentMember = JSON.parse(localStorage.getItem('maritest_member') || 'null');
    let history = JSON.parse(localStorage.getItem('maritest_v1b_history') || '[]');
    let activeTrack = null;
    let activeQuestions = [];
    let currentIndex = 0;
    let userAnswers = [];
    let timerInterval = null;
    let timeLeft = 0;
    let showGlossary = false;

    function showView(id) {
      document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
      document.getElementById(id).classList.add('active');
      if (id === 'dashboardView') renderDashboard();
      if (id === 'libraryView') renderLibrary();
      if (id === 'historyView') renderHistory();
    }

    function openLogin() { document.getElementById('loginModal').style.display = 'flex'; }
    function closeLogin() { document.getElementById('loginModal').style.display = 'none'; }
    function submitLogin() {
      const name = document.getElementById('loginName').value.trim();
      const org = document.getElementById('loginOrg').value.trim();
      const pin = document.getElementById('loginPin').value.trim();
      const err = document.getElementById('loginError');
      if (!name || !org) {
        err.textContent = "Full Name and Academy/Company are required.";
        err.style.display = 'block';
        return;
      }
      if (pin !== 'MEIL2026') {
        err.textContent = "Invalid access code. Use MEIL2026.";
        err.style.display = 'block';
        return;
      }
      err.style.display = 'none';
      currentMember = { name, org };
      localStorage.setItem('maritest_member', JSON.stringify(currentMember));
      updateMemberUI();
      closeLogin();
    }
    function updateMemberUI() {
      const btn = document.getElementById('memberBtn');
      const statUser = document.getElementById('statUser');
      if (currentMember) {
        btn.textContent = currentMember.name;
        statUser.textContent = currentMember.name;
      } else {
        btn.textContent = "Member Login";
        statUser.textContent = "Guest";
      }
    }

    function renderDashboard() {
      updateMemberUI();
      document.getElementById('statTests').textContent = history.length;
      if (history.length > 0) {
        const avg = Math.round(history.reduce((a, b) => a + b.score, 0) / history.length);
        const best = Math.max(...history.map(h => h.score));
        document.getElementById('statAvg').textContent = avg + '%';
        document.getElementById('statBest').textContent = best + '%';
      } else {
        document.getElementById('statAvg').textContent = '0%';
        document.getElementById('statBest').textContent = '0%';
      }

      const container = document.getElementById('levelsContainer');
      container.innerHTML = '';
      LEVELS.forEach(lvl => {
        const block = document.createElement('div');
        block.className = 'level-block';
        const qLen = getSourceBank(lvl.id).length;
        let cardsHtml = '';
        for (let t = 1; t <= 5; t++) {
          const key = `V1B_L${lvl.id}T${t}`;
          const bestEntry = history.filter(h => h.trackKey === key).sort((a, b) => b.score - a.score)[0];
          cardsHtml += `
            <div class="track-card" onclick="startTrack(${lvl.id}, ${t})">
              <div>
                <span class="badge ${t === 1 ? 'ready' : ''}">${lvl.badge} · 🔀 Random</span>
                <h4 style="margin-top:8px;">${TRACK_LABELS[t - 1]}</h4>
                <p>${qLen} shuffled Qs · ${qLen === 20 ? '20' : '10'} min</p>
              </div>
              <div class="meta">
                <span>${bestEntry ? 'Best: ' + bestEntry.score + '%' : 'Not attempted'}</span>
                <span>Start →</span>
              </div>
            </div>
          `;
        }
        block.innerHTML = `
          <div class="level-header">
            <div>
              <h3>${lvl.name}</h3>
              <span>${lvl.desc}</span>
            </div>
          </div>
          <div class="tracks-grid">${cardsHtml}</div>
        `;
        container.appendChild(block);
      });
    }

    function startTrack(lvl, trk) {
      activeTrack = { lvl, trk, key: `V1B_L${lvl}T${trk}`, name: `Level ${lvl} · ${TRACK_LABELS[trk - 1]}` };
      // Randomize both question order and multiple-choice options order every single start
      activeQuestions = prepareRandomizedQuestions(getSourceBank(lvl));
      userAnswers = new Array(activeQuestions.length).fill(null);
      currentIndex = 0;
      timeLeft = activeQuestions.length === 20 ? 20 * 60 : 10 * 60;
      showGlossary = false;
      document.getElementById('teacherModeBtn').textContent = 'Glossary Note (ID): OFF';
      document.getElementById('quizTitle').textContent = activeTrack.name;
      document.getElementById('totalCount').textContent = activeQuestions.length;

      showView('quizView');
      renderQuestion();
      renderNavGrid();

      if (timerInterval) clearInterval(timerInterval);
      updateTimerDisplay();
      timerInterval = setInterval(() => {
        timeLeft--;
        updateTimerDisplay();
        if (timeLeft <= 0) finishTest();
      }, 1000);
    }

    function retakeSameTrack() {
      if (activeTrack) startTrack(activeTrack.lvl, activeTrack.trk);
      else showView('dashboardView');
    }

    function updateTimerDisplay() {
      const m = String(Math.floor(Math.max(0, timeLeft) / 60)).padStart(2, '0');
      const s = String(Math.max(0, timeLeft) % 60).padStart(2, '0');
      document.getElementById('quizTimer').textContent = `${m}:${s}`;
    }

    function renderQuestion() {
      stopAudio();
      const q = activeQuestions[currentIndex];
      document.getElementById('quizProgressText').textContent = `Question ${currentIndex + 1} of ${activeQuestions.length}`;
      document.getElementById('qCategory').textContent = q.cat;
      document.getElementById('qPillar').textContent = q.pillar;
      document.getElementById('qLevelBadge').textContent = LEVELS[activeTrack.lvl - 1].badge;
      document.getElementById('qText').textContent = `${currentIndex + 1}. ${q.q}`;

      const audioBar = document.getElementById('audioBar');
      audioBar.style.display = q.audio ? 'flex' : 'none';

      const glossBox = document.getElementById('glossaryBox');
      document.getElementById('glossaryContent').textContent = q.gloss || q.exp;
      glossBox.classList.toggle('show', showGlossary);

      const optsList = document.getElementById('optionsList');
      optsList.innerHTML = '';
      q.opts.forEach((opt, i) => {
        const btn = document.createElement('button');
        btn.className = 'opt-btn' + (userAnswers[currentIndex] === i ? ' selected' : '');
        btn.textContent = `${String.fromCharCode(65 + i)}. ${opt}`;
        btn.onclick = () => selectOption(i);
        optsList.appendChild(btn);
      });

      document.getElementById('prevBtn').disabled = currentIndex === 0;
      const isLast = currentIndex === activeQuestions.length - 1;
      document.getElementById('nextBtn').style.display = isLast ? 'none' : 'inline-block';
      document.getElementById('finishBtn').style.display = isLast ? 'inline-block' : 'none';
      renderNavGrid();
    }

    function selectOption(i) { userAnswers[currentIndex] = i; renderQuestion(); }
    function prevQuestion() { if (currentIndex > 0) { currentIndex--; renderQuestion(); } }
    function nextQuestion() { if (currentIndex < activeQuestions.length - 1) { currentIndex++; renderQuestion(); } }

    function renderNavGrid() {
      const grid = document.getElementById('navGrid');
      grid.innerHTML = '';
      let answered = 0;
      activeQuestions.forEach((_, idx) => {
        if (userAnswers[idx] !== null) answered++;
        const b = document.createElement('button');
        b.className = 'nav-num' + (userAnswers[idx] !== null ? ' answered' : '') + (idx === currentIndex ? ' current' : '');
        b.textContent = idx + 1;
        b.onclick = () => { currentIndex = idx; renderQuestion(); };
        grid.appendChild(b);
      });
      document.getElementById('answeredCount').textContent = answered;
    }

    function toggleGlossary() {
      showGlossary = !showGlossary;
      document.getElementById('teacherModeBtn').textContent = `Glossary Note (ID): ${showGlossary ? 'ON' : 'OFF'}`;
      document.getElementById('glossaryBox').classList.toggle('show', showGlossary);
    }

    function exitQuiz() {
      stopAudio();
      if (timerInterval) clearInterval(timerInterval);
      showView('dashboardView');
    }

    function finishTest() {
      stopAudio();
      if (timerInterval) { clearInterval(timerInterval); timerInterval = null; }
      let correct = 0;
      activeQuestions.forEach((q, idx) => { if (userAnswers[idx] === q.ans) correct++; });
      const score = Math.round((correct / activeQuestions.length) * 100);
      const passed = score >= 80;

      const entry = {
        date: new Date().toLocaleString('en-GB'),
        trackKey: activeTrack.key,
        trackName: activeTrack.name,
        user: currentMember ? `${currentMember.name} (${currentMember.org})` : 'Guest',
        correct,
        total: activeQuestions.length,
        score
      };
      history.unshift(entry);
      localStorage.setItem('maritest_v1b_history', JSON.stringify(history));

      document.getElementById('resultSubtitle').textContent = `${activeTrack.name} · ${entry.user}`;
      const scoreEl = document.getElementById('resultScore');
      scoreEl.textContent = `${score}%`;
      scoreEl.style.color = passed ? 'var(--emerald)' : score >= 60 ? 'var(--amber)' : 'var(--red)';
      document.getElementById('resultStatus').textContent = passed
        ? '✅ Competent (Ready for STCW / Industry Assessment)'
        : '⚠️ Needs Additional Practice (Target Passing Score ≥ 80%)';
      document.getElementById('resultSummary').textContent = `You answered ${correct} out of ${activeQuestions.length} randomized questions correctly.`;

      const rev = document.getElementById('reviewContainer');
      rev.innerHTML = '';
      activeQuestions.forEach((q, idx) => {
        const ua = userAnswers[idx];
        const isOk = ua === q.ans;
        const div = document.createElement('div');
        div.className = 'review-item ' + (isOk ? 'correct' : 'wrong');
        div.innerHTML = `
          <div style="font-size:12px;color:var(--muted);margin-bottom:4px;">${q.cat} · ${q.pillar}</div>
          <div style="font-weight:700;margin-bottom:6px;">${idx + 1}. ${q.q}</div>
          <div style="font-size:13px;margin-bottom:4px;">Your Answer: <strong style="color:${isOk ? '#34d399' : '#f87171'};">${ua !== null ? q.opts[ua] : '(No answer)'}</strong></div>
          ${!isOk ? `<div style="font-size:13px;margin-bottom:4px;">Correct Answer: <strong style="color:#34d399;">${q.opts[q.ans]}</strong></div>` : ''}
          <div style="font-size:12px;color:#cbd5e1;margin-top:6px;">💡 ${q.exp}</div>
          <div style="font-size:11px;color:#fde68a;margin-top:4px;"><em>${q.gloss}</em></div>
        `;
        rev.appendChild(div);
      });

      showView('resultView');
    }

    function renderLibrary() {
      const q = document.getElementById('libSearch').value.toLowerCase();
      const cat = document.getElementById('libFilter').value;
      const grid = document.getElementById('libGrid');
      grid.innerHTML = '';
      LIBRARY_DATA.filter(item =>
        (cat === 'all' || item.cat === cat) &&
        (item.en.toLowerCase().includes(q) || item.id.toLowerCase().includes(q))
      ).forEach(item => {
        const card = document.createElement('div');
        card.className = 'lib-card';
        const safeEn = item.en.replace(/'/g, "\\'");
        card.innerHTML = `
          <span class="pill" style="margin-bottom:8px;display:inline-block;">${item.cat}</span>
          <h4>"${item.en}"</h4>
          <p>${item.id}</p>
          <div style="display:flex;gap:8px;">
            <button class="btn btn-primary btn-sm" onclick="speakText('${safeEn}', 1.0)">▶ 1.0x</button>
            <button class="btn btn-sm" onclick="speakText('${safeEn}', 0.8)">🐢 0.8x</button>
          </div>
        `;
        grid.appendChild(card);
      });
    }

    function renderHistory() {
      const c = document.getElementById('historyContainer');
      if (history.length === 0) {
        c.innerHTML = '<div class="stat-card">No test history yet. Start any randomized track from the Dashboard.</div>';
        return;
      }
      c.innerHTML = history.map(h => `
        <div class="review-item ${h.score >= 80 ? 'correct' : 'wrong'}" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
          <div>
            <strong>${h.trackName}</strong>
            <div style="font-size:12px;color:var(--muted);">${h.date} · ${h.user}</div>
          </div>
          <div style="text-align:right;">
            <div style="font-size:22px;font-weight:800;color:${h.score >= 80 ? 'var(--emerald)' : 'var(--amber)'};">${h.score}%</div>
            <div style="font-size:12px;color:var(--muted);">${h.correct}/${h.total} correct</div>
          </div>
        </div>
      `).join('');
    }

    function clearHistory() {
      if (confirm('Clear all score history for Vol. 1B?')) {
        history = [];
        localStorage.removeItem('maritest_v1b_history');
        renderHistory();
      }
    }

    renderDashboard();
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("MARITEST Vol. 1B ready, size:", len(html_content), "bytes")