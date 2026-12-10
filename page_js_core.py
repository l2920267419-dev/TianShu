# -*- coding: utf-8 -*-
"""前端核心：语言、主题、页签、匹配。"""
JS_CORE = r"""
function esc(s){
  return String(s == null ? '' : s).replace(/[&<>"]/g, function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];
  });
}
function copyText(txt, btn){
  function done(){
    btn.classList.add('done');
    var old = btn.textContent;
    btn.textContent = t('copied');
    setTimeout(function(){ btn.classList.remove('done'); btn.textContent = old; }, 1200);
  }
  function fallback(){
    var ta = document.createElement('textarea');
    ta.value = txt; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); done(); } catch(e){}
    document.body.removeChild(ta);
  }
  if(navigator.clipboard && navigator.clipboard.writeText){
    navigator.clipboard.writeText(txt).then(done, fallback);
  } else { fallback(); }
}
/* ---------- 语言 ---------- */
var LANG_KEY = 'tm_lang';
var LANG = 'zh';
var STR = {
  zh: {
    brand: '天枢',
    'brand.sub': '万器归枢',
    'nav.match': '匹配', 'nav.skills': '技能', 'nav.plugins': '插件', 'nav.store': '商店',
    'cnt.scanning': '正在检测…',
    'title.match': '需求匹配', 'sub.match': '一句话说清你要做什么，我来挑工具',
    'title.list': '技能清单', 'sub.list': '按软件分组，重名不去掉，只标注来源',
    'title.plug': '插件', 'sub.plug': '状态取自本机痕迹，授权以应用内为准',
    'title.store': '商店', 'sub.store': '从精选来源、GitHub 和 MCP 注册表里找，选中再装到本地',
    'theme.title': '切换主题', 'theme.dark': '深色', 'theme.light': '浅色',
    'lang.title': '切换语言',
    'btn.rescan': '重新检测', 'btn.rescanning': '扫描中…', 'btn.match': '匹配', 'btn.matching': '匹配中',
    'btn.clear': '清空', 'btn.close': '关闭', 'btn.cancel': '取消', 'btn.add': '添加',
    'btn.clearHist': '清理', 'hist.clearTitle': '清空最近搜索', 'hist.empty': '还没有搜索记录',
    'hist.cleared': '最近搜索已清理',
    'match.ph': '把需求原话贴进来，越具体越准。\n比如：我要做个能双击运行的小工具，发给同事用，数据存本地',
    'match.hint': '<span class="kbd">Enter</span> 直接匹配 <span class="kbd">Shift</span>+<span class="kbd">Enter</span> 换行',
    'match.note': '说场景就行，不用记名字。匹配看的是「你要做什么」，点名只是为了不让它跑偏。',
    'lb.recent': '最近',
    'lvl.hi': '很匹配', 'lvl.match': '匹配', 'lvl.ok': '可用', 'lvl.low': '参考',
    'copied': '已复制', 'prompt': '提示词', 'copyPrompt': '复制提示词', 'prompt.show': '查看提示词', 'prompt.hide': '收起提示词',
    'sect.main': '主用', 'sect.mainEm': '按这个来就对了', 'copyAll': '复制全部提示词',
    'sect.near': '最接近', 'sect.nearEm': '没十足把握，换个说法会更准',
    'empty.title': '这个说法没对上号', 'empty.tip': '把「做什么、给谁用、要什么结果」补齐，命中率会高很多',
    'sect.related': '可搭配', 'sect.relatedEm': '顺手带上会更完整',
    'sect.plug': '要连的插件', 'sect.plugEm': '需要主动调用外部服务',
    'plug.belongs': '属于', 'plug.evidence': '依据',
    'err.request': '请求失败', 'err.match': '匹配失败',
    'list.ph': '搜 skill 名字或用途', 'list.all': '全部', 'list.unique': '去重后 {0}',
    'list.skipped': '已排除安全测试类 {0}', 'list.count': '{0} 条', 'list.hits': '搜索命中 {0}',
    'list.empty': '没有匹配的条目', 'list.emptyTip': '换个关键词，或点「全部」看完整清单',
    'plug.count': '{0} 个', 'plug.empty': '没有检测到插件',
    'plug.emptyTip': '插件靠本机痕迹识别：本地二进制、MCP 配置或连接器 skill',
    'state.line': '<b>{0}</b> 个软件 · <b>{1}</b> 条 skill · <b>{2}</b> 个插件',
    'state.stamp': '上次扫描 {0}',
    'group.user': '用户安装', 'group.builtin': '内置',
    'status.localCli': '已安装 · 本地 CLI', 'status.cloud': '已配置 · 云端连接',
    'status.mcp': '已配置 · MCP 服务', 'status.localPlugin': '已安装 · 本地插件',
    'store.ph': '搜网上的技能或插件，比如 ppt / 视频 / github',
    'seg.skill': '技能', 'seg.local': '店内', 'seg.mcp': '插件 MCP',
    'store.localBuilding': '正在整理精选来源的技能清单，第一次要十几秒…',
    'store.localCount': '{0} 个来源 · {1} 个技能',
    'store.localFound': '店内找到 {0} 个技能',
    'store.localEmpty': '店里没有这个词',
    'store.localEmptyTip': '换个短一点的词，或切回「技能」搜全网',
    'store.localPartial': '有 {0} 个来源没读全，结果可能不全',
    'store.localSource': '来源说明匹配（{0} 个来源）',
    'store.localSrcOnly': '没有技能名命中，{0} 个来源的说明对得上',
    'store.localRepo': '来源：{0} · {1} 个技能',
    'store.localBack': '返回全部来源',
    'store.localSkills': '{0} 个技能',
    'store.indexFail': '整理店内技能失败',
    'repo.filter': '在这个仓库里筛技能',
    'store.add': '＋ 添加来源',
    'store.note': '技能来自 GitHub 上带 SKILL.md 的仓库，插件来自 MCP 官方注册表。搜之前可以先点一个精选来源，或者自己加一个。',
    'store.how': '怎么装',
    'store.howBody': '点开来源会列出仓库里所有 SKILL.md，选中一个点「安装」，程序会把这个技能目录整块复制到你指定的位置。<br>只解压文件，不执行任何代码；仓库是第三方的，装之前自己看一眼。<br>MCP 插件不会去改你的配置文件，只给一段能直接粘的 JSON。',
    'store.searching': '搜索中…', 'store.fail': '搜索失败', 'store.notFound': '没搜到',
    'store.foundQ': '「{0}」找到 {1} 个仓库，显示前 {2} 个',
    'store.exactQ': '「{0}」精确命中 {1} 个 · 另有 {2} 个词面相近',
    'store.exactOnly': '「{0}」精确命中 {1} 个',
    'store.related': '词面相近的 {0} 个',
    'store.show': '展开', 'store.hide': '收起',
    'store.noExact': '没有精确命中「{0}」，只有词面相近的结果',
    'store.recommend': '按 star 排序的推荐，共 {0} 个仓库',
    'store.noResult': '没有结果', 'store.noResultTip': '换个词，或者点「插件 MCP」去官方注册表找',
    'store.view': '看技能', 'store.updated': '更新 {0}',
    'store.mcpFound': 'MCP 官方注册表里找到 {0} 个{1}服务器',
    'store.mcpRelated': '与「{0}」相关的',
    'store.noResultMcp': '换个关键词试试，比如 github / slack / search',
    'store.transport': '传输 {0}', 'store.copyConfig': '复制配置',
    'store.reading': '正在读仓库…', 'store.listing': '列一下里面的技能', 'store.readFail': '读不出来',
    'store.offline': '离线：{0}，下面是上次的结果',
    'repo.target': '安装位置',
    'repo.installTo': '装到 {0}', 'repo.open': '在浏览器打开', 'repo.installed': '已在本地',    'repo.install': '安装', 'repo.installing': '安装中', 'repo.installedOk': '已安装',
    'repo.noSkill': '这个仓库里没有 SKILL.md', 'repo.noSkillTip': '换个来源看看',
    'repo.truncated': '仓库里的技能超过 40 个，只列了前 40 个。', 'repo.noDesc': '（无描述）',
    'repo.cancel': '取消', 'repo.cancelWait': '取消中', 'repo.retry': '重试',
    'repo.resume': '恢复安装', 'repo.cleanup': '清理',
    'job.title': '安装任务', 'job.stage.queued': '排队中',
    'job.stage.preparing': '检查中', 'job.stage.downloading': '下载中 {0}/{1}',
    'job.stage.starting': '启动中', 'job.stage.verifying': '校验中', 'job.stage.writing': '写入中',
    'job.stage.scanning': '刷新清单', 'job.stage.completed': '已完成',
    'job.stage.failed': '失败', 'job.stage.cancelled': '已取消',
    'job.stage.cancelling': '取消中', 'job.stage.interrupted': '上次未完成',
    'job.interrupted': '应用上次退出时任务没做完，可恢复或清理残留。',
    'job.cancelledTip': '任务已取消，已下载的部分会保留，重试可接着用。',
    'job.failedTip': '安装失败：{0}', 'job.cleaned': '残留已清理',
    'job.copied': '错误详情已复制', 'job.copyDetail': '复制错误详情',
    'toast.installed': '已装到 {0}：{1}（{2} 个文件）', 'toast.installFail': '安装失败',
    'toast.installSlow': '安装耗时较长，后台可能仍在写入；稍后点「重新检测」看看',
    'src.title': '添加来源', 'src.tip': '填一个 GitHub 仓库，形如 owner/repo。会先确认里面真有 SKILL.md 才加进来。',
    'src.repo': '仓库', 'src.name': '显示名（可空）',
    'src.added': '已添加来源：{0}', 'src.removed': '已移除来源：{0}',
    'src.confirm': '把「{0}」从来源里移除？',
    'src.needRepo': '先填仓库名，形如 owner/repo',
    'mine': '我的', 'customNote': '自建来源',
    'offlinePrefix': '离线：'
  },
  en: {
    brand: 'TIANSHU',
    'brand.sub': 'THE SKILL PIVOT',
    'nav.match': 'Match', 'nav.skills': 'Skills', 'nav.plugins': 'Plugins', 'nav.store': 'Store',
    'cnt.scanning': 'Scanning…',
    'title.match': 'Match a request', 'sub.match': 'Say what you want to build; I pick the tools',
    'title.list': 'Skills', 'sub.list': 'Grouped by app; duplicates kept and labelled',
    'title.plug': 'Plugins', 'sub.plug': 'Status from local traces; auth is up to each app',
    'title.store': 'Store', 'sub.store': 'Search curated sources, GitHub and the MCP registry, then install locally',
    'theme.title': 'Toggle theme', 'theme.dark': 'Dark', 'theme.light': 'Light',
    'lang.title': 'Switch language',
    'btn.rescan': 'Rescan', 'btn.rescanning': 'Scanning…', 'btn.match': 'Match', 'btn.matching': 'Matching',
    'btn.clear': 'Clear', 'btn.close': 'Close', 'btn.cancel': 'Cancel', 'btn.add': 'Add',
    'btn.clearHist': 'Clear', 'hist.clearTitle': 'Clear recent searches', 'hist.empty': 'No recent searches',
    'hist.cleared': 'Recent searches cleared',
    'match.ph': 'Paste the request as you would say it.\ne.g. I need a small tool my colleagues can double-click, data stays local',
    'match.hint': '<span class="kbd">Enter</span> to match <span class="kbd">Shift</span>+<span class="kbd">Enter</span> for a new line',
    'match.note': 'Describe the situation; no need to recall names. Matching reads what you want to do.',
    'lb.recent': 'Recent',
    'lvl.hi': 'Strong', 'lvl.match': 'Match', 'lvl.ok': 'Usable', 'lvl.low': 'Reference',
    'copied': 'Copied', 'prompt': 'Prompt', 'copyPrompt': 'Copy prompt', 'prompt.show': 'Show prompt', 'prompt.hide': 'Hide prompt',
    'sect.main': 'Use this', 'sect.mainEm': 'Follow this one', 'copyAll': 'Copy all prompts',
    'sect.near': 'Closest', 'sect.nearEm': 'Not fully sure, rephrase for better hits',
    'empty.title': 'Nothing matched', 'empty.tip': 'Add what you build, who it is for, and the outcome',
    'sect.related': 'Pairs well', 'sect.relatedEm': 'Add these for a complete run',
    'sect.plug': 'Plugins to connect', 'sect.plugEm': 'Needs an external service',
    'plug.belongs': 'via', 'plug.evidence': 'Evidence',
    'err.request': 'Request failed', 'err.match': 'Match failed',
    'list.ph': 'Search skill name or purpose', 'list.all': 'All', 'list.unique': '{0} unique',
    'list.skipped': '{0} security skills excluded', 'list.count': '{0} items', 'list.hits': '{0} hits',
    'list.empty': 'No matching items', 'list.emptyTip': 'Try another keyword, or click All',
    'plug.count': '{0}', 'plug.empty': 'No plugins detected',
    'plug.emptyTip': 'Plugins come from local traces: binaries, MCP config or connector skills',
    'state.line': '<b>{0}</b> apps · <b>{1}</b> skills · <b>{2}</b> plugins',
    'state.stamp': 'Scanned {0}',
    'group.user': 'User installed', 'group.builtin': 'Built-in',
    'status.localCli': 'Installed · local CLI', 'status.cloud': 'Configured · cloud',
    'status.mcp': 'Configured · MCP', 'status.localPlugin': 'Installed · local plugin',
    'store.ph': 'Search online skills or plugins, e.g. ppt / video / github',
    'seg.skill': 'Skills', 'seg.local': 'Store', 'seg.mcp': 'Plugins MCP',
    'store.localBuilding': 'Indexing store sources; first run takes a few seconds…',
    'store.localCount': '{0} sources · {1} skills',
    'store.localFound': '{0} skills in store',
    'store.localEmpty': 'Nothing in the store for that',
    'store.localEmptyTip': 'Try a shorter word, or switch back to Skills',
    'store.localPartial': '{0} sources failed; results may be incomplete',
    'store.localSource': 'Source matches ({0})',
    'store.localSrcOnly': 'No skill names matched; {0} sources do',
    'store.localRepo': '{0} · {1} skills',
    'store.localBack': 'All sources',
    'store.localSkills': '{0} skills',
    'store.indexFail': 'Could not index the store',
    'repo.filter': 'Filter skills in this repo',
    'store.add': '＋ Add source',
    'store.note': 'Skills come from GitHub repos that contain SKILL.md; plugins come from the MCP registry. Pick a source below or add your own.',
    'store.how': 'How installing works',
    'store.howBody': 'Open a source to list every SKILL.md, then hit Install — the skill folder is copied to the target you pick.<br>Files only, nothing is executed; repos are third-party, so check before installing.<br>MCP entries never touch your config, you get a JSON snippet to paste.',
    'store.searching': 'Searching…', 'store.fail': 'Search failed', 'store.notFound': 'Nothing found',
    'store.foundQ': '{0} repos for “{1}”, showing {2}',
    'store.exactQ': '“{0}”: {1} exact · {2} loosely related',
    'store.exactOnly': '“{0}”: {1} exact',
    'store.related': '{0} loosely related',
    'store.show': 'Show', 'store.hide': 'Hide',
    'store.noExact': 'No exact match for “{0}”; only loosely related ones',
    'store.recommend': 'Top repos by stars, {0} total',
    'store.noResult': 'No results', 'store.noResultTip': 'Try another word, or switch to Plugins MCP',
    'store.view': 'View skills', 'store.updated': 'updated {0}',
    'store.mcpFound': '{0} MCP servers found{1}',
    'store.mcpRelated': ' for “{0}”',
    'store.noResultMcp': 'Try a keyword such as github / slack / search',
    'store.transport': 'transport {0}', 'store.copyConfig': 'Copy config',
    'store.reading': 'Reading repo…', 'store.listing': 'Loading skills', 'store.readFail': 'Cannot load',
    'store.offline': 'Offline: {0} — showing last results',
    'repo.target': 'Target',
    'repo.installTo': 'Install to {0}', 'repo.open': 'Open in browser', 'repo.installed': 'Installed',
    'repo.install': 'Install', 'repo.installing': 'Installing', 'repo.installedOk': 'Installed',
    'repo.noSkill': 'No SKILL.md in this repo', 'repo.noSkillTip': 'Try another source',
    'repo.truncated': 'More than 40 skills; showing the first 40.', 'repo.noDesc': '(no description)',
    'repo.cancel': 'Cancel', 'repo.cancelWait': 'Cancelling', 'repo.retry': 'Retry',
    'repo.resume': 'Resume', 'repo.cleanup': 'Clean up',
    'job.title': 'Install jobs', 'job.stage.queued': 'Queued',
    'job.stage.preparing': 'Preparing', 'job.stage.downloading': 'Downloading {0}/{1}',
    'job.stage.starting': 'Starting', 'job.stage.verifying': 'Verifying', 'job.stage.writing': 'Writing',
    'job.stage.scanning': 'Refreshing list', 'job.stage.completed': 'Done',
    'job.stage.failed': 'Failed', 'job.stage.cancelled': 'Cancelled',
    'job.stage.cancelling': 'Cancelling', 'job.stage.interrupted': 'Interrupted',
    'job.interrupted': 'The app quit before this job finished. Resume it or clean up leftovers.',
    'job.cancelledTip': 'Cancelled. Verified files are kept for the next retry.',
    'job.failedTip': 'Install failed: {0}', 'job.cleaned': 'Leftovers cleaned',
    'job.copied': 'Error details copied', 'job.copyDetail': 'Copy error details',
    'toast.installed': 'Installed to {0}: {1} ({2} files)', 'toast.installFail': 'Install failed',
    'toast.installSlow': 'Still installing in the background; try Rescan in a moment',
    'src.title': 'Add a source', 'src.tip': 'Enter a GitHub repo as owner/repo. It is checked for SKILL.md first.',
    'src.repo': 'Repository', 'src.name': 'Display name (optional)',
    'src.added': 'Source added: {0}', 'src.removed': 'Source removed: {0}',
    'src.confirm': 'Remove “{0}” from sources?',
    'src.needRepo': 'Enter a repo like owner/repo',
    'mine': 'Mine', 'customNote': 'Custom source',
    'offlinePrefix': 'Offline: '
  }
};
function t(key){
  var s = (STR[LANG] && STR[LANG][key]) || STR.zh[key] || key;
  for(var i = 1; i < arguments.length; i++){
    s = s.split('{' + (i - 1) + '}').join(arguments[i]);
  }
  return s;
}
var HOST_EN = {'豆包': 'Doubao', 'Codex': 'Codex', 'Claude': 'Claude', 'Agnes': 'Agnes', 'DSH': 'DSH'};
function hostLabel(s){ return LANG === 'en' ? (HOST_EN[s] || s) : s; }
var STATUS_KEY = {
  '已安装 · 本地 CLI': 'status.localCli', '已配置 · 云端连接': 'status.cloud',
  '已配置 · MCP 服务': 'status.mcp', '已安装 · 本地插件': 'status.localPlugin'
};
function statusText(s){ return LANG === 'en' ? (STATUS_KEY[s] ? t(STATUS_KEY[s]) : s) : s; }
function groupText(g){
  if(LANG !== 'en') return g;
  if(g === '用户安装') return t('group.user');
  if(g === '内置') return t('group.builtin');
  return g;
}
function applyStatic(){
  document.documentElement.lang = (LANG === 'zh' ? 'zh-CN' : 'en');
  document.querySelectorAll('[data-i18n]').forEach(function(el){
    el.textContent = t(el.getAttribute('data-i18n'));
  });
  document.querySelectorAll('[data-ph]').forEach(function(el){
    el.setAttribute('placeholder', t(el.getAttribute('data-ph')));
  });
  document.querySelectorAll('[data-title]').forEach(function(el){
    el.setAttribute('title', t(el.getAttribute('data-title')));
  });
  document.getElementById('hint').innerHTML = t('match.hint');
  document.getElementById('langTx').textContent = (LANG === 'zh' ? 'EN' : '中');
}

/* ---------- 主题 ---------- */
var TKEY = 'tm_theme';
var PREF_READY = false;
function savePref(k, v){
  if(!PREF_READY) return;
  var o = {}; o[k] = v;
  fetch('/api/prefs', {method: 'POST', headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(o)}).catch(function(){});
}
function setTheme(th){
  document.documentElement.setAttribute('data-theme', th);
  document.getElementById('themeTx').textContent = (th === 'light' ? t('theme.dark') : t('theme.light'));
  try { localStorage.setItem(TKEY, th); } catch(e){}
}
(function(){
  var saved = 'dark';
  try { saved = localStorage.getItem(TKEY) || 'dark'; } catch(e){}
  if(saved !== 'light' && saved !== 'dark') saved = 'dark';
  setTheme(saved);
})();
document.getElementById('theme').addEventListener('click', function(){
  var cur = document.documentElement.getAttribute('data-theme');
  var next = cur === 'light' ? 'dark' : 'light';
  setTheme(next);
  savePref('theme', next);
});

/* ---------- 语言 ---------- */
(function(){
  try { LANG = localStorage.getItem(LANG_KEY) === 'en' ? 'en' : 'zh'; } catch(e){}
})();
setTheme(document.documentElement.getAttribute('data-theme') || 'dark');
function setLang(next){
  LANG = next === 'en' ? 'en' : 'zh';
  try { localStorage.setItem(LANG_KEY, LANG); } catch(e){}
  applyStatic();
  setTab(CUR);
  paintHist();
  if(DATA) paintState(DATA);
  if(STORE_READY){
    if(SEG === 'local') storeLocal(document.getElementById('sq').value.trim());
    else if(document.getElementById('sq').value.trim()) storeSearch();
    else if(STORE_HOME) storeIdle();
  }
  if(DRAWER_DATA) renderRepo(DRAWER_DATA);
  setTheme(document.documentElement.getAttribute('data-theme') || 'dark');
}
document.getElementById('lang').addEventListener('click', function(){
  setLang(LANG === 'zh' ? 'en' : 'zh');
  savePref('lang', LANG);
});

/* ---------- 页签 ---------- */
var CUR = 'match';
function setTab(id){
  CUR = id;
  document.querySelectorAll('.nav button').forEach(function(b){
    var on = b.dataset.tab === id;
    b.classList.toggle('on', on);
    if(on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
  });
  document.querySelectorAll('.panel').forEach(function(p){
    p.classList.toggle('on', p.id === 'p-' + id);
  });
  document.getElementById('title').textContent = t('title.' + id);
  document.getElementById('sub').textContent = t('sub.' + id);
  if(id === 'store'){ storeInit(); refreshJobs(); }
  window.scrollTo({top: 0, behavior: 'smooth'});
}
document.querySelectorAll('.nav button').forEach(function(b){
  b.addEventListener('click', function(){ setTab(b.dataset.tab); });
});
document.addEventListener('keydown', function(e){
  var tag = (e.target.tagName || '').toLowerCase();
  if(tag === 'input' || tag === 'textarea') return;
  if(e.key === '1') setTab('match');
  if(e.key === '2') setTab('list');
  if(e.key === '3') setTab('plug');
  if(e.key === '4') setTab('store');
});

/* ---------- 匹配 ---------- */
var out = document.getElementById('out');
var qEl = document.getElementById('q');
var goBtn = document.getElementById('go');

function lvlOf(pct){
  if(pct >= 85) return [t('lvl.hi'), 'hi'];
  if(pct >= 70) return [t('lvl.match'), 'hi'];
  if(pct >= 56) return [t('lvl.ok'), ''];
  return [t('lvl.low'), ''];
}
function promptHTML(prompt){
  return '<div class="act"><button class="prompt-toggle" data-prompt-toggle aria-expanded="false">' +
    t('prompt.show') + '<span class="chev" aria-hidden="true">⌄</span></button>' +
    '<button data-copy="' + esc(prompt) + '">' + t('copyPrompt') + '</button>' +
    '<div class="ptext" hidden><span class="plabel">' + t('prompt') + '</span>' + esc(prompt) + '</div></div>';
}
function rowHTML(item, idx, offset){
  var n = idx + (offset || 0) + 1;
  var pct = Math.round((item.score || 0) * 100);
  var lv = lvlOf(pct);
  var why = (item.why || []).map(function(w){ return '<span>' + esc(w) + '</span>'; }).join('');
  var prompt = item.prompt || item.action || '';
  return '<div class="row"><span class="idx">' + (n < 10 ? '0' : '') + n + '</span>' +
    '<div class="body"><div class="head"><span class="nm">' + esc(item.name) + '</span>' +
    '<span class="src">' + esc(item.source) + '</span></div>' +
    '<p title="' + esc(item.desc) + '">' + esc(item.desc) + '</p>' +
    (why ? '<div class="why">' + why + '</div>' : '') +
    (prompt ? promptHTML(prompt) : '') + '</div>' +
    '<div class="conf ' + lv[1] + '"><span class="cv" title="' + pct + '%">' + lv[0] + '</span></div></div>';
}

var EG = {
  zh: [
    ['做个能双击运行的小工具', '我要做个能双击运行的小工具，发给同事用，数据存本地'],
    ['把这个报错查清楚', '这段代码报错了，我找不到原因，先帮我定位根因'],
    ['做张活动海报', '帮我做张活动海报，竖版的，周末用']
  ],
  en: [
    ['Build a tiny desktop tool', 'I need a small tool my colleagues can double-click, data stays local'],
    ['Trace this error', "This code throws an error and I can't find the cause, help me locate the root cause"],
    ['Make an event poster', 'Make me an event poster, portrait, needed this weekend']
  ]
};

function render(d){
  var html = '';
  var all = (d.strong || []).slice();
  var strong = all.filter(function(x){ return (x.score || 0) >= 0.70; }).slice(0, 2);
  var picked = {};
  strong.forEach(function(x){ picked[x.name + '|' + x.source] = 1; });
  var related = all.filter(function(x){ return !picked[x.name + '|' + x.source]; })
                   .concat(d.related || []).slice(0, 6);

  if(strong.length){
    var allText = strong.concat(related).map(function(x){ return x.prompt || x.action; })
      .concat((d.plugins || []).map(function(p){ return p.prompt || ''; }).filter(Boolean))
      .join('\n\n---\n\n');
    html += '<div class="sect"><div class="sect-h"><h2>' + t('sect.main') + '</h2><em>' + t('sect.mainEm') + '</em><span class="rule"></span>' +
            '<button class="copyall" data-copy="' + esc(allText) + '">' + t('copyAll') + '</button></div><div class="sheet">';
    strong.forEach(function(it, i){ html += rowHTML(it, i); });
    html += '</div></div>';
  } else if(related.length){
    var relText = related.map(function(x){ return x.prompt || x.action; })
      .concat((d.plugins || []).map(function(p){ return p.prompt || ''; }).filter(Boolean))
      .join('\n\n---\n\n');
    html += '<div class="sect"><div class="sect-h"><h2>' + t('sect.near') + '</h2><em>' + t('sect.nearEm') + '</em><span class="rule"></span>' +
            '<button class="copyall" data-copy="' + esc(relText) + '">' + t('copyAll') + '</button></div><div class="sheet">';
    related.forEach(function(it, i){ html += rowHTML(it, i); });
    html += '</div></div>';
    related = [];
  } else {
    var eg = (EG[LANG] || EG.zh).map(function(x){
      return '<button data-eg="' + esc(x[1]) + '">' + esc(x[0]) + '</button>';
    }).join('');
    html += '<div class="sect"><div class="empty">' +
      '<svg class="ic" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="17" cy="17" r="10"/><path d="M25 25l8 8" stroke-linecap="round"/></svg>' +
      '<h3>' + t('empty.title') + '</h3><p>' + t('empty.tip') + '</p>' +
      '<div class="egs">' + eg + '</div></div></div>';
  }

  if(related.length){
    html += '<div class="sect"><div class="sect-h"><h2>' + t('sect.related') + '</h2><em>' + t('sect.relatedEm') + '</em><span class="rule"></span></div><div class="sheet">';
    related.forEach(function(it, i){ html += rowHTML(it, i, strong.length); });
    html += '</div></div>';
  }

  if(d.plugins && d.plugins.length){
    html += '<div class="sect"><div class="sect-h"><h2>' + t('sect.plug') + '</h2><em>' + t('sect.plugEm') + '</em><span class="rule"></span></div><div class="pgrid">';
    d.plugins.forEach(function(p){
      var pp = p.prompt || '';
      html += '<div class="plug"><div class="ph"><span class="nm">' + esc(p.name) + '</span>' +
        '<span class="st ' + (p.kind === 'no' ? 'no' : '') + '">' + esc(statusText(p.status)) + '</span></div>' +
        '<p>' + esc(p.desc) + '</p>' +
        (pp ? promptHTML(pp) : '') +
        '<div class="ev"><em>' + t('plug.belongs') + '</em><span>' + esc(hostLabel(p.host)) + '</span></div></div>';
    });
    html += '</div></div>';
  }

  out.innerHTML = html;
  out.querySelectorAll('button[data-copy]').forEach(function(b){
    b.addEventListener('click', function(){ copyText(b.getAttribute('data-copy'), b); });
  });
  out.querySelectorAll('[data-prompt-toggle]').forEach(function(b){
    b.addEventListener('click', function(){
      var p = b.parentElement.querySelector('.ptext');
      if(!p) return;
      var open = p.hasAttribute('hidden');
      if(open) p.removeAttribute('hidden'); else p.setAttribute('hidden', '');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      if(b.firstChild) b.firstChild.nodeValue = open ? t('prompt.hide') : t('prompt.show');
    });
  });
  out.querySelectorAll('button[data-eg]').forEach(function(b){
    b.addEventListener('click', function(){
      qEl.value = b.getAttribute('data-eg');
      qEl.focus();
      run();
    });
  });
}

function run(){
  var q = qEl.value.trim();
  if(!q){ qEl.focus(); return; }
  goBtn.disabled = true; goBtn.textContent = t('btn.matching');
  fetch('/api/match', {method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({query:q})})
    .then(function(r){ return r.json(); })
    .then(function(d){ render(d); pushHist(q); })
    .catch(function(e){
      out.innerHTML = '<div class="sect"><div class="empty"><h3>' + t('err.request') + '</h3><p>' + esc(e.message) + '</p></div></div>';
    })
    .finally(function(){ goBtn.disabled = false; goBtn.textContent = t('btn.match'); });
}
goBtn.addEventListener('click', run);
qEl.addEventListener('keydown', function(e){
  if(e.key === 'Enter' && !e.shiftKey){ e.preventDefault(); run(); }
});

"""
