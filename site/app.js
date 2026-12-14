// The Python Primer: a list of topics, and the chosen topic's notebook beside it.
// The notebooks run in JupyterLite (in lite/), with Python (Pyodide) in the browser.

const SEEN_KEY = 'python-primer:seen';
const $ = (id) => document.getElementById(id);

const topics = await (await fetch('topics.json')).json();
const workspace = { id: 'my-workspace', file: 'my-workspace.ipynb', title: 'My workspace', number: '' };
const seen = new Set(JSON.parse(localStorage.getItem(SEEN_KEY) || '[]'));
const narrow = matchMedia('(max-width: 820px)');

// The list of topics.
const list = $('topic-list');
for (const t of topics) {
  const li = document.createElement('li');
  const ex = t.exercises.length
    ? `Exercises ${t.exercises[0]}${t.exercises.length > 1 ? '–' + t.exercises.at(-1) : ''}` : '';
  li.innerHTML = `<a href="#${t.id}"><span class="n">${Number(t.number)}</span>
    <span class="t">${t.title}<small>${ex}</small></span></a>`;
  list.append(li);
}

function showNav(show) {
  document.body.classList.toggle('nav-hidden', !show);
  $('toggle-nav').setAttribute('aria-expanded', String(show));
}
$('toggle-nav').onclick = () => showNav(document.body.classList.contains('nav-hidden'));
if (narrow.matches && location.hash) showNav(false);

function findTopic(hash) {
  const id = hash.replace(/^#/, '');
  if (id === workspace.id) return workspace;
  return topics.find((t) => t.id === id || t.number === id);
}

// Each notebook gets a fresh iframe. Navigating the old one could be blocked by Jupyter's
// "unsaved changes" guard; removing it is not (notebooks autosave every 3 seconds).
function loadFrame(url) {
  const old = $('frame');
  const frame = document.createElement('iframe');
  frame.id = 'frame';
  frame.title = 'Notebook';
  frame.allow = 'clipboard-read; clipboard-write';
  if (url) frame.src = url;
  old.replaceWith(frame);
}

function notebookUrl(t) {
  return `lite/notebooks/index.html?path=${encodeURIComponent(t.file)}`;
}

function markCurrent(t) {
  for (const a of document.querySelectorAll('.topics a')) {
    const current = t && a.getAttribute('href') === '#' + t.id;
    if (current) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    const id = a.getAttribute('href').slice(1);
    a.classList.toggle('seen', seen.has(id));
  }
  const done = topics.filter((x) => seen.has(x.id)).length;
  $('progress').textContent = done ? `${done} of ${topics.length} opened` : '';
}

let currentFile = null;

function open(t) {
  $('confirm').hidden = true;
  if (!t) {
    currentFile = null;
    $('welcome').hidden = false;
    $('viewer').hidden = true;
    loadFrame(null);
    markCurrent(null);
    document.title = 'Python Primer · UNAM 2027';
    return;
  }
  $('welcome').hidden = true;
  $('viewer').hidden = false;
  $('cur-num').textContent = t.number === '' ? '' : `Chapter ${Number(t.number)}`;
  $('cur-title').textContent = t.title;
  $('btn-pdf').hidden = t.number === '';
  $('btn-pdf').href = `pdf/chapters/${t.id}.pdf`;
  $('btn-download').href = `lite/files/${t.file}`;
  $('btn-download').setAttribute('download', t.file);
  $('btn-lab').href = `lite/lab/index.html?path=${encodeURIComponent(t.file)}`;
  const i = topics.indexOf(t);
  $('btn-prev').disabled = i <= 0;
  $('btn-next').disabled = i < 0 || i >= topics.length - 1;
  if (currentFile !== t.file) {
    loadFrame(notebookUrl(t));
    currentFile = t.file;
  }
  seen.add(t.id);
  localStorage.setItem(SEEN_KEY, JSON.stringify([...seen]));
  markCurrent(t);
  document.title = `${t.title} · Python Primer`;
  if (narrow.matches) showNav(false);
}

function route() { open(findTopic(location.hash)); }
addEventListener('hashchange', route);
route();

function step(by) {
  const i = topics.findIndex((t) => t.file === currentFile);
  const next = topics[i + by];
  if (next) location.hash = next.id;
}
$('btn-prev').onclick = () => step(-1);
$('btn-next').onclick = () => step(1);
for (const b of document.querySelectorAll('[data-open]')) {
  b.onclick = () => { location.hash = findTopic(b.dataset.open).id; };
}

// Reset: JupyterLite keeps the learner's copy of each notebook in IndexedDB. Deleting
// that copy makes it serve the original from the site again.
const confirmText = $('confirm').querySelector('span').innerHTML;
$('btn-reset').onclick = () => {
  $('confirm').querySelector('span').innerHTML = confirmText;
  for (const b of $('confirm').querySelectorAll('button')) b.hidden = false;
  $('confirm').hidden = false;
};
$('confirm-no').onclick = () => { $('confirm').hidden = true; };
$('confirm-yes').onclick = async () => {
  const file = currentFile;
  $('confirm').hidden = true;
  loadFrame(null);                           // close the notebook so it cannot save again
  await new Promise((r) => setTimeout(r, 300));
  try {
    await forget(file);
  } catch (err) {
    alertBar(`Could not reset: ${err.message}`);
  }
  currentFile = null;
  route();
};

async function forget(path) {
  // JupyterLite names its databases "JupyterLite Storage - <path of the app>".
  const names = (await indexedDB.databases()).map((d) => d.name)
    .filter((n) => n && n.startsWith('JupyterLite Storage'));
  for (const name of names) await forgetIn(name, path);
}

function forgetIn(name, path) {
  return new Promise((resolve, reject) => {
    const req = indexedDB.open(name);
    req.onerror = () => reject(req.error);
    req.onsuccess = () => {
      const db = req.result;
      const stores = ['files', 'checkpoints'].filter((s) => db.objectStoreNames.contains(s));
      if (!stores.length) { db.close(); resolve(); return; }
      const tx = db.transaction(stores, 'readwrite');
      for (const s of stores) tx.objectStore(s).delete(path);
      tx.oncomplete = () => { db.close(); resolve(); };
      tx.onerror = () => { db.close(); reject(tx.error); };
    };
  });
}

function alertBar(text) {
  const bar = $('confirm');
  bar.querySelector('span').textContent = text;
  bar.querySelector('#confirm-yes').hidden = true;
  bar.hidden = false;
}
