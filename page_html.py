# -*- coding: utf-8 -*-
"""界面 HTML 外壳；CSS/JS 由 page.py 注入，模板本身不持有样式值。"""
HTML = r"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="tm-token" content="__TM_TOKEN__">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230b0c0e'/%3E%3Cpath d='M16 4l3.4 8.6L28 16l-8.6 3.4L16 28l-3.4-8.6L4 16l8.6-3.4z' fill='%23d6ae72'/%3E%3Ccircle cx='16' cy='16' r='1.8' fill='%230b0c0e'/%3E%3C/svg%3E">
<title>天枢</title>
<style>__CSS__</style>
</head>
<body>
<div class="app">
  <aside class="rail">
    <div class="brand">
      <div class="mark">枢</div>
      <div class="tx"><div class="n" data-i18n="brand">天枢</div><div class="s" data-i18n="brand.sub">万器归枢</div></div>
    </div>
    <nav class="nav" aria-label="主导航 / Main navigation">
      <button data-tab="match" class="on">
        <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8.5" cy="8.5" r="5"/><path d="M12.5 12.5L16 16" stroke-linecap="round"/></svg>
        <span data-i18n="nav.match">匹配</span><span class="kbd">1</span>
      </button>
      <button data-tab="list">
        <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M3 5.5h14M3 10h14M3 14.5h9"/></svg>
        <span data-i18n="nav.skills">技能</span><span class="kbd">2</span>
      </button>
      <button data-tab="plug">
        <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M7.5 3v3M12.5 3v3"/><rect x="4.5" y="6" width="11" height="11" rx="2.5"/><path d="M4.5 11h11"/></svg>
        <span data-i18n="nav.plugins">插件</span><span class="kbd">3</span>
      </button>
      <button data-tab="store">
        <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3.8 7.2h12.4l-.9 8.3a1.2 1.2 0 0 1-1.2 1.1H5.9a1.2 1.2 0 0 1-1.2-1.1l-.9-8.3Z"/><path d="M7.3 7.2a2.7 2.7 0 0 1 5.4 0" stroke-linecap="round"/></svg>
        <span data-i18n="nav.store">商店</span><span class="kbd">4</span>
      </button>
    </nav>
    <div class="rail-foot">
      <div id="cnt" data-i18n="cnt.scanning" aria-live="polite">正在检测…</div>
      <div class="tm" id="tstamp"></div>
    </div>
  </aside>

  <div class="main" role="main">
    <header class="bar">
      <div class="tt">
        <h1 id="title">需求匹配</h1>
        <p id="sub"></p>
      </div>
      <div class="right">
        <button class="ghost" id="lang" data-title="lang.title"><span id="langTx">EN</span></button>
        <button class="ghost" id="theme" data-title="theme.title">
          <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10" cy="10" r="4"/><path d="M10 2.5v2M10 15.5v2M2.5 10h2M15.5 10h2M4.7 4.7l1.4 1.4M13.9 13.9l1.4 1.4M15.3 4.7l-1.4 1.4M6.1 13.9l-1.4 1.4" stroke-linecap="round"/></svg>
          <span id="themeTx">浅色</span>
        </button>
        <button class="ghost" id="rescan">
          <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M16 10a6 6 0 1 1-1.8-4.3"/><path d="M16 3.5V7h-3.5"/></svg>
          <span data-i18n="btn.rescan">重新检测</span>
        </button>
      </div>
    </header>

    <div class="stage">
      <section class="panel on" id="p-match">
        <div class="composer">
          <textarea id="q" rows="2" data-ph="match.ph" aria-label="需求描述 / Requirement"></textarea>
          <div class="composer-bar">
            <span class="hint" id="hint"></span>
            <button class="go" id="go" data-i18n="btn.match">匹配</button>
          </div>
        </div>

        <div class="rowline" id="histRow">
          <span class="lb" data-i18n="lb.recent">最近</span>
          <div class="hist" id="hist"></div>
          <button class="hist-clear" id="histClear" style="display:none" data-i18n="btn.clearHist" data-title="hist.clearTitle">清理</button>
        </div>

        <div class="note" data-i18n="match.note">说场景就行，不用记名字。匹配看的是「你要做什么」，点名只是为了不让它跑偏。</div>
        <div id="out" aria-live="polite"></div>
      </section>

      <section class="panel" id="p-list">
        <div class="switches" id="switches"></div>
        <div class="search" id="sbar">
          <svg class="ic" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8.5" cy="8.5" r="5"/><path d="M12.5 12.5L16 16" stroke-linecap="round"/></svg>
          <input id="lq" type="text" data-ph="list.ph" aria-label="搜索技能 / Search skills">
          <button class="clr" id="lqclr" data-title="btn.clear" aria-label="清空 / Clear">×</button>
        </div>
        <div id="hosts"></div>
      </section>

      <section class="panel" id="p-plug">
        <div id="phosts"></div>
      </section>

      <section class="panel" id="p-store">
        <div class="store-top">
          <div class="search wide" id="sbar2">
            <svg class="ic" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8.5" cy="8.5" r="5"/><path d="M12.5 12.5L16 16" stroke-linecap="round"/></svg>
            <input id="sq" type="text" data-ph="store.ph" aria-label="搜索商店 / Search store">
            <button class="clr" id="sqclr" data-title="btn.clear" aria-label="清空 / Clear">×</button>
          </div>
          <div class="seg" id="seg">
            <button data-kind="skill" class="on" data-i18n="seg.skill">技能</button>
            <button data-kind="local" data-i18n="seg.local">店内</button>
            <button data-kind="mcp" data-i18n="seg.mcp">插件 MCP</button>
          </div>
          <button class="ghost addbtn" id="addSrc"><span data-i18n="store.add">＋ 添加来源</span></button>
        </div>
        <div class="store-note" id="storeNote"></div>
        <div class="localbar" id="localBar"><span data-i18n="repo.target">安装位置</span>
          <select class="tsel" id="localTarget"></select></div>
        <div class="jobbar" id="jobBar" aria-live="polite"></div>
        <div id="storeBody"></div>
      </section>

      <div class="drawer" id="drawer">
        <div class="drawer-bg" data-close="1"></div>
        <aside class="drawer-panel">
          <div class="drawer-head">
            <div style="min-width:0">
              <h3 id="dTitle">仓库</h3>
              <p id="dSub"></p>
            </div>
            <button class="x" data-close="1" data-title="btn.close">×</button>
          </div>
          <div class="dfilter"><input id="dFilter" type="text" data-ph="repo.filter" spellcheck="false" aria-label="筛选仓库技能 / Filter skills"></div>
          <div class="drawer-body" id="drawerBody"></div>
        </aside>
      </div>
      <div class="toast" id="toast"></div>

      <div class="modal" id="asrc">
        <div class="modal-bg" data-close-src="1"></div>
        <div class="modal-box">
          <h3 data-i18n="src.title">添加来源</h3>
          <p data-i18n="src.tip">填一个 GitHub 仓库，形如 owner/repo。会先确认里面真有 SKILL.md 才加进来。</p>
          <label class="fld"><span data-i18n="src.repo">仓库</span>
            <input id="srcRepo" placeholder="owner/repo" spellcheck="false"></label>
          <label class="fld"><span data-i18n="src.name">显示名（可空）</span>
            <input id="srcLabel" placeholder=""></label>
          <div class="modal-act">
            <button class="btn" data-close-src="1" data-i18n="btn.cancel">取消</button>
            <button class="btn pri" id="srcOk" data-i18n="btn.add">添加</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
<div class="win-frame" aria-hidden="true"></div>

<script>
(function(){
  var meta = document.querySelector('meta[name="tm-token"]');
  var token = meta ? meta.content : "";
  var originalFetch = window.fetch.bind(window);
  window.fetch = function(input, init){
    var url = typeof input === "string" ? input : (input && input.url) || "";
    var path = url.split("?")[0];
    if(path !== "/api" && path.indexOf("/api/") !== 0 && path.indexOf(location.origin + "/api/") !== 0){
      return originalFetch(input, init);
    }
    init = init || {};
    var headers = new Headers(init.headers || {});
    headers.set("X-TianShu-Token", token);
    init.headers = headers;
    return originalFetch(input, init);
  };
})();
</script>
<script>__JS__</script>
</body>
</html>
"""
