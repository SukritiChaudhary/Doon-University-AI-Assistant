// Doon University AI Assistant, frontend logic

// ---- Config -------------------------------------------------
// When the page is opened from the backend itself (port 5000, also from a phone on the
// same Wi-Fi) use the same server. When it is opened as a plain file, use localhost.
const API_URL = location.protocol.startsWith("http") && location.port === "5000"
  ? "/chat"
  : "http://127.0.0.1:5000/chat"; // POST { message } -> { reply }
const TIMEOUT_MS = 30000;
const STORE_KEY = "du-chats-v1";
const THEME_KEY = "du-theme";

// Edit these to change the cards on the welcome screen
const SUGGESTIONS = [
  { icon: "cap",    title: "Programmes",     q: "How many UG programmes are there?" },
  { icon: "school", title: "Schools",        q: "How many schools are there?" },
  { icon: "book",   title: "Departments",    q: "How many departments are there?" },
  { icon: "bell",   title: "Latest notices", q: "Show me the latest notices" }
];

// ---- Icons --------------------------------------------------
const ICON = {
  plus: '<path d="M12 5v14M5 12h14"/>',
  send: '<path d="M12 19V5M5 12l7-7 7 7"/>',
  stop: '<rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor"/>',
  panel: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/>',
  moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4 6.5 6.5 0 0 0 20 14.5z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  copy: '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/>',
  check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  retry: '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/>',
  trash: '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 12h10l1-12M9 7V4h6v3"/>',
  down: '<path d="M12 5v14M5 12l7 7 7-7"/>',
  mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
  thumb: '<path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 0 1 2 2v4h6a2 2 0 0 1 2 2l-1.5 7a2 2 0 0 1-2 1.5H7"/>',
  cap: '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.5V16c0 1.5 3 3 6 3s6-1.5 6-3v-4.5"/>',
  school: '<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6"/>',
  book: '<path d="M4 4.5A1.5 1.5 0 0 1 5.5 3H20v15H5.5A1.5 1.5 0 0 0 4 19.5z"/><path d="M4 19.5A1.5 1.5 0 0 0 5.5 21H20v-3"/>',
  bell: '<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7zM10 20a2 2 0 0 0 4 0"/>'
};
const icon = (n, style = "") => `<svg viewBox="0 0 24 24" aria-hidden="true"${style ? ` style="${style}"` : ""}>${ICON[n]}</svg>`;

// ---- Elements -----------------------------------------------
const $ = (id) => document.getElementById(id);
const app = $("app"), chatEl = $("chat"), messagesEl = $("messages"), welcomeEl = $("welcome");
const input = $("userInput"), sendBtn = $("sendBtn"), micBtn = $("micBtn"), historyEl = $("history");
const sidebar = $("sidebar"), scrim = $("scrim"), toBottom = $("toBottom");
const statusBox = $("statusBox"), statusText = $("statusText");

// ---- State --------------------------------------------------
let chats = [];
let current = null;
let busy = false;
let stopped = false;
let stopFn = null;
const mobile = matchMedia("(max-width: 860px)");
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

// ---- Storage ------------------------------------------------
function loadChats() {
  try { chats = JSON.parse(localStorage.getItem(STORE_KEY)) || []; } catch { chats = []; }
}
function saveChats() {
  try { localStorage.setItem(STORE_KEY, JSON.stringify(chats.slice(0, 40))); } catch { /* storage blocked or full */ }
}

// ---- Markdown (small and safe: input is escaped first) -------
function esc(s) {
  return s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}
