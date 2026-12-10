# -*- coding: utf-8 -*-
"""前端业务：技能、插件、状态、历史。"""
JS_APP = r"""/* ---------- 技能 ---------- */
var DATA = null;
var STATE_REV = 0;
var activeSw = '';

function shortPath(p){
  var s = String(p || '').replace(/\\/g, '/');
  var m = s.match(/^[A-Za-z]:\/Users\/[^/]+(\/.*)?$/);
  if(m) s = '~' + (m[1] || '');
  if(s.length <= 38) return s;
  var parts = s.split('/').filter(Boolean);
  return '…/' + parts.slice(-2).join('/');
}

function paintSwitches(){
  var el = document.getElementById('switches');
  var html = '<button class="chip' + (activeSw === '' ? ' on' : '') + '" data-sw="">' + t('list.all') + '<b>' + DATA.entries + '</b></button>';
  (DATA.hosts || []).forEach(function(h){
    html += '<button class="chip' + (activeSw === h.id ? ' on' : '') + '" data-sw="' + esc(h.id) + '">' +
      esc(hostLabel(h.label)) + '<b>' + h.skills.length + '</b></button>';
  });
  html += '<span class="chip mute">' + t('list.unique', DATA.unique) + '</span>';
  if(DATA.skipped){ html += '<span class="chip mute">' + t('list.skipped', DATA.skipped) + '</span>'; }
  el.innerHTML = html;
  el.querySelectorAll('[data-sw]').forEach(function(c){
    c.addEventListener('click', function(){
      activeSw = c.getAttribute('data-sw');
      paintSwitches();
      paintHosts();
    });
  });
}

function paintHosts(){
  var kw = (document.getElementById('lq').value || '').trim().toLowerCase();
  var box = document.getElementById('hosts');
  var html = '';
  var shown = 0;
  (DATA.hosts || []).forEach(function(h){
    if(activeSw && h.id !== activeSw) return;
    var items = h.skills.filter(function(s){
      if(!kw) return true;
      return (s.name + ' ' + s.desc).toLowerCase().indexOf(kw) > -1;
    });
    if(!items.length && kw) return;
    shown += items.length;
    var groups = {};
    items.forEach(function(s){ (groups[s.group] = groups[s.group] || []).push(s); });
    html += '<div class="host"><div class="host-h"><span class="t">' + esc(hostLabel(h.label)) + '</span>' +
      '<span class="n">' + t('list.count', items.length) + '</span>' +
      '<span class="p" title="' + esc(h.path) + '">' + esc(shortPath(h.path)) + '</span></div><div class="host-b">';
    Object.keys(groups).forEach(function(g){
      html += '<div class="gcap">' + esc(groupText(g)) + ' · ' + groups[g].length + '</div>';
      groups[g].forEach(function(s){
        html += '<div class="item' + (s.dup ? ' dup' : '') + '">' +
          '<div class="h"><span class="nm">' + esc(s.name) + '</span>' +
          (s.dup ? '<span class="dp">' + (LANG === 'en' ? 'also ' : '同 ') + esc(hostLabel(s.dup)) + '</span>' : '') +
          '</div><div class="ds">' + esc(s.desc) + '</div></div>';
      });
    });
    html += '</div></div>';
  });
  if(kw && shown) html = '<div class="gcap">' + t('list.hits', shown) + '</div>' + html;
  box.innerHTML = html || '<div class="empty"><h3>' + t('list.empty') + '</h3><p>' + t('list.emptyTip') + '</p></div>';
}

/* ---------- 插件 ---------- */
function paintPlugins(){
  var box = document.getElementById('phosts');
  var html = '';
  (DATA.hosts || []).forEach(function(h){
    if(!h.plugins.length) return;
    html += '<div class="host"><div class="host-h"><span class="t">' + esc(hostLabel(h.label)) + '</span>' +
      '<span class="n">' + t('plug.count', h.plugins.length) + '</span>' +
      '<span class="p" title="' + esc(h.path) + '">' + esc(shortPath(h.path)) + '</span></div><div class="pgrid">';
    h.plugins.forEach(function(p){
      html += '<div class="plug"><div class="ph"><span class="nm">' + esc(p.name) + '</span>' +
        '<span class="st ' + (p.kind === 'no' ? 'no' : '') + '">' + esc(statusText(p.status)) + '</span></div>' +
        '<p>' + esc(p.desc) + '</p>' +
        (p.evidence ? '<div class="ev"><em>' + t('plug.evidence') + '</em><span title="' + esc(p.evidence) + '">' +
          esc(p.evidence) + '</span></div>' : '') +
        '</div>';
    });
    html += '</div></div>';
  });
  box.innerHTML = html || '<div class="empty"><h3>' + t('plug.empty') + '</h3><p>' + t('plug.emptyTip') + '</p></div>';
}

/* ---------- 状态 ---------- */
function paintState(d){
  if(!d) return;
  if(d.rev != null && d.rev < STATE_REV) return;
  if(d.rev != null) STATE_REV = d.rev;
  DATA = d;
  document.getElementById('cnt').innerHTML = t('state.line', d.hosts.length, d.entries, d.plugins);
  document.getElementById('tstamp').textContent = t('state.stamp', d.scanned_at);
  paintSwitches();
  paintHosts();
  paintPlugins();
}

/* ---------- 历史 ---------- */
var HIST_KEY = 'tm_hist';
var HIST = [];
function cleanHistText(q){
  return String(q || '').replace(/\s+/g, ' ').trim().slice(0, 300);
}
function readLocalHist(){
  try {
    var h = JSON.parse(localStorage.getItem(HIST_KEY) || '[]');
    if(!Array.isArray(h)) return [];
    var out = [];
    h.forEach(function(x){
      var q = cleanHistText(x);
      if(q && out.indexOf(q) < 0) out.push(q);
    });
    return out.slice(0, 6);
  } catch(e){ return []; }
}
function saveLocalHist(h){
  try { localStorage.setItem(HIST_KEY, JSON.stringify(h)); } catch(e){}
}
function loadHist(){ return HIST; }
function setHist(items){
  var out = [];
  (items || []).forEach(function(x){
    var q = cleanHistText(x);
    if(q && out.indexOf(q) < 0) out.push(q);
  });
  HIST = out.slice(0, 6);
  saveLocalHist(HIST);
  paintHist();
}
function pushHist(q){
  q = cleanHistText(q);
  if(!q) return;
  setHist([q].concat(HIST.filter(function(x){ return x !== q; })).slice(0, 6));
  fetch('/api/history', {method: 'POST', headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: q})})
    .then(function(r){ return r.json(); })
    .then(function(d){ if(d && d.history) setHist(d.history); })
    .catch(function(){});
}
function clearHist(){
  setHist([]);
  fetch('/api/history', {method: 'POST', headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({clear: true})})
    .then(function(r){ return r.json(); })
    .then(function(d){ if(d && d.history) setHist(d.history); })
    .catch(function(){});
  toast(t('hist.cleared'));
}
function paintHist(){
  var h = loadHist();
  var el = document.getElementById('hist');
  var clear = document.getElementById('histClear');
  if(!h.length){
    el.innerHTML = '<span class="hist-empty">' + esc(t('hist.empty')) + '</span>';
    clear.style.display = 'none';
    return;
  }
  clear.style.display = 'inline-flex';
  el.innerHTML = h.map(function(x){
    return '<button data-h="' + esc(x) + '" title="' + esc(x) + '">' + esc(x) + '</button>';
  }).join('');
  el.querySelectorAll('button[data-h]').forEach(function(b){
    b.addEventListener('click', function(){
      qEl.value = b.getAttribute('data-h');
      qEl.focus();
      run();
    });
  });
}
document.getElementById('histClear').addEventListener('click', clearHist);

"""
