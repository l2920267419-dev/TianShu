# -*- coding: utf-8 -*-
"""前端商店与安装任务、来源管理。"""
JS_STORE = r"""/* ---------- 商店 ---------- */
var SEG = 'skill';
var STORE_SEQ = 0;
var STORE_CTRL = null;
var STORE_HOME = null;
var STORE_INDEX = null;
var INDEX_LOADING = false;
var STORE_READY = false;
var LOCAL_REPO = '';
var DRAWER_DATA = null;
var DRAWER_FOCUS = '';
var storeBody = document.getElementById('storeBody');
var noteEl = document.getElementById('storeNote');
var jobBar = document.getElementById('jobBar');
var drawer = document.getElementById('drawer');
var toastEl = document.getElementById('toast');
var toastTid = null;

function toast(msg){
  toastEl.textContent = msg;
  toastEl.classList.add('on');
  clearTimeout(toastTid);
  toastTid = setTimeout(function(){ toastEl.classList.remove('on'); }, 2800);
}
function installedNames(){
  var s = {};
  ((DATA && DATA.hosts) || []).forEach(function(h){
    (h.skills || []).forEach(function(k){ s[k.name] = 1; });
  });
  return s;
}
/* ---------- 安装任务 ---------- */
var JOB_TIMER = null;
var JOB_ACTIVE = false;
var JOB_SIG = '';
function jobStage(j){
  var p = j.progress || {};
  if(j.stage === 'downloading') return t('job.stage.downloading', p.files_done || 0, p.files_total || 0);
  return t('job.stage.' + (j.stage || 'queued'));
}
function jobError(j){
  if(j.status === 'interrupted') return t('job.interrupted');
  if(j.status === 'cancelled') return t('job.cancelledTip');
  if(j.error) return t('job.failedTip', j.error);
  return '';
}
function refreshJobs(){
  if(!jobBar) return;
  fetch('/api/store/jobs').then(function(r){ return r.json(); }).then(function(x){
    var jobs = (x && x.jobs) || [];
    JOB_ACTIVE = jobs.some(function(j){ return j.status === 'queued' || j.status === 'running' || j.status === 'cancelling'; });
    var show = jobs.filter(function(j){
      return j.status !== 'cleaned' && (j.can_cancel || j.can_retry || j.can_cleanup);
    }).slice(0, 4);
    var sig = JSON.stringify(show.map(function(j){
      var p = j.progress || {};
      return [j.id, j.status, j.stage, j.can_cancel, j.can_retry, j.can_cleanup,
              j.error, p.files_done || 0, p.files_total || 0,
              p.bytes_done || 0, p.bytes_total || 0, LANG];
    }));
    if(!show.length){ JOB_SIG = ''; jobBar.classList.remove('on'); jobBar.innerHTML = ''; return; }
    if(sig === JOB_SIG) return;
    JOB_SIG = sig;
    var html = '<div class="jobrow" style="border-top:none;font-size:10.5px;color:var(--faint)">' +
      '<b style="color:var(--sub);font-weight:600">' + esc(t('job.title')) + '</b></div>';
    show.forEach(function(j){
      var dot = j.status === 'failed' || j.status === 'interrupted' ? 'err'
        : (j.status === 'done' ? 'ok' : (j.can_cancel ? 'run' : ''));
      html += '<div class="jobrow"><span class="jobdot ' + dot + '"></span>' +
        '<span class="jname">' + esc((j.repo || '') + '/' + (j.folder || j.path || '')) + '</span>' +
        '<span class="jstage">' + esc(jobStage(j)) + '</span><span class="jops">';
      if(j.can_cancel){
        html += '<button class="btn" data-job="cancel" data-id="' + esc(j.id) + '">' +
          esc(j.status === 'cancelling' ? t('repo.cancelWait') : t('repo.cancel')) + '</button>';
      }
      if(j.can_retry){
        html += '<button class="btn pri" data-job="retry" data-id="' + esc(j.id) + '">' +
          esc(j.status === 'interrupted' ? t('repo.resume') : t('repo.retry')) + '</button>';
      }
      if(j.can_cleanup){
        html += '<button class="btn" data-job="cleanup" data-id="' + esc(j.id) + '">' +
          esc(t('repo.cleanup')) + '</button>';
      }
      if(j.error_detail){
        html += '<button class="btn" data-job="detail" data-id="' + esc(j.id) + '">' +
          esc(t('job.copyDetail')) + '</button>';
      }
      html += '</span>';
      var err = jobError(j);
      if(err) html += '<div class="jerr">' + esc(err) + '</div>';
      html += '</div>';
    });
    jobBar.innerHTML = html;
    jobBar.classList.add('on');
    jobBar.querySelectorAll('[data-job]').forEach(function(b){
      b.addEventListener('click', function(){
        jobAction(b.getAttribute('data-job'), b.getAttribute('data-id'), b);
      });
    });
  }).catch(function(){});
  clearTimeout(JOB_TIMER);
  if(JOB_ACTIVE){
    JOB_TIMER = setTimeout(refreshJobs, document.hidden ? 2500 : 1000);
  }
}
function jobAction(action, id, btn){
  if(action === 'detail'){
    fetch('/api/store/jobs').then(function(r){ return r.json(); }).then(function(x){
      var j = ((x && x.jobs) || []).filter(function(v){ return v.id === id; })[0];
      if(!j || !j.error_detail) return;
      copyText(j.error_detail, btn);
      toast(t('job.copied'));
    });
    return;
  }
  btn.disabled = true;
  fetch('/api/store/install/' + action, {method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({id: id})})
    .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(!x.ok) throw new Error((x.d && x.d.error) || 'failed');
      if(action === 'cleanup') toast(t('job.cleaned'));
      refreshJobs();
    })
    .catch(function(e){ btn.disabled = false; toast(e.message || t('toast.installFail')); });
}
function fmtStars(n){
  if(n === null || n === undefined) return '—';
  n = n || 0;
  return n >= 1000 ? (n / 1000).toFixed(1).replace('.0', '') + 'k' : String(n);
}
function srcName(c){ return LANG === 'en' ? (c.label_en || c.label) : (c.label || c.repo); }
function srcNote(c){
  if(c.custom) return (LANG === 'en' ? c.note_en : c.note) || t('customNote');
  return LANG === 'en' ? (c.note_en || c.note) : c.note;
}
function srcGroup(c){
  if(c.custom) return t('mine');
  return LANG === 'en' ? (c.group_en || c.group) : c.group;
}
function storeInit(){
  if(STORE_READY) return;
  STORE_READY = true;
  fetch('/api/store/home').then(function(r){ return r.json(); }).then(function(h){
    STORE_HOME = h;
    if(SEG === 'local') storeLocal(document.getElementById('sq').value.trim());
    else storeIdle();
  }).catch(function(e){
    noteEl.textContent = t('err.request') + '：' + e.message;
  });
}
function storeIdle(){
  STORE_SEQ++;
  showLocalBar(false);
  noteEl.innerHTML = t('store.note');
  var curated = (STORE_HOME && STORE_HOME.curated) || [];
  var groups = [], map = {};
  curated.forEach(function(c){
    var g = srcGroup(c);
    if(!map[g]){ map[g] = []; groups.push(g); }
    map[g].push(c);
  });
  var html = '';
  groups.forEach(function(g){
    html += '<div class="sect" style="margin-top:0"><div class="sect-h"><h2>' + esc(g) + '</h2><span class="rule"></span></div><div class="source-list">';
    map[g].forEach(function(c){
      html += '<div class="source-row" data-repo="' + esc(c.repo) + '" tabindex="0" role="button">' +
        (c.custom ? '<button class="del" data-del="' + esc(c.repo) + '" title="×" aria-label="' + esc(t('btn.close')) + '">×</button>' : '') +
        '<div class="source-main"><div class="t">' + esc(srcName(c)) + '</div>' +
        '<div class="s">' + esc(srcNote(c)) + '</div></div>' +
        '<div class="r">' + esc(c.repo) + '</div><span class="chev" aria-hidden="true">›</span></div>';
    });
    html += '</div></div>';
  });
  html += '<div class="sect"><div class="sect-h"><h2>' + t('store.how') + '</h2><span class="rule"></span></div>' +
    '<div class="note" style="margin:0">' + t('store.howBody') + '</div></div>';
  storeBody.innerHTML = html;
  storeBody.querySelectorAll('[data-repo]').forEach(function(el){
    function openSource(){ openRepo(el.getAttribute('data-repo')); }
    el.addEventListener('click', openSource);
    el.addEventListener('keydown', function(ev){
      if(ev.target !== el) return;
      if(ev.key === 'Enter' || ev.key === ' '){ ev.preventDefault(); openSource(); }
    });
  });
  storeBody.querySelectorAll('[data-del]').forEach(function(b){
    b.addEventListener('click', function(ev){
      ev.stopPropagation();
      var repo = b.getAttribute('data-del');
      if(!confirm(t('src.confirm', repo))) return;
      fetch('/api/store/source/remove', {method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({repo: repo})})
        .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
        .then(function(x){
          if(!x.ok) throw new Error(x.d.error || 'failed');
          STORE_HOME = x.d.home;
          STORE_INDEX = null;
          if(SEG === 'local') storeLocal(document.getElementById('sq').value.trim());
          else storeIdle();
          toast(t('src.removed', repo));
        })
        .catch(function(e){ toast(e.message); });
    });
  });
}
function storeSearch(){
  var q = document.getElementById('sq').value.trim();
  if(SEG === 'local'){ storeLocal(q); return; }
  var seq = ++STORE_SEQ;
  if(STORE_CTRL) STORE_CTRL.abort();
  STORE_CTRL = new AbortController();
  showLocalBar(false);
  noteEl.textContent = t('store.searching');
  storeBody.innerHTML = '';
  fetch('/api/store/search?kind=' + SEG + '&q=' + encodeURIComponent(q),
        {signal: STORE_CTRL.signal})
    .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(seq !== STORE_SEQ) return;
      if(!x.ok) throw new Error(x.d.error || t('store.fail'));
      SEG === 'mcp' ? renderMcp(x.d, q) : renderSkills(x.d, q);
    })
    .catch(function(e){
      if(seq !== STORE_SEQ || e.name === 'AbortError') return;
      noteEl.textContent = '';
      storeBody.innerHTML = '<div class="empty"><h3>' + t('store.notFound') + '</h3><p>' + esc(e.message) + '</p></div>';
    });
}
function srcTitle(s){
  return LANG === 'en' ? (s.label_en || s.label || s.repo) : (s.label || s.repo);
}
function storeLocal(q){
  STORE_SEQ++;
  q = (q || '').trim();
  if(STORE_INDEX){ renderLocal(q); return; }
  if(INDEX_LOADING) return;
  INDEX_LOADING = true;
  showLocalBar(false);
  noteEl.textContent = t('store.localBuilding');
  storeBody.innerHTML = '<div class="empty"><p>' + t('store.localBuilding') + '</p></div>';
  fetch('/api/store/index').then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(!x.ok) throw new Error(x.d.error || t('store.indexFail'));
      STORE_INDEX = x.d;
      renderLocal(document.getElementById('sq').value.trim());
    })
    .catch(function(e){
      noteEl.textContent = '';
      storeBody.innerHTML = '<div class="empty"><h3>' + t('store.indexFail') + '</h3><p>' + esc(e.message) + '</p></div>';
    })
    .finally(function(){ INDEX_LOADING = false; });
}
function fillLocalTargets(force){
  var sel = document.getElementById('localTarget');
  if(!sel) return;
  if(sel.options.length && !force) return;
  var cur = sel.value;
  var targets = (STORE_HOME && STORE_HOME.targets) || [{id: 'doubao', label: '豆包 · 用户技能'}];
  sel.innerHTML = targets.map(function(x){
    return '<option value="' + esc(x.id) + '">' + esc(LANG === 'en' ? (x.label_en || x.label) : x.label) + '</option>';
  }).join('');
  if(cur) sel.value = cur;
}
function showLocalBar(on){
  var el = document.getElementById('localBar');
  if(el) el.classList.toggle('on', !!on);
}
function localSourceRow(s){
  var note = LANG === 'en' ? (s.note_en || s.note || '') : (s.note || '');
  return '<div class="srow"><div><div class="nm">' + esc(srcTitle(s)) + '</div>' +
    '<div class="ds">' + esc(note) + '</div><div class="meta">' +
    '<span>' + esc(s.repo) + '</span><span>' + t('store.localSkills', s.count) + '</span></div></div>' +
    '<div><button class="btn" data-local-repo="' + esc(s.repo) + '">' + t('store.view') + '</button></div></div>';
}
function localSkillRow(h){
  var s = h.s, k = h.k;
  return '<div class="srow"><div><div class="nm">' + esc(k.folder) + '</div>' +
    '<div class="ds">' + esc(srcTitle(s)) + '</div><div class="meta">' +
    '<span>' + esc(s.repo) + '</span><span>' + esc(k.path) + '</span></div></div>' +
    '<div><button class="btn pri" data-local-install="' + esc(s.repo) + '" data-path="' + esc(k.path) +
    '" data-name="' + esc(k.folder) + '">' + t('repo.install') + '</button></div></div>';
}
function bindLocal(rows){
  rows.querySelectorAll('[data-local-open]').forEach(function(b){
    b.addEventListener('click', function(){
      openRepo(b.getAttribute('data-local-open'), b.getAttribute('data-folder'));
    });
  });
  rows.querySelectorAll('[data-local-install]').forEach(function(b){
    b.addEventListener('click', function(){
      var sel = document.getElementById('localTarget');
      var target = sel ? sel.value : 'doubao';
      installSkill(b.getAttribute('data-local-install'), b.getAttribute('data-path'), b, target);
    });
  });
  rows.querySelectorAll('[data-local-repo]').forEach(function(b){
    b.addEventListener('click', function(){ showLocalRepo(b.getAttribute('data-local-repo')); });
  });
}
function showLocalRepo(repo){
  LOCAL_REPO = repo || '';
  var sq = document.getElementById('sq');
  if(sq) sq.value = '';
  var bar = document.getElementById('sbar2');
  if(bar) bar.classList.remove('has');
  renderLocal('');
}
function renderLocal(q){
  var ql = (q || '').trim().toLowerCase();
  var sources = STORE_INDEX.sources || [];
  var hits = [], srcHits = [];
  sources.forEach(function(s){
    var title = srcTitle(s), note = LANG === 'en' ? (s.note_en || s.note || '') : (s.note || '');
    var metaHit = !ql || (title + ' ' + note + ' ' + s.repo).toLowerCase().indexOf(ql) >= 0;
    (s.skills || []).forEach(function(k){
      if(!ql || k.folder.toLowerCase().indexOf(ql) >= 0 || k.path.toLowerCase().indexOf(ql) >= 0){
        hits.push({s: s, k: k});
      }
    });
    if(ql && metaHit) srcHits.push(s);
  });

  if(ql) LOCAL_REPO = '';
  if(!ql && LOCAL_REPO){
    var one = null;
    sources.forEach(function(s){ if(s.repo === LOCAL_REPO) one = s; });
    if(one){
      noteEl.textContent = t('store.localRepo', srcTitle(one), one.count);
      fillLocalTargets(true);
      showLocalBar(true);
      var rows = '<div class="relbar"><span>' + esc(srcTitle(one)) + '</span>' +
        '<button type="button" class="btn" id="localBack">' + t('store.localBack') + '</button></div>' +
        '<div class="slist">' + (one.skills || []).map(function(k){ return localSkillRow({s: one, k: k}); }).join('') + '</div>';
      storeBody.innerHTML = rows;
      bindLocal(storeBody);
      var bk = document.getElementById('localBack');
      if(bk) bk.addEventListener('click', function(){ LOCAL_REPO = ''; renderLocal(''); });
      return;
    }
    LOCAL_REPO = '';
  }

  var note;
  if(!ql) note = t('store.localCount', sources.length, STORE_INDEX.count);
  else if(!hits.length && srcHits.length) note = t('store.localSrcOnly', srcHits.length);
  else note = t('store.localFound', hits.length);
  if(STORE_INDEX.partial) note += ' · ' + t('store.localPartial', STORE_INDEX.partial);
  noteEl.textContent = note;
  fillLocalTargets(true);
  showLocalBar(!!ql && hits.length > 0);

  if(!ql){
    storeBody.innerHTML = '<div class="slist">' + sources.map(localSourceRow).join('') + '</div>';
    bindLocal(storeBody);
    return;
  }
  if(!hits.length && !srcHits.length){
    storeBody.innerHTML = '<div class="empty"><h3>' + t('store.localEmpty') + '</h3><p>' + t('store.localEmptyTip') + '</p></div>';
    return;
  }
  var html = '';
  if(hits.length){
    var shown = hits.slice(0, 80);
    html += '<div class="slist">' + shown.map(localSkillRow).join('') + '</div>';
    if(hits.length > shown.length){
      html += '<div class="store-note" style="margin-top:10px">' + t('store.localFound', hits.length) + ' · +' + (hits.length - shown.length) + '</div>';
    }
  }
  if(srcHits.length){
    html += '<div class="relbar"><span>' + t('store.localSource', srcHits.length) + '</span></div>' +
      '<div class="slist">' + srcHits.map(localSourceRow).join('') + '</div>';
  }
  storeBody.innerHTML = html;
  bindLocal(storeBody);
}
function toggleRel(btn){
  var list = document.getElementById('relList');
  if(!list) return;
  var open = list.style.display === 'none';
  if(open && btn.parentElement && btn.parentElement.classList.contains('relbar')){
    btn.parentElement.after(list);
  }
  list.style.display = open ? '' : 'none';
  btn.textContent = t(open ? 'store.hide' : 'store.show');
}
function skillRow(it){
  return '<div class="srow"><div><div class="nm">' + esc(it.repo) + '</div>' +
    '<div class="ds">' + esc(it.desc) + '</div><div class="meta">' +
    '<span>★ <b>' + fmtStars(it.stars) + '</b></span>' +
    (it.lang ? '<span>' + esc(it.lang) + '</span>' : '') +
    '<span>' + t('store.updated', esc(it.updated)) + '</span></div></div>' +
    '<div><button class="btn" data-open="' + esc(it.repo) + '">' + t('store.view') + '</button></div></div>';
}
function renderSkills(d, q){
  var exact = [], rel = [];
  d.items.forEach(function(it){ (it.hit === false ? rel : exact).push(it); });
  noteEl.innerHTML = d.offline
    ? '<span class="warn">' + esc(t('store.offline', d.offline)) + '</span>'
    : (q ? (exact.length ? (rel.length ? t('store.exactQ', esc(q), exact.length, rel.length)
        : t('store.exactOnly', esc(q), exact.length)) : t('store.noExact', esc(q)))
        : t('store.recommend', d.total));
  if(!d.items.length){
    storeBody.innerHTML = '<div class="empty"><h3>' + t('store.noResult') + '</h3><p>' + t('store.noResultTip') + '</p></div>';
    return;
  }
  var html = '';
  if(exact.length) html += '<div class="slist">' + exact.map(skillRow).join('') + '</div>';
  if(rel.length){
    html += '<div class="relbar"><span>' + t('store.related', rel.length) + '</span>' +
      '<button type="button" class="btn" id="relBtn" onclick="toggleRel(this)">' + t('store.show') + '</button></div>';
    html += '<div class="slist" id="relList" style="display:none">' + rel.map(skillRow).join('') + '</div>';
  }
  storeBody.innerHTML = html;
  storeBody.querySelectorAll('[data-open]').forEach(function(b){
    b.addEventListener('click', function(){ openRepo(b.getAttribute('data-open')); });
  });
}
function renderMcp(d, q){
  noteEl.innerHTML = d.offline
    ? '<span class="warn">' + esc(t('store.offline', d.offline)) + '</span>'
    : t('store.mcpFound', d.items.length, q ? t('store.mcpRelated', q) : '');
  if(!d.items.length){
    storeBody.innerHTML = '<div class="empty"><h3>' + t('store.noResult') + '</h3><p>' + t('store.noResultMcp') + '</p></div>';
    return;
  }
  var html = '<div class="slist">';
  d.items.forEach(function(it){
    html += '<div class="srow"><div><div class="nm">' + esc(it.title) + '</div>' +
      '<div class="ds">' + esc(it.desc) + '</div><div class="meta">' +
      '<span>' + esc(it.name) + '</span>' +
      (it.version ? '<span>v' + esc(it.version) + '</span>' : '') +
      (it.mode ? '<span>' + t('store.transport', esc(it.mode)) + '</span>' : '') + '</div></div>' +
      '<div><button class="btn" data-cfg="' + esc(it.config) + '">' + t('store.copyConfig') + '</button></div></div>';
  });
  html += '</div>';
  storeBody.innerHTML = html;
  storeBody.querySelectorAll('[data-cfg]').forEach(function(b){
    b.addEventListener('click', function(){ copyText(b.getAttribute('data-cfg'), b); });
  });
}
function applyDrawerFilter(q){
  q = (q || '').trim().toLowerCase();
  var first = null;
  document.querySelectorAll('#drawerBody .dskill').forEach(function(el){
    var hit = !q || el.textContent.toLowerCase().indexOf(q) >= 0;
    el.style.display = hit ? '' : 'none';
    if(hit && !first) first = el;
  });
  if(q && first) first.scrollIntoView({block: 'center'});
}
function openRepo(repo, focus){
  drawer.classList.add('on');
  DRAWER_DATA = null;
  DRAWER_FOCUS = focus || '';
  document.getElementById('dTitle').textContent = repo;
  document.getElementById('dSub').textContent = t('store.reading');
  document.getElementById('drawerBody').innerHTML =
    '<div class="drawer-skel" aria-hidden="true">' +
    '<div class="skrow"><div class="skbar h"></div><div class="skbar w1"></div><div class="skbar w2"></div></div>'.repeat(4) +
    '</div>';
  fetch('/api/store/repo?repo=' + encodeURIComponent(repo))
    .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(!x.ok) throw new Error(x.d.error || t('store.readFail'));
      renderRepo(x.d);
    })
    .catch(function(e){
      document.getElementById('dSub').textContent = '';
      document.getElementById('drawerBody').innerHTML =
        '<div class="empty"><h3>' + t('store.readFail') + '</h3><p>' + esc(e.message) + '</p></div>';
    });
}
function renderRepo(d){
  DRAWER_DATA = d;
  document.getElementById('dTitle').textContent = d.repo;
  document.getElementById('dSub').textContent =
    '★ ' + fmtStars(d.stars) + ' · ' + t('store.updated', d.updated) + ' · ' + t('list.count', d.count) + (d.desc ? ' · ' + d.desc : '');
  var targets = (STORE_HOME && STORE_HOME.targets) || [];
  var opts = targets.map(function(x){
    return '<option value="' + esc(x.id) + '">' + t('repo.installTo', esc(LANG === 'en' ? (x.label_en || x.label) : x.label)) + '</option>';
  }).join('');
  var head = '<div class="dbar"><span class="lb">' + t('repo.target') + '</span><select class="tsel" id="tsel">' +
    opts + '</select><button class="btn" id="dopen">' + t('repo.open') + '</button></div>';
  var inst = installedNames();
  var rows = '';
  (d.skills || []).forEach(function(s){
    var has = !!inst[s.name];
    rows += '<div class="dskill"><div style="min-width:0;flex:1"><div class="nm">' + esc(s.name) + '</div>' +
      '<div class="ds">' + esc(s.desc || t('repo.noDesc')) + '</div>' +
      '<div class="meta" style="font-size:10.5px;color:var(--faint);margin-top:3px;font-family:\'Cascadia Mono\',Consolas,monospace">' +
      esc(s.path) + '</div></div>' +
      '<div class="rt">' + (has
        ? '<button class="btn done" disabled>' + t('repo.installed') + '</button>'
        : '<button class="btn pri" data-inst="' + esc(s.path) + '">' + t('repo.install') + '</button>') + '</div></div>';
  });
  if(!rows) rows = '<div class="empty"><h3>' + t('repo.noSkill') + '</h3><p>' + t('repo.noSkillTip') + '</p></div>';
  if(d.truncated) rows += '<div class="store-note" style="margin-top:12px">' + t('repo.truncated') + '</div>';
  document.getElementById('drawerBody').innerHTML = head + rows;
  document.getElementById('dopen').addEventListener('click', function(){
    fetch('/api/open?url=' + encodeURIComponent(d.url || '')).catch(function(){});
  });
  document.querySelectorAll('#drawerBody [data-inst]').forEach(function(b){
    b.addEventListener('click', function(){ installSkill(d.repo, b.getAttribute('data-inst'), b); });
  });
  var fi = document.getElementById('dFilter');
  if(fi){
    fi.value = DRAWER_FOCUS || '';
    applyDrawerFilter(fi.value);
  }
}
function resetInstallBtn(btn){
  btn.disabled = false;
  btn.textContent = t('repo.install');
  btn.classList.remove('done');
  delete btn.dataset.job;
  delete btn.dataset.mode;
}
function installSkill(repo, path, btn, targetOverride){
  if(btn.dataset.mode === 'cancel'){
    cancelInstall(btn.dataset.job, btn);
    return;
  }
  if(btn.dataset.mode === 'retry'){
    retryInstall(btn.dataset.job, btn);
    return;
  }
  var sel = document.getElementById('tsel');
  var target = targetOverride || (sel ? sel.value : 'doubao');
  var started = Date.now();
  btn.disabled = true;
  btn.textContent = t('repo.installing');
  fetch('/api/store/install', {method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({repo: repo, path: path, target: target})})
    .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(!x.ok || !x.d.job) throw new Error((x.d && x.d.error) || t('toast.installFail'));
      btn.dataset.job = x.d.job;
      btn.dataset.mode = 'cancel';
      btn.disabled = false;
      btn.textContent = t('repo.cancel');
      pollInstall(x.d.job, btn, started);
      refreshJobs();
    })
    .catch(function(e){
      resetInstallBtn(btn);
      toast(e.message);
    });
}
function cancelInstall(job, btn){
  btn.disabled = true;
  btn.textContent = t('repo.cancelWait');
  fetch('/api/store/install/cancel', {method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({id: job})})
    .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(!x.ok) throw new Error((x.d && x.d.error) || t('toast.installFail'));
      btn.textContent = t('repo.cancelWait');
      refreshJobs();
    })
    .catch(function(e){
      btn.disabled = false;
      btn.textContent = t('repo.cancel');
      toast(e.message);
    });
}
function retryInstall(job, btn){
  btn.disabled = true;
  btn.textContent = t('repo.installing');
  fetch('/api/store/install/retry', {method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({id: job})})
    .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
    .then(function(x){
      if(!x.ok || !x.d.job) throw new Error((x.d && x.d.error) || t('toast.installFail'));
      btn.dataset.job = x.d.job;
      btn.dataset.mode = 'cancel';
      btn.disabled = false;
      btn.textContent = t('repo.cancel');
      pollInstall(x.d.job, btn, Date.now());
      refreshJobs();
    })
    .catch(function(e){
      resetInstallBtn(btn);
      toast(e.message);
    });
}
function pollInstall(job, btn, started){
  var failures = 0;
  var timer = null;
  function tick(){
    fetch('/api/store/install/status?id=' + encodeURIComponent(job.id || job))
      .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
      .then(function(x){
        var d = x.d || {};
        if(d.status === 'running' || d.status === 'queued' || d.status === 'cancelling'){
          failures = 0;
          if(d.status === 'cancelling'){
            btn.disabled = true;
            btn.textContent = t('repo.cancelWait');
          } else {
            btn.disabled = false;
            btn.textContent = t('repo.cancel');
            btn.title = jobStage(d);
          }
          var elapsed = Date.now() - started;
          var delay = document.hidden ? 2500 : (elapsed < 6000 ? 500 : (elapsed < 60000 ? 1500 : 2500));
          timer = setTimeout(tick, delay);
          return;
        }
        if(d.ok && d.result){
          var r = d.result;
          btn.textContent = t('repo.installedOk');
          btn.classList.add('done');
          btn.disabled = true;
          delete btn.dataset.job;
          delete btn.dataset.mode;
          toast(t('toast.installed', r.target, r.name, r.files));
          if(d.state) paintState(d.state);
          refreshJobs();
          return;
        }
        btn.disabled = false;
        btn.textContent = t('repo.retry');
        btn.dataset.job = d.id || job.id || job;
        btn.dataset.mode = 'retry';
        toast(d.error || t('toast.installFail'));
        refreshJobs();
      })
      .catch(function(){
        failures += 1;
        if(failures >= 3){
          btn.disabled = false;
          btn.textContent = t('repo.retry');
          btn.dataset.job = job.id || job;
          btn.dataset.mode = 'retry';
          toast(t('toast.installFail'));
          refreshJobs();
          return;
        }
        timer = setTimeout(tick, Math.min(5000, 500 * Math.pow(2, failures)));
      });
  }
  tick();
}

/* ---------- 添加来源 ---------- */
(function(){
  var modal = document.getElementById('asrc');
  var repoEl = document.getElementById('srcRepo');
  var labelEl = document.getElementById('srcLabel');
  function close(){ modal.classList.remove('on'); }
  document.getElementById('addSrc').addEventListener('click', function(){
    repoEl.value = '';
    labelEl.value = '';
    modal.classList.add('on');
    setTimeout(function(){ repoEl.focus(); }, 30);
  });
  modal.querySelectorAll('[data-close-src]').forEach(function(el){
    el.addEventListener('click', close);
  });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape') close();
  });
  document.getElementById('srcOk').addEventListener('click', function(){
    var repo = repoEl.value.trim();
    if(!repo){ toast(t('src.needRepo')); repoEl.focus(); return; }
    var btn = this;
    btn.disabled = true;
    var old = btn.textContent;
    btn.textContent = t('btn.add') + '…';
    fetch('/api/store/source', {method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({repo: repo, label: labelEl.value.trim()})})
      .then(function(r){ return r.json().then(function(d){ return {ok: r.ok, d: d}; }); })
      .then(function(x){
        if(!x.ok) throw new Error(x.d.error || t('store.fail'));
        STORE_HOME = x.d.home;
        STORE_INDEX = null;
        close();
        if(SEG === 'local') storeLocal(document.getElementById('sq').value.trim());
        else storeIdle();
        toast(t('src.added', repo));
      })
      .catch(function(e){ toast(e.message); })
      .finally(function(){ btn.disabled = false; btn.textContent = old; });
  });
})();

(function(){
  var sq = document.getElementById('sq');
  var sbar2 = document.getElementById('sbar2');
  var timer = null;
  function typed(){
    sbar2.classList.toggle('has', !!sq.value);
    clearTimeout(timer);
    timer = setTimeout(function(){
      if(sq.value.trim()) storeSearch();
      else if(SEG === 'local') storeLocal('');
      else if(STORE_HOME) storeIdle();
    }, 420);
  }
  sq.addEventListener('input', typed);
  sq.addEventListener('keydown', function(e){ if(e.key === 'Enter'){ clearTimeout(timer); storeSearch(); } });
  document.getElementById('sqclr').addEventListener('click', function(){
    sq.value = '';
    sbar2.classList.remove('has');
    if(SEG === 'local') storeLocal('');
    else if(STORE_HOME) storeIdle();
    sq.focus();
  });
  document.querySelectorAll('#seg button').forEach(function(b){
    b.addEventListener('click', function(){
      document.querySelectorAll('#seg button').forEach(function(x){ x.classList.remove('on'); });
      b.classList.add('on');
      SEG = b.getAttribute('data-kind');
      if(SEG === 'local') storeLocal(sq.value.trim());
      else { LOCAL_REPO = ''; if(sq.value.trim()) storeSearch();
        else if(STORE_HOME) storeIdle();
        else storeInit(); }
    });
  });
  document.querySelectorAll('#drawer [data-close]').forEach(function(el){
    el.addEventListener('click', function(){ drawer.classList.remove('on'); });  });
  var df = document.getElementById('dFilter');
  if(df) df.addEventListener('input', function(){ applyDrawerFilter(df.value); });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape') drawer.classList.remove('on');
  });
})();

/* ---------- 绑定 ---------- */
var lqEl = document.getElementById('lq');
var sbar = document.getElementById('sbar');
var lqTimer = null;
lqEl.addEventListener('input', function(){
  sbar.classList.toggle('has', !!lqEl.value);
  clearTimeout(lqTimer);
  lqTimer = setTimeout(paintHosts, 55);
});
document.getElementById('lqclr').addEventListener('click', function(){
  lqEl.value = '';
  sbar.classList.remove('has');
  clearTimeout(lqTimer);
  lqEl.focus();
  paintHosts();
});
var rescanBtn = document.getElementById('rescan');
rescanBtn.addEventListener('click', function(){
  if(rescanBtn.disabled) return;
  var label = rescanBtn.querySelector('[data-i18n]');
  rescanBtn.disabled = true;
  if(label) label.textContent = t('btn.rescanning');
  fetch('/api/rescan', {method:'POST'}).then(function(r){ return r.json(); })
    .then(paintState).catch(function(){}).finally(function(){
      rescanBtn.disabled = false;
      if(label) label.textContent = t('btn.rescan');
    });
});

applyStatic();
setTab('match');
fetch('/api/state').then(function(r){ return r.json(); }).then(paintState);
HIST = readLocalHist();
paintHist();
fetch('/api/prefs').then(function(r){ return r.json(); }).then(function(p){
  if(p.theme === 'light' || p.theme === 'dark'){
    if(document.documentElement.getAttribute('data-theme') !== p.theme) setTheme(p.theme);
  }
  if(p.lang === 'en' || p.lang === 'zh'){
    if(LANG !== p.lang) setLang(p.lang);
  }
  if(Array.isArray(p.history)){
    if(p.history.length) setHist(p.history);
    else if(HIST.length){
      fetch('/api/history', {method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({set: HIST})})
        .then(function(r){ return r.json(); })
        .then(function(d){ if(d && d.history) setHist(d.history); })
        .catch(function(){});
    }
  }
  PREF_READY = true;
}).catch(function(){ PREF_READY = true; });
"""