// Turns both [text](url) and plain https://... addresses into clickable links
const LINK_RE = /\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)|(https?:\/\/[^\s<]+)/g;
function linkify(m, text, mdUrl, bareUrl) {
  const attrs = 'target="_blank" rel="noopener noreferrer"';
  if (mdUrl) return `<a href="${mdUrl}" ${attrs}>${text}</a>`;
  let url = bareUrl, tail = "";
  const cut = url.search(/&(quot|lt|gt);/);          // stop at escaped quote or bracket
  if (cut > -1) { tail = url.slice(cut); url = url.slice(0, cut); }
  const punct = url.match(/[.,;:!?)\]]+$/);          // keep sentence punctuation outside the link
  if (punct) { tail = punct[0] + tail; url = url.slice(0, -punct[0].length); }
  let label = url.replace(/^https?:\/\/(www\.)?/, "");
  if (label.length > 42) label = label.slice(0, 38) + "…";
  return `<a href="${url}" title="${url}" ${attrs}>${label}</a>${tail}`;
}
function inline(s) {
  return esc(s)
    .replace(LINK_RE, linkify)
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/(^|[^*])\*([^*\s][^*]*?)\*/g, "$1<em>$2</em>");
}
function md(src) {
  const out = [];
  let list = null, code = null;
  const close = () => { if (list) { out.push(`</${list}>`); list = null; } };
  for (const line of String(src).split("\n")) {
    if (line.trim().startsWith("```")) {
      if (code === null) { close(); code = []; }
      else { out.push(`<pre><code>${esc(code.join("\n"))}</code></pre>`); code = null; }
      continue;
    }
    if (code !== null) { code.push(line); continue; }
    let m;
    if ((m = line.match(/^\s*[-*•]\s+(.*)/))) {
      if (list !== "ul") { close(); out.push("<ul>"); list = "ul"; }
      out.push(`<li>${inline(m[1])}</li>`);
    } else if ((m = line.match(/^\s*\d+[.)]\s+(.*)/))) {
      if (list !== "ol") { close(); out.push("<ol>"); list = "ol"; }
      out.push(`<li>${inline(m[1])}</li>`);
    } else if ((m = line.match(/^#{1,4}\s+(.*)/))) {
      close(); out.push(`<h4>${inline(m[1])}</h4>`);
    } else if (!line.trim()) {
      close();
    } else {
      close(); out.push(`<p>${inline(line)}</p>`);
    }
  }
  if (code !== null) out.push(`<pre><code>${esc(code.join("\n"))}</code></pre>`);
  close();
  return out.join("");
}

// ---- Rendering ----------------------------------------------
function el(html) {
  const t = document.createElement("template");
  t.innerHTML = html.trim();
  return t.content.firstChild;
}
const fmtTime = (t) => t ? new Date(t).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }) : "";

function addUser(m) {
  const row = el('<div class="msg user"><div class="body"><div class="bubble"></div></div></div>');
  row.querySelector(".bubble").textContent = m.text;
  messagesEl.appendChild(row);
  scrollDown();
}

// Returns a promise that resolves when the reply is fully shown
function addBot(m, { animate = false, last = true } = {}) {
  return new Promise((resolve) => {
    const row = el('<div class="msg bot"><div class="av" aria-hidden="true"><img src="logo.png" alt=""></div><div class="body"><div class="bubble"></div><div class="tools" hidden></div></div></div>');
    const bubble = row.querySelector(".bubble");
    const tools = row.querySelector(".tools");
    messagesEl.appendChild(row);
    let timer = null;

    const finish = () => {
      clearTimeout(timer);
      stopFn = null;
      bubble.innerHTML = md(m.text);
      tools.hidden = false;
      tools.innerHTML =
        `<button class="tool" data-a="copy" type="button">${icon("copy")}Copy</button>` +
        (last ? `<button class="tool" data-a="regen" type="button">${icon("retry")}Regenerate</button>` : "") +
        `<button class="tool" data-a="up" type="button" aria-label="Good answer" aria-pressed="${m.fb === "up"}">${icon("thumb")}</button>` +
        `<button class="tool" data-a="down" type="button" aria-label="Poor answer" aria-pressed="${m.fb === "down"}">${icon("thumb", "transform:rotate(180deg)")}</button>` +
        `<span class="time">${fmtTime(m.t)}</span>`;
      tools.querySelector('[data-a="copy"]').onclick = (e) => copyText(m.text, e.currentTarget);
      const regen = tools.querySelector('[data-a="regen"]');
      if (regen) regen.onclick = regenerate;
      ["up", "down"].forEach((k) => {
        const b = tools.querySelector(`[data-a="${k}"]`);
        b.onclick = () => {
          m.fb = m.fb === k ? null : k;
          tools.querySelectorAll('[data-a="up"],[data-a="down"]').forEach((x) => x.setAttribute("aria-pressed", String(m.fb === x.dataset.a)));
          saveChats();
        };
      });
      scrollDown();
      resolve();
    };

    if (!animate || reduceMotion) { finish(); return; }

    // Reveal the reply progressively, capped to about 1.5 seconds
    stopFn = finish;
    const step = Math.max(2, Math.ceil(m.text.length / 110));
    let i = 0;
    const tick = () => {
      i += step;
      if (i >= m.text.length) { finish(); return; }
      bubble.innerHTML = md(m.text.slice(0, i));
      scrollDown();
      timer = setTimeout(tick, 14);
    };
    tick();
  });
}

function addError(retryText, message) {
  const msg = message || (navigator.onLine
    ? `I couldn't reach the server. Check that the backend is running at ${API_URL}, then try again.`
    : "You appear to be offline. Reconnect to the internet and try again.");
  const row = el(`<div class="msg bot err"><div class="av" aria-hidden="true"><img src="logo.png" alt=""></div><div class="body"><div class="bubble"><p></p></div><div class="tools"><button class="tool" type="button">${icon("retry")}Try again</button></div></div></div>`);
  row.querySelector("p").textContent = msg;
  row.querySelector("button").onclick = () => { row.remove(); ask(retryText); };
  messagesEl.appendChild(row);
  scrollDown();
}

function showTyping() {
  messagesEl.appendChild(el('<div class="msg bot" id="typingRow"><div class="av" aria-hidden="true"><img src="logo.png" alt=""></div><div class="body"><div class="typing" role="status" aria-label="Assistant is typing"><i></i><i></i><i></i></div></div></div>'));
  scrollDown();
}
const hideTyping = () => { const t = $("typingRow"); if (t) t.remove(); };

function renderChat() {
  messagesEl.innerHTML = "";
  const msgs = current ? current.messages : [];
  welcomeEl.hidden = msgs.length > 0;
  msgs.forEach((m, i) => {
    if (m.role === "user") addUser(m);
    else addBot(m, { last: i === msgs.length - 1 });
  });
  $("chatTitle").textContent = current ? current.title : "New chat";
  chatEl.scrollTop = chatEl.scrollHeight;
}

function renderHistory() {
  const q = $("searchInput").value.trim().toLowerCase();
  const list = chats.filter((c) => c.title.toLowerCase().includes(q));
  historyEl.innerHTML = "";
  if (!list.length) {
    historyEl.appendChild(el(`<p class="empty">${chats.length ? "No chats match your search." : "Your chats will appear here."}</p>`));
    return;
  }
  const today = new Date().toDateString();
  let label = "";
  list.forEach((c) => {
    const g = c.created && new Date(c.created).toDateString() === today ? "Today" : "Earlier";
    if (g !== label) { label = g; historyEl.appendChild(el(`<p class="group">${g}</p>`)); }
    const item = el(`<div class="h-item${current && c.id === current.id ? " active" : ""}"><button class="h-title" type="button"></button><button class="h-del" type="button" aria-label="Delete chat">${icon("trash")}</button></div>`);
    const title = item.querySelector(".h-title");
    title.textContent = c.title;
    title.onclick = () => { if (!busy) { current = c; renderChat(); renderHistory(); closeSidebar(); } };
    item.querySelector(".h-del").onclick = () => deleteChat(c.id);
    historyEl.appendChild(item);
  });
}

// ---- Chat actions -------------------------------------------
function newChat() {
  if (busy) return;
  current = null;
  renderChat();
  renderHistory();
  closeSidebar();
  input.focus();
}

function deleteChat(id) {
  if (busy) return;
  chats = chats.filter((c) => c.id !== id);
  if (current && current.id === id) current = null;
  saveChats();
  renderChat();
  renderHistory();
}

function clearAll() {
  if (busy || !chats.length) return;
  if (!confirm("Delete all chats? This cannot be undone.")) return;
  chats = [];
  current = null;
  saveChats();
  renderChat();
  renderHistory();
}

function send(text) {
  text = (text ?? input.value).trim();
  if (!text || busy) return;
  if (!current) {
    current = { id: Date.now().toString(36), created: Date.now(), title: text.length > 42 ? text.slice(0, 42) + "…" : text, messages: [] };
    chats.unshift(current);
  }
  stopVoice(true);
  const m = { role: "user", text, t: Date.now() };
  current.messages.push(m);
  saveChats();
  welcomeEl.hidden = true;
  stripRegen();
  addUser(m);
  $("chatTitle").textContent = current.title;
  input.value = "";
  autosize();
  renderHistory();
  ask(text);
}

// Last few messages before the current question, so follow-ups like "and its fees?" work
function buildHistory() {
  return current.messages
    .slice(0, -1)
    .slice(-6)
    .map((m) => ({ role: m.role === "bot" ? "assistant" : "user", content: m.text }));
}

async function ask(text) {
  busy = true;
  stopped = false;
  updateSend();
  showTyping();
  const ctrl = new AbortController();
  stopFn = () => ctrl.abort();
  const timer = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text, history: buildHistory() }),
      signal: ctrl.signal
    });
    if (!res.ok) throw new Error("Server returned " + res.status);
    const data = await res.json();
    const reply = (data && data.reply) || "Sorry, I couldn't find an answer to that. Try asking in a different way.";
    clearTimeout(timer);
    hideTyping();
    setStatus(true);
    const m = { role: "bot", text: String(reply), t: Date.now() };
    current.messages.push(m);
    saveChats();
    stripRegen();
    await addBot(m, { animate: true });
  } catch (err) {
    hideTyping();
    if (stopped) {
      addError(text, "Response stopped.");
    } else {
      console.error("Doon assistant error:", err);
      setStatus(false);
      addError(text);
    }
  } finally {
    clearTimeout(timer);
    stopFn = null;
    busy = false;
    updateSend();
    input.focus();
  }
}

function stop() {
  stopped = true;
  if (stopFn) stopFn();
}

function stripRegen() {
  document.querySelectorAll('.tool[data-a="regen"]').forEach((b) => b.remove());
}

function regenerate() {
  if (busy || !current) return;
  const msgs = current.messages;
  if (msgs.length && msgs[msgs.length - 1].role === "bot") msgs.pop();
  const lastUser = [...msgs].reverse().find((m) => m.role === "user");
  if (!lastUser) return;
  saveChats();
  renderChat();
  ask(lastUser.text);
}

async function copyText(text, btn) {
  let ok = false;
  try { await navigator.clipboard.writeText(text); ok = true; } catch { /* needs https, use fallback */ }
  if (!ok) {
    const t = document.createElement("textarea");
    t.value = text;
    t.style.cssText = "position:fixed;opacity:0";
    document.body.appendChild(t);
    t.select();
    try { ok = document.execCommand("copy"); } catch { /* ignore */ }
    t.remove();
  }
  if (!ok) return;
  btn.innerHTML = `${icon("check")}Copied`;
  setTimeout(() => { btn.innerHTML = `${icon("copy")}Copy`; }, 1600);
}

// ---- Voice input --------------------------------------------
// Keeps listening through pauses. It stops only when you tap the mic again or send the message.
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
const MAX_EMPTY_RESTARTS = 5;      // gives up after about this many silent restarts
let rec = null, listening = false, wantListening = false, baseText = "", emptyRestarts = 0;

function joinText(a, b) { return [a, b.trim()].filter(Boolean).join(" "); }

function setListening(on) {
  listening = on;
  micBtn.classList.toggle("on", on);
  micBtn.setAttribute("aria-label", on ? "Stop listening" : "Speak your question");
  input.placeholder = on ? "Listening... tap the mic to stop" : "Message the assistant";
}

function stopVoice(discard = false) {
  wantListening = false;
  // abort() throws away words that are still being processed (used when the message is sent)
  if (rec && listening) { try { discard ? rec.abort() : rec.stop(); } catch { /* already stopped */ } }
  setListening(false);
}

if (!SR || !window.isSecureContext) {
  micBtn.hidden = true; // voice input needs https or localhost
} else {
  rec = new SR();
  rec.lang = "en-IN";
  rec.interimResults = true;
  // Phones work better with short sessions that we restart ourselves
  rec.continuous = !matchMedia("(pointer: coarse)").matches;

  rec.onresult = (e) => {
    emptyRestarts = 0;
    let heard = "";
    for (let i = 0; i < e.results.length; i++) heard += e.results[i][0].transcript;
    input.value = joinText(baseText, heard);
    autosize();
    updateSend();
  };

  rec.onerror = (e) => {
    if (["not-allowed", "service-not-allowed", "audio-capture"].includes(e.error)) wantListening = false;
  };

  rec.onend = () => {
    baseText = input.value.trim();
    if (wantListening && emptyRestarts < MAX_EMPTY_RESTARTS) {
      emptyRestarts++;
      try { rec.start(); return; } catch { /* could not restart */ }
    }
    wantListening = false;
    setListening(false);
  };
}

micBtn.onclick = () => {
  if (!rec || busy) return;
  if (wantListening) { stopVoice(); return; }
  baseText = input.value.trim();
  emptyRestarts = 0;
  wantListening = true;
  try { rec.start(); setListening(true); } catch { wantListening = false; }
};

// ---- UI helpers ---------------------------------------------
function setStatus(ok, text) {
  statusBox.classList.toggle("off", !ok);
  statusText.textContent = text || (ok ? "Online" : "Server unreachable");
}
function updateSend() {
  sendBtn.classList.toggle("stop", busy);
  sendBtn.innerHTML = icon(busy ? "stop" : "send");
  sendBtn.setAttribute("aria-label", busy ? "Stop generating" : "Send message");
  sendBtn.disabled = !busy && !input.value.trim();
}
function autosize() {
  input.style.height = "auto";
  input.style.height = Math.min(input.scrollHeight, 160) + "px";
  const n = input.value.length;
  $("count").textContent = n > 400 ? `  ${n}/500` : "";
}
function scrollDown() { requestAnimationFrame(() => { chatEl.scrollTop = chatEl.scrollHeight; }); }

function openSidebar() { sidebar.classList.add("open"); scrim.classList.add("show"); $("menuBtn").setAttribute("aria-expanded", "true"); }
function closeSidebar() {
  if (!mobile.matches) return;
  sidebar.classList.remove("open");
  scrim.classList.remove("show");
  $("menuBtn").setAttribute("aria-expanded", "false");
}
function toggleSidebar() {
  if (mobile.matches) {
    sidebar.classList.contains("open") ? closeSidebar() : openSidebar();
  } else {
    const collapsed = app.classList.toggle("collapsed");
    $("menuBtn").setAttribute("aria-expanded", String(!collapsed));
  }
}

function setTheme(t) {
  document.documentElement.dataset.theme = t;
  $("themeBtn").innerHTML = icon(t === "dark" ? "sun" : "moon");
  try { localStorage.setItem(THEME_KEY, t); } catch { /* ignore */ }
}

// ---- Init ---------------------------------------------------
function init() {
  $("newChatBtn").innerHTML = icon("plus") + "New chat";
  $("clearAllBtn").innerHTML = icon("trash") + "Clear all chats";
  $("menuBtn").innerHTML = icon("panel");
  micBtn.innerHTML = icon("mic");
  toBottom.innerHTML = icon("down");
  updateSend();
  $("menuBtn").setAttribute("aria-expanded", String(!mobile.matches));

  const h = new Date().getHours();
  $("greeting").textContent = h < 12 ? "Good morning" : h < 17 ? "Good afternoon" : "Good evening";

  const chips = $("chips");
  SUGGESTIONS.forEach((s) => {
    const b = el(`<button class="chip" type="button"><span class="ci">${icon(s.icon)}</span><span><b></b><span></span></span></button>`);
    b.querySelector("b").textContent = s.title;
    b.querySelector("span span").textContent = s.q;
    b.onclick = () => send(s.q);
    chips.appendChild(b);
  });

  let theme = null;
  try { theme = localStorage.getItem(THEME_KEY); } catch { /* ignore */ }
  setTheme(theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));

  loadChats();
  renderHistory();
  if (!navigator.onLine) setStatus(false, "Offline");

  $("newChatBtn").onclick = newChat;
  $("clearAllBtn").onclick = clearAll;
  $("searchInput").addEventListener("input", renderHistory);
  $("themeBtn").onclick = () => setTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
  $("menuBtn").onclick = toggleSidebar;
  scrim.onclick = closeSidebar;
  sendBtn.onclick = () => (busy ? stop() : send());
  toBottom.onclick = () => { chatEl.scrollTop = chatEl.scrollHeight; };
  chatEl.addEventListener("scroll", () => {
    toBottom.hidden = chatEl.scrollHeight - chatEl.scrollTop - chatEl.clientHeight < 160;
  });
  input.addEventListener("input", () => { autosize(); updateSend(); });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(); }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeSidebar();
    if (e.key === "/" && !/^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName)) { e.preventDefault(); input.focus(); }
  });
  addEventListener("offline", () => setStatus(false, "Offline"));
  addEventListener("online", () => setStatus(true));
  // On phones keep the layout above the on-screen keyboard
  if (window.visualViewport && matchMedia("(pointer: coarse)").matches) {
    const fit = () => {
      app.style.setProperty("--app-h", visualViewport.height + "px");
      window.scrollTo(0, 0);
      scrollDown();
    };
    visualViewport.addEventListener("resize", fit);
    visualViewport.addEventListener("scroll", () => window.scrollTo(0, 0));
  }
  input.focus();
}
init();
