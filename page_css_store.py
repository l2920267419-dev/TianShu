# -*- coding: utf-8 -*-
"""商店、抽屉、空状态与响应式样式。"""
CSS_STORE = r"""/* ---------- 商店 ---------- */
  .store-top{display:flex;gap:12px;align-items:center;margin-bottom:12px;flex-wrap:wrap}
  .search.wide{flex:1;min-width:260px;margin:0;max-width:none}
  .seg{display:inline-flex;border:1px solid var(--line);border-radius:8px;padding:2px;background:var(--surface)}
  .seg button{appearance:none;border:none;background:none;font-family:inherit;font-size:12.5px;
    color:var(--sub);padding:5px 13px;border-radius:6px;cursor:pointer;transition:.14s}
  .seg button.on{background:var(--ink);color:var(--bg)}
  .store-note{font-size:11.5px;color:var(--faint);margin-bottom:16px;line-height:1.7}
  .store-note .warn{color:var(--warn)}
  .slist{border:1px solid var(--line);border-radius:8px;background:var(--sheet);overflow:hidden}
  .srow{display:grid;grid-template-columns:1fr auto;gap:16px;padding:13px 16px;
    border-top:1px solid var(--line);align-items:center;transition:background .14s}
  .srow:first-child{border-top:none}
  .srow:hover{background:var(--surface2)}
  .srow .nm{font-size:13.5px;font-weight:600;letter-spacing:-.005em;overflow-wrap:anywhere}
  .srow .ds{font-size:12px;color:var(--sub);margin-top:2px;line-height:1.55;
    display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .srow .meta{font-size:10.5px;color:var(--faint);margin-top:4px;display:flex;gap:10px;flex-wrap:wrap}
  .srow .meta b{font-weight:500;color:var(--sub)}
  .relbar{display:flex;align-items:center;gap:10px;margin:20px 0 10px;padding-top:14px;
    border-top:1px solid var(--line);font-size:12px;color:var(--faint)}
  .relbar .btn{margin-left:auto;height:28px;padding:0 12px;font-size:12px}
  .localbar{display:none;align-items:center;gap:8px;margin:10px 0 12px;font-size:11px;color:var(--faint)}
  .localbar.on{display:flex}
  .jobbar{display:none;margin:0 0 14px;border:1px solid var(--line);border-radius:8px;background:var(--sheet);overflow:hidden}
  .jobbar.on{display:block}
  .jobrow{display:flex;align-items:center;gap:10px;padding:9px 12px;border-top:1px solid var(--line);
    font-size:11.5px;color:var(--sub);flex-wrap:wrap}
  .jobrow:first-child{border-top:none}
  .jobrow .jname{font-weight:600;color:var(--ink2);overflow-wrap:anywhere;max-width:46%}
  .jobrow .jstage{color:var(--faint);font-size:11px}
  .jobrow .jerr{color:var(--warn);font-size:11px;flex-basis:100%;padding-left:2px}
  .jobrow .jops{margin-left:auto;display:flex;gap:6px}
  .jobrow .btn{height:26px;padding:0 9px;font-size:11px}
  .jobdot{width:6px;height:6px;border-radius:50%;background:var(--faint);flex:none}
  .jobdot.run{background:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
  .jobdot.err{background:var(--warn)}
  .jobdot.ok{background:var(--ok)}
  .btn{appearance:none;border:1px solid var(--line);background:var(--surface);color:var(--ink2);
    border-radius:6px;padding:5px 12px;font-size:12px;font-family:inherit;cursor:pointer;
    transition:.14s;white-space:nowrap}
  .btn:hover{border-color:var(--line2);background:var(--hover)}
  .btn.pri{background:var(--ink);color:var(--bg);border-color:var(--ink)}
  .btn.pri:hover{opacity:.88}
  .btn:disabled{opacity:.45;cursor:default}
  .btn.done{color:var(--ok);border-color:var(--ok);background:transparent}
  .grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
  @media (max-width:1080px){.grid2{grid-template-columns:1fr}.grid3{grid-template-columns:1fr 1fr}}
  @media (max-width:760px){.grid3{grid-template-columns:1fr}}
  .card{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:14px 16px;
    display:flex;flex-direction:column;gap:3px;transition:.15s;cursor:pointer}
  .card:hover{border-color:var(--line2);box-shadow:var(--shadow)}
  .card .t{font-size:13px;font-weight:600;letter-spacing:-.005em}
  .card .s{font-size:11.5px;color:var(--sub)}
  .card .r{font-size:10.5px;color:var(--faint);font-family:"Cascadia Mono",Consolas,monospace;margin-top:2px}

  .drawer{position:fixed;inset:0;z-index:60;display:none}
  .drawer.on{display:block}
  .drawer-bg{position:absolute;inset:0;background:rgba(18,16,13,.32);backdrop-filter:blur(2px)}
  .drawer-panel{position:absolute;top:0;right:0;bottom:0;width:min(580px,94vw);background:var(--bg);
    border-left:1px solid var(--line);display:flex;flex-direction:column;animation:slide .22s ease}
  @keyframes slide{from{transform:translateX(20px);opacity:.5}to{transform:none;opacity:1}}
  .drawer-head{padding:22px 24px 14px;border-bottom:1px solid var(--line);display:flex;gap:12px;align-items:flex-start}
  .drawer-head .x{margin-left:auto;appearance:none;background:none;border:none;color:var(--faint);
    font-size:21px;cursor:pointer;line-height:1;padding:0 2px}
  .drawer-head .x:hover{color:var(--ink)}
  .drawer-head h3{margin:0;font-size:15.5px;font-weight:600;letter-spacing:-.01em;overflow-wrap:anywhere}
  .drawer-head p{margin:4px 0 0;font-size:11.5px;color:var(--sub);line-height:1.6}
  .drawer-body{padding:14px 24px 44px;overflow:auto;flex:1}
  .dfilter{padding:10px 24px;border-bottom:1px solid var(--line);flex:none}
  .dfilter input{width:100%;height:32px;border:1px solid var(--line);border-radius:6px;
    background:var(--surface);color:var(--ink);font-family:inherit;font-size:12.5px;padding:0 10px;outline:none}
  .dfilter input:focus{border-color:var(--line2)}
  .dbar{display:flex;gap:8px;align-items:center;margin-bottom:10px;flex-wrap:wrap}
  .dbar .lb{font-size:11px;color:var(--faint)}
  .tsel{
    height:31px;padding:0 10px;border-radius:6px;border:1px solid var(--line);
    background:var(--surface2);color:var(--ink2);font-size:11px;outline:none;cursor:pointer;
  }
  .tsel:focus{border-color:rgba(201,164,106,.45);box-shadow:0 0 0 3px var(--accent-soft)}
  .tsel{appearance:none;font-family:inherit;font-size:11.5px;color:var(--ink2);background:var(--surface);
    border:1px solid var(--line);border-radius:6px;padding:4px 8px;cursor:pointer}
  .dskill{display:flex;gap:14px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--line)}
  .dskill .nm{font-size:13px;font-weight:600;overflow-wrap:anywhere}
  .dskill .ds{font-size:11.5px;color:var(--sub);margin-top:2px;line-height:1.6;
    display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .dskill .rt{flex:none;padding-top:2px}
  .toast{position:fixed;left:50%;bottom:30px;transform:translate(-50%,12px);background:var(--ink);
    color:var(--bg);font-size:12.5px;padding:9px 16px;border-radius:8px;opacity:0;pointer-events:none;
    transition:.2s;z-index:80;max-width:80vw;text-align:center}
  .toast.on{opacity:1;transform:translate(-50%,0)}

  /* ---------- 空状态 ---------- */
  .empty{padding:56px 0;text-align:center}
  .empty .ic{width:34px;height:34px;margin:0 auto 12px;color:var(--line2)}
  .empty h3{margin:0 0 5px;font-size:14px;font-weight:600;color:var(--ink2);letter-spacing:-.01em}
  .empty p{margin:0;font-size:12.5px;color:var(--faint)}
  .empty .egs{justify-content:center;margin-top:16px}
  .empty .egs button{border-color:var(--line)}

  @media (max-width:860px){
    .rail{width:64px;padding:18px 8px}
    .brand .tx,.nav button span,.rail-foot{display:none}
    .nav button{justify-content:center}
    .bar{padding:24px 22px 0}
    .stage{padding:20px 22px 48px}
    .row{grid-template-columns:20px 1fr;gap:10px}
    .conf{grid-column:2;flex-direction:row;align-items:center;padding-top:6px}
  }
  .card{position:relative}
  .card .del{position:absolute;top:6px;right:6px;width:20px;height:20px;line-height:18px;text-align:center;
    border:none;background:transparent;color:var(--faint);border-radius:4px;cursor:pointer;font-size:13px;
    opacity:0;transition:.14s}
  .card:hover .del{opacity:1}
  .card .del:hover{background:var(--hover);color:var(--ink)}
  .addbtn{height:32px;white-space:nowrap}
  .modal{position:fixed;inset:0;z-index:80;display:none}
  .modal.on{display:grid;place-items:center}
  .modal-bg{position:absolute;inset:0;background:rgba(0,0,0,.42)}
  .modal-box{position:relative;width:430px;background:var(--surface);border:1px solid var(--line);
    border-radius:8px;padding:22px;box-shadow:var(--shadow)}
  .modal-box h3{margin:0 0 4px;font-size:15px;font-weight:600}
  .modal-box>p{margin:0 0 16px;font-size:12px;color:var(--sub);line-height:1.6}
  .fld{display:block;margin-bottom:12px}
  .fld span{display:block;font-size:11px;color:var(--faint);letter-spacing:.08em;text-transform:uppercase;margin-bottom:5px}
  .fld input{width:100%;height:34px;border:1px solid var(--line2);border-radius:6px;background:var(--surface2);
    color:var(--ink);font-family:inherit;font-size:13px;padding:0 10px;outline:none}
  .fld input:focus{border-color:var(--ink2);box-shadow:0 0 0 3px var(--accent-soft)}
  .modal-act{display:flex;justify-content:flex-end;gap:8px;margin-top:18px}
  .modal-act .btn{height:32px;padding:0 16px}

  /* ============================================================
     v5 visual layer — Obsidian & Brass
     只改视觉，不改任何数据与交互逻辑
     ============================================================ */
  html{background:var(--bg);scrollbar-color:var(--scroll) transparent;scrollbar-width:thin}
  ::-webkit-scrollbar{width:10px;height:10px}
  ::-webkit-scrollbar-track{background:transparent}
  ::-webkit-scrollbar-thumb{
    background:var(--scroll);border:3px solid transparent;background-clip:content-box;border-radius:8px;
  }
  ::-webkit-scrollbar-thumb:hover{background:var(--line2);background-clip:content-box}
  body{font-family:var(--font-ui);background:var(--bg);color:var(--ink);font-size:var(--fs-body);line-height:1.6;
    font-optical-sizing:auto;text-rendering:optimizeLegibility;
    font-feature-settings:"kern" 1,"liga" 1,"calt" 1;
    -webkit-font-smoothing:antialiased;letter-spacing:.005em}
  body::before{
    content:"";position:fixed;inset:0;z-index:0;pointer-events:none;
    background:
      radial-gradient(900px 560px at 82% -12%,var(--halo),transparent 62%),
      radial-gradient(700px 520px at -10% 108%,var(--halo2),transparent 66%),
      linear-gradient(180deg,rgba(255,255,255,.012),transparent 32%);
  }
  body::after{
    content:"";position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.3;
    background-image:radial-gradient(circle at 1px 1px,var(--grain) 1px,transparent 1.2px);
    background-size:5px 5px;
  }
  .app{position:relative;z-index:1}
  .win-frame{
    position:fixed;inset:0;z-index:80;pointer-events:none;
    border:1px solid rgba(255,255,255,.08);
    box-shadow:inset 0 0 0 1px rgba(0,0,0,.12);
  }
  :root[data-theme="light"] .win-frame{
    border-color:rgba(74,93,124,.2);
    box-shadow:inset 0 0 0 1px rgba(255,255,255,.55);
  }
  ::selection{background:var(--accent-soft);color:var(--ink)}
  :where(button,a,input,textarea,select,[tabindex]):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  button:disabled,[aria-disabled="true"]{opacity:.45;cursor:not-allowed}
  .go:active:not(:disabled),.btn:active:not(:disabled),.ghost:active:not(:disabled),.nav button:active:not(:disabled),.seg button:active:not(:disabled){transform:translateY(1px)}
  textarea:focus-visible,input:focus-visible,select:focus-visible{outline:none}
  button,input,textarea,select{font-family:inherit}
  button{cursor:pointer}
  .rail{
    width:248px;padding:var(--sp-5) var(--sp-4) var(--sp-4);position:sticky;z-index:2;
    background:linear-gradient(180deg,var(--rail-top),var(--rail-bottom) 72%);
    border-right:1px solid var(--line);
    box-shadow:inset -1px 0 0 var(--rail-line),18px 0 50px rgba(0,0,0,.1);
  }
  .rail::before{
    content:"";position:absolute;left:0;right:0;top:0;height:180px;pointer-events:none;
    background:radial-gradient(220px 150px at 20% 0%,var(--rail-glow),transparent 70%);
  }
  .brand{padding:0 10px 26px;gap:12px;position:relative}
  .mark{
    width:32px;height:32px;border:1px solid rgba(201,164,106,.45);border-radius:8px;
    background:linear-gradient(145deg,rgba(201,164,106,.2),rgba(201,164,106,.03));
    color:var(--accent);font-family:var(--font-brand);font-size:17px;font-weight:700;
    letter-spacing:0;box-shadow:0 6px 18px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.14);
  }
  .brand .n{font-family:var(--font-brand);font-size:17px;font-weight:700;letter-spacing:.02em;line-height:1.3}
  .brand .s{font-family:var(--font-ui);font-size:8.5px;font-weight:500;letter-spacing:.14em;color:var(--accent);opacity:.76}
  .nav{gap:4px}
  .nav::before{
    content:"WORKSPACE";padding:0 12px 9px;font-family:var(--font-mono);
    font-size:7.5px;letter-spacing:.2em;color:var(--faint);opacity:.55;
  }
  .nav button{
    height:38px;padding:0 12px;border-radius:8px;gap:11px;font-size:12.5px;color:var(--sub);
    transition:background .16s,color .16s,border-color .16s,transform .16s;
  }
  .nav button svg{width:16px;height:16px;opacity:.62;transition:opacity .16s,color .16s}
  .nav button .kbd{display:none}
  .nav button:hover{background:var(--rail-hover);color:var(--ink2)}
  .nav button:hover svg{opacity:.9}
  .nav button.on{
    background:linear-gradient(90deg,var(--accent-soft),var(--rail-on));
    border:1px solid transparent;color:var(--ink);font-weight:600;
    box-shadow:inset 2px 0 0 var(--accent),0 8px 20px rgba(0,0,0,.1);
  }
  .nav button.on svg{opacity:1;color:var(--accent)}
  .nav button.on::after{
    content:"";position:absolute;right:12px;width:4px;height:4px;border-radius:1px;
    background:var(--accent);box-shadow:0 0 10px rgba(201,164,106,.65);transform:rotate(45deg);
  }
  .rail-foot{
    margin-top:auto;padding:12px 13px 11px;border:1px solid var(--line);border-radius:8px;
    background:var(--surface);box-shadow:0 1px 0 rgba(255,255,255,.035) inset;
    font-size:10.5px;color:var(--faint);letter-spacing:.02em;
  }
  .rail-foot::before{
    content:"INDEX STATUS";display:block;margin-bottom:6px;font-family:var(--font-mono);
    font-size:7.5px;letter-spacing:.18em;color:var(--accent);opacity:.6;
  }
  .rail-foot b{color:var(--ink2);font-weight:600}
  .rail-foot .tm{display:block;margin-top:3px;font-family:var(--font-mono);font-size:9px;opacity:.7}

  .bar{padding:var(--sp-6) var(--sp-8) var(--sp-5);align-items:flex-end;border-bottom:1px solid var(--line)}
  .bar .tt{position:relative}
  .bar .tt::before{
    content:"TIANSHU / LOCAL SKILL INDEX";display:block;margin-bottom:9px;
    font-family:var(--font-mono);font-size:8.5px;font-weight:500;letter-spacing:.2em;
    color:var(--accent);opacity:.68;white-space:nowrap;
  }
  .bar h1{
    font-family:var(--font-brand);font-size:var(--fs-display);font-weight:700;
    letter-spacing:-.025em;line-height:1.16;color:var(--ink);
  }
  .bar p{margin-top:7px;font-size:12px;color:var(--sub);letter-spacing:.005em}
  .bar .right{gap:8px}
  .ghost{
    height:34px;padding:0 12px;border-radius:8px;border-color:var(--line);
    background:rgba(255,255,255,.025);color:var(--sub);font-size:11.5px;letter-spacing:.02em;
    transition:background .16s,border-color .16s,color .16s,transform .16s;
  }
  .ghost:hover{background:var(--surface);border-color:rgba(201,164,106,.42);color:var(--ink);transform:translateY(-1px)}
  .ghost svg{width:13px;height:13px;color:var(--accent);opacity:.8}
  .stage{padding:var(--sp-5) var(--sp-8) var(--sp-9)}

  .composer{
    position:relative;overflow:hidden;border:1px solid var(--line2);border-radius:var(--r-lg);
    padding:22px 24px 15px;
    background:linear-gradient(180deg,rgba(255,255,255,.04),rgba(255,255,255,.012)),var(--surface);
    box-shadow:var(--shadow);transition:border-color .2s,box-shadow .2s,transform .2s;
  }
  .composer::before{
    content:"";position:absolute;left:12%;right:12%;top:0;height:1px;
    background:linear-gradient(90deg,transparent,rgba(201,164,106,.6),transparent);
    opacity:.75;
  }
  .composer:focus-within{
    border-color:rgba(201,164,106,.58);
    box-shadow:0 0 0 4px var(--accent-soft),0 24px 54px rgba(0,0,0,.3);
    transform:translateY(-1px);
  }
  textarea{min-height:66px;font-size:17px;line-height:1.7;letter-spacing:-.012em}
  textarea::placeholder{color:var(--faint);opacity:.9}
  .composer-bar{margin-top:14px;padding-top:14px;border-top-color:var(--line)}
  .composer-bar .hint{font-size:10.5px;color:var(--faint);letter-spacing:.02em}
  .kbd{background:var(--well);border-color:var(--line);color:var(--sub);font-size:9.5px}
  .go{
    height:38px;padding:0 24px;border-radius:8px;
    background:linear-gradient(180deg,#e4cda0,var(--accent));color:var(--on-accent);
    box-shadow:0 1px 0 rgba(255,255,255,.35) inset,0 7px 18px rgba(201,164,106,.16);
    font-size:12px;font-weight:700;letter-spacing:.06em;
  }
  .go:hover{opacity:1;filter:brightness(1.04);transform:translateY(-1px)}
  .go:active{transform:translateY(0);filter:brightness(.98)}
  .rowline{margin-top:18px;gap:12px}
  .rowline .lb{font-size:8.5px;letter-spacing:.18em;color:var(--accent);opacity:.72}
  .egs{gap:7px}
  .egs button{
    height:29px;padding:0 12px;border:1px solid var(--line);border-radius:999px;
    background:rgba(255,255,255,.02);color:var(--sub);font-size:11.5px;transition:.16s;
  }
  .egs button:hover{background:var(--accent-soft);border-color:rgba(201,164,106,.35);color:var(--ink)}
  .hist button{border-radius:999px;font-size:11.5px;padding:4px 10px}
  .hist-clear{height:29px;padding:0 12px;font-size:11.5px;color:var(--faint)}
  .hist-clear:hover{background:var(--accent-soft);border-color:rgba(201,164,106,.35);color:var(--ink)}
  .note{max-width:760px;margin-top:20px;font-size:11.5px;line-height:1.8;color:var(--faint)}

  .sect{margin-top:42px}
  .sect-h{gap:12px;margin-bottom:14px}
  .sect-h h2{font-size:10px;font-weight:700;letter-spacing:.2em;color:var(--accent);opacity:.9}
  .sect-h h2::before{
    content:"";display:inline-block;width:11px;height:1px;margin-right:8px;
    vertical-align:middle;background:var(--accent);opacity:.7;
  }
  .sect-h em{font-size:11px;color:var(--faint)}
  .sect-h .rule{align-self:center;background:linear-gradient(90deg,var(--line2),transparent);opacity:.75}
  .copyall{font-size:11px;color:var(--sub)}
  .sheet{border-radius:8px;background:var(--sheet);border-color:var(--line);box-shadow:var(--shadow)}
  .row{grid-template-columns:34px 1fr 76px;gap:16px;padding:20px 22px;position:relative}
  .row:first-child{background:linear-gradient(90deg,var(--accent-soft),transparent 44%)}
  .row:first-child::before{
    content:"";position:absolute;left:0;top:18px;bottom:18px;width:2px;
    border-radius:2px;background:var(--accent);
  }
  .row:hover{background:var(--hover)}
  .row .idx{
    width:26px;height:26px;margin-top:1px;padding:0;border:1px solid var(--line2);border-radius:50%;
    display:flex;align-items:center;justify-content:center;font-family:var(--font-mono);
    font-size:9px;color:var(--faint);background:rgba(255,255,255,.015);
  }
  .row:first-child .idx{border-color:rgba(201,164,106,.4);color:var(--accent);background:var(--accent-soft)}
  .row .nm{font-size:15px;letter-spacing:-.02em}
  .row .src{font-size:9.5px;border-radius:999px;padding:2px 8px;background:var(--well);color:var(--sub);border-color:var(--line)}
  .row p{margin-top:6px;font-size:12.5px;color:var(--sub)}
  .why{margin-top:8px;font-size:10.5px}
  .act{margin-top:11px}
  .act .ptext{
    border:1px solid var(--line);border-left:2px solid var(--accent);border-radius:8px;
    padding:9px 11px;background:var(--well);font-size:10.8px;color:var(--ink2);
  }
  .act .plabel{font-size:8px;margin-bottom:5px}
  .act button{height:28px;border-radius:6px;background:var(--surface);padding:0 10px;font-size:10.5px}
  .conf{padding-top:3px}
  .conf .cv{
    border:1px solid var(--line);border-radius:999px;padding:2px 8px;background:var(--well);
    font-size:9px;letter-spacing:.06em;color:var(--faint);
  }
  .conf.hi .cv{color:var(--accent);border-color:rgba(201,164,106,.35);background:var(--accent-soft)}
  .conf .cb{width:62px;height:3px;background:var(--line)}
  .conf .cb i{background:var(--line2)}
  .conf.hi .cb i{background:var(--accent)}

  .switches{
    display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px;padding:6px;
    width:fit-content;max-width:100%;background:var(--surface);border:1px solid var(--line);border-radius:8px;
  }
  .chip{height:30px;padding:0 12px;border-radius:8px;font-size:11.5px;color:var(--sub)}
  .chip b{margin-left:7px;color:var(--faint);font-size:10px}
  .chip[data-sw]{border-color:transparent;background:transparent}
  .chip[data-sw]:hover{border-color:var(--line);background:var(--hover);color:var(--ink)}
  .chip[data-sw].on{
    background:var(--accent-soft);border-color:rgba(201,164,106,.38);
    color:var(--ink);box-shadow:inset 0 1px 0 rgba(255,255,255,.06);
  }
  .chip[data-sw].on b{color:var(--accent);opacity:1}
  .chip.mute{border-color:transparent;padding-left:8px;font-size:10.5px}
  .search{max-width:460px;margin-bottom:24px}
  .search input{
    height:38px;padding:0 32px;border-radius:8px;border-color:var(--line);
    background:var(--surface);font-size:12.5px;color:var(--ink);box-shadow:0 1px 0 rgba(255,255,255,.035) inset;
  }
  .search input:focus{border-color:rgba(201,164,106,.45);box-shadow:0 0 0 3px var(--accent-soft)}
  .search .ic{left:12px;width:14px;height:14px;color:var(--accent);opacity:.7}
  .search .clr{right:10px;color:var(--faint)}

  .host{
    margin-bottom:18px;padding:0 18px;border:1px solid var(--line);border-radius:8px;
    background:linear-gradient(180deg,rgba(255,255,255,.025),transparent 72%),var(--surface);
    box-shadow:var(--card-shadow);
  }
  .host-h{padding:17px 2px 13px;border-bottom:1px solid var(--line);gap:10px}
  .host-h .t{font-family:var(--font-display);font-size:14px;font-weight:650;letter-spacing:-.02em}
  .host-h .n{
    font-size:9.5px;color:var(--accent);background:var(--accent-soft);
    border:1px solid rgba(201,164,106,.18);border-radius:999px;padding:1px 8px;line-height:1.7;
  }
  .host-h .p{font-size:9px;color:var(--faint);opacity:.8}
  .host-b{padding:8px 0 10px}
  .gcap{
    padding:12px 10px 6px;font-size:9px;letter-spacing:.16em;text-transform:uppercase;color:var(--faint);
  }
  .item{
    grid-template-columns:240px 1fr;padding:10px;border-top:1px solid var(--line);
    border-radius:8px;transition:background .14s;align-items:start;
  }
  .item:first-of-type{border-top-color:transparent}
  .item:hover{background:var(--hover)}
  .item:hover .nm{color:var(--accent)}
  .item .nm{font-size:13.5px;color:var(--ink2)}
  .item .ds{font-size:11.5px;color:var(--sub);line-height:1.65}
  .item .dp{font-size:9px;color:var(--faint);border:1px solid var(--line);border-radius:999px;padding:0 6px}

  .pgrid{gap:12px;padding-top:14px}
  .plug{
    min-height:116px;padding:17px 18px;border-radius:8px;
    background:linear-gradient(160deg,rgba(255,255,255,.035),transparent 58%),var(--surface);
    box-shadow:var(--card-shadow);
  }
  .plug:hover{border-color:rgba(201,164,106,.3);box-shadow:var(--shadow);transform:translateY(-1px)}
  .plug .nm{font-size:13.5px}
  .plug .st{
    font-size:9px;border:1px solid rgba(143,194,162,.22);border-radius:999px;
    background:rgba(143,194,162,.08);padding:1px 7px;letter-spacing:.03em;
  }
  .plug .st::before{width:4px;height:4px;box-shadow:0 0 8px currentColor}
  .plug .st.no{border-color:rgba(216,166,106,.22);background:rgba(216,166,106,.08)}
  .plug p{font-size:11px;color:var(--sub);line-height:1.65}
  .plug .ev{margin-top:auto;padding-top:10px;border-top:1px solid var(--line);font-size:9px;color:var(--faint)}
  .plug .ev em{font-size:8px;color:var(--accent);opacity:.7}

  .store-top{
    padding:10px;margin-bottom:16px;border:1px solid var(--line);border-radius:8px;
    background:linear-gradient(180deg,rgba(255,255,255,.03),transparent),var(--surface);
    box-shadow:0 1px 0 rgba(255,255,255,.03) inset;
  }
  .search.wide{min-width:240px}
  .search.wide input{height:38px}
  .seg{padding:3px;border-radius:8px;background:var(--well);border-color:var(--line)}
  .seg button{height:30px;padding:0 14px;border-radius:6px;font-size:11px;letter-spacing:.02em}
  .seg button.on{
    background:linear-gradient(180deg,#e4cda0,var(--accent));color:var(--on-accent);
    box-shadow:0 3px 10px rgba(201,164,106,.14);
  }
  .addbtn{height:34px;border-color:var(--line);background:rgba(255,255,255,.02)}
  .store-note{margin-bottom:18px;font-size:10.5px;line-height:1.8;color:var(--faint)}
  .localbar{margin:10px 0 14px;font-size:10.5px}
  .slist{border-radius:8px;box-shadow:var(--shadow)}
  .srow{padding:16px 18px;border-top-color:var(--line)}
  .srow .nm{font-size:14px;letter-spacing:-.01em}
  .srow .ds{font-size:11.5px;margin-top:3px}
  .srow .meta{font-size:9.5px;margin-top:5px}
  .srow .btn{height:31px;padding:0 14px;border-radius:8px;font-size:11px}
  .srow .btn.pri,.dskill .btn.pri{
    background:var(--accent-soft);color:var(--accent);
    border:1px solid rgba(201,164,106,.34);box-shadow:none;font-weight:600;
  }
  .srow .btn.pri:hover,.dskill .btn.pri:hover{
    background:var(--accent);color:var(--on-accent);border-color:transparent;
    filter:none;transform:translateY(-1px);
  }
  .relbar{font-size:11px;color:var(--faint);margin:24px 0 12px}
  .relbar .btn{height:30px}
  .card{
    position:relative;min-height:126px;padding:18px 18px 16px;border-radius:8px;overflow:hidden;
    background:linear-gradient(160deg,rgba(255,255,255,.035),transparent 58%),var(--surface);
    box-shadow:var(--card-shadow);
  }
  .card::before{
    content:"";position:absolute;left:18px;right:18px;top:0;height:1px;
    background:linear-gradient(90deg,transparent,rgba(201,164,106,.42),transparent);opacity:.6;
  }
  .card::after{
    content:"↗";position:absolute;right:16px;bottom:14px;font-size:12px;color:var(--faint);
    opacity:.35;transition:.16s;
  }
  .card:hover{transform:translateY(-2px);border-color:rgba(201,164,106,.32);box-shadow:var(--shadow)}
  .card:hover::after{color:var(--accent);opacity:1;transform:translate(1px,-1px)}
  .card .t{font-size:14px;font-weight:650;letter-spacing:-.015em;padding-right:22px}
  .card .s{font-size:11px;color:var(--sub);line-height:1.6;min-height:35px;padding-right:12px}
  .card .r{margin-top:auto;font-size:9.5px;color:var(--sub);opacity:.72;padding-right:22px}
  .card .del{top:8px;right:8px;width:22px;height:22px;border:1px solid var(--line);background:var(--surface2);color:var(--faint);border-radius:6px}
  .grid2,.grid3{gap:12px}

  .btn{
    height:32px;padding:0 13px;border-radius:8px;border-color:var(--line);
    background:var(--surface);color:var(--ink2);font-size:11.5px;
    transition:background .16s,border-color .16s,color .16s,transform .16s;
  }
  .btn:hover{border-color:rgba(201,164,106,.35);background:var(--hover);transform:translateY(-1px)}
  .btn.pri{
    border-color:transparent;background:linear-gradient(180deg,#e4cda0,var(--accent));
    color:var(--on-accent);font-weight:650;box-shadow:0 5px 14px rgba(201,164,106,.12);
  }
  .btn.pri:hover{opacity:1;filter:brightness(1.03);transform:translateY(-1px)}
  .btn.done{color:var(--ok);border-color:rgba(143,194,162,.35);background:rgba(143,194,162,.07)}

  .drawer-bg{background:rgba(4,5,8,.42);backdrop-filter:blur(5px)}
  .drawer-panel{
    width:min(620px,94vw);background:linear-gradient(180deg,var(--surface),var(--bg));
    border-left:1px solid var(--line2);box-shadow:-30px 0 80px rgba(0,0,0,.36);
  }
  .drawer-head{padding:26px 28px 18px;border-bottom-color:var(--line)}
  .drawer-head h3{font-family:var(--font-display);font-size:18px;letter-spacing:-.025em}
  .drawer-head p{font-size:11px;color:var(--faint);margin-top:5px}
  .drawer-head .x{width:30px;height:30px;border:1px solid var(--line);border-radius:8px;background:var(--surface);font-size:17px;display:flex;align-items:center;justify-content:center}
  .drawer-head .x:hover{border-color:rgba(201,164,106,.4);background:var(--hover)}
  .dfilter{padding:12px 28px;border-bottom-color:var(--line)}
  .dfilter input{height:36px;border-radius:8px;background:var(--well);font-size:12px}
  .drawer-body{padding:16px 28px 48px}
  .dskill{padding:14px 0;border-bottom-color:var(--line)}
  .dskill .nm{font-size:13.5px;letter-spacing:-.01em}
  .dskill .ds{font-size:11px;color:var(--faint)}
  .toast{
    background:var(--surface2);color:var(--ink);border:1px solid rgba(201,164,106,.35);
    box-shadow:0 18px 40px rgba(0,0,0,.35),0 1px 0 rgba(255,255,255,.06) inset;
    font-size:11.5px;padding:10px 18px;border-radius:8px;backdrop-filter:blur(12px);
  }
  .modal-bg{background:rgba(4,5,8,.4);backdrop-filter:blur(4px)}
  .modal-box{
    width:460px;padding:26px;border-radius:8px;
    background:linear-gradient(180deg,rgba(255,255,255,.045),transparent 42%),var(--surface);
    border-color:var(--line2);box-shadow:0 30px 80px rgba(0,0,0,.4);
  }
  .modal-box h3{font-family:var(--font-display);font-size:17px;letter-spacing:-.02em}
  .modal-box>p{font-size:11.5px;color:var(--faint);line-height:1.7}
  .fld span{font-size:8.5px;letter-spacing:.16em;color:var(--accent);opacity:.8}
  .fld input{height:38px;border-radius:8px;border-color:var(--line);background:var(--well);font-size:12.5px}
  .fld input:focus{border-color:rgba(201,164,106,.5);box-shadow:0 0 0 3px var(--accent-soft)}
  .modal-act{margin-top:22px}
  .modal-act .btn{height:34px;padding:0 18px}
  .empty{padding:64px 0}
  .empty .ic{color:var(--accent);opacity:.35;width:38px;height:38px}
  .empty h3{font-family:var(--font-display);font-size:16px;letter-spacing:-.02em}
  .empty p{font-size:11.5px;color:var(--faint);line-height:1.8}
  .empty .egs button{border-color:var(--line);background:rgba(255,255,255,.02)}
  .drawer-skel{padding:16px 0}
  .skrow{padding:16px 0;border-bottom:1px solid var(--line)}
  .skrow:last-child{border-bottom:none}
  .skbar{
    height:9px;border-radius:4px;margin-bottom:9px;
    background:linear-gradient(90deg,var(--sk1) 0%,var(--sk2) 45%,var(--sk1) 100%);
    background-size:220% 100%;animation:shimmer 1.5s ease-in-out infinite;
  }
  .skbar.h{width:34%;height:11px;margin-bottom:11px}
  .skbar.w1{width:92%}
  .skbar.w2{width:68%;margin-bottom:0}
  @keyframes shimmer{from{background-position:130% 0}to{background-position:-90% 0}}

  /* ============================================================
     Light theme — Liquid Glass
     浅色单独走玻璃层：色彩底、半透白、模糊、内高光
     ============================================================ */
  :root[data-theme="light"] body::before{
    background:
      radial-gradient(52% 58% at 6% 0%,rgba(255,176,198,.55),transparent 68%),
      radial-gradient(48% 54% at 100% 4%,rgba(166,194,255,.58),transparent 70%),
      radial-gradient(42% 46% at 58% 34%,rgba(207,192,255,.34),transparent 72%),
      radial-gradient(40% 44% at 38% 80%,rgba(255,205,176,.26),transparent 74%),
      radial-gradient(48% 52% at 86% 96%,rgba(164,231,211,.5),transparent 72%),
      radial-gradient(42% 46% at 8% 90%,rgba(255,214,162,.46),transparent 72%),
      linear-gradient(135deg,#f8fbff 0%,#eef3fb 48%,#f8f1fb 100%);
  }
  :root[data-theme="light"] body::after{opacity:.26}
  :root[data-theme="light"] .rail{
    background:linear-gradient(180deg,rgba(255,255,255,.58),rgba(255,255,255,.28));
    -webkit-backdrop-filter:blur(28px) saturate(165%);
    backdrop-filter:blur(28px) saturate(165%);
    border-right:1px solid rgba(255,255,255,.78);
    box-shadow:inset -1px 0 0 rgba(255,255,255,.9),18px 0 70px rgba(74,93,124,.08);
  }
  :root[data-theme="light"] .rail::before{
    background:radial-gradient(220px 150px at 20% 0%,rgba(255,255,255,.62),transparent 70%);
  }
  :root[data-theme="light"] .mark{
    border-color:rgba(255,255,255,.92);
    background:linear-gradient(145deg,rgba(255,255,255,.94),rgba(255,255,255,.38));
    box-shadow:0 10px 24px rgba(74,93,124,.14),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .nav button:hover{background:rgba(255,255,255,.46)}
  :root[data-theme="light"] .nav button.on{
    background:linear-gradient(135deg,rgba(255,255,255,.9),rgba(255,255,255,.4));
    border-color:rgba(255,255,255,.96);
    -webkit-backdrop-filter:blur(16px) saturate(160%);
    backdrop-filter:blur(16px) saturate(160%);
    box-shadow:inset 2px 0 0 var(--accent),0 14px 30px rgba(74,93,124,.12),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .rail-foot{
    background:linear-gradient(145deg,rgba(255,255,255,.62),rgba(255,255,255,.28));
    border-color:rgba(255,255,255,.85);
    -webkit-backdrop-filter:blur(24px) saturate(160%);
    backdrop-filter:blur(24px) saturate(160%);
    box-shadow:0 16px 36px rgba(74,93,124,.1),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .ghost{
    background:linear-gradient(145deg,rgba(255,255,255,.6),rgba(255,255,255,.28));
    border-color:rgba(255,255,255,.82);
    -webkit-backdrop-filter:blur(18px) saturate(150%);
    backdrop-filter:blur(18px) saturate(150%);
    box-shadow:0 10px 24px rgba(74,93,124,.08),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .ghost:hover{
    background:rgba(255,255,255,.78);border-color:rgba(255,255,255,.98);
  }
  :root[data-theme="light"] .composer{
    background:
      radial-gradient(120% 100% at 8% 0%,rgba(255,255,255,.9),transparent 58%),
      linear-gradient(145deg,rgba(255,255,255,.6),rgba(255,255,255,.26));
    border-color:rgba(255,255,255,.92);
    -webkit-backdrop-filter:blur(30px) saturate(170%);
    backdrop-filter:blur(30px) saturate(170%);
    box-shadow:0 28px 70px rgba(74,93,124,.18),inset 0 1px 0 #fff,inset 0 -1px 0 rgba(255,255,255,.4);
  }
  :root[data-theme="light"] .composer::before{
    background:linear-gradient(90deg,transparent,rgba(255,255,255,.98),rgba(155,94,45,.4),transparent);
    opacity:.95;
  }
  :root[data-theme="light"] .composer:focus-within{
    border-color:rgba(255,255,255,1);
    box-shadow:0 0 0 4px rgba(155,94,45,.1),0 34px 78px rgba(74,93,124,.2),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .kbd{
    background:rgba(255,255,255,.4);border-color:rgba(255,255,255,.7);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .egs button{
    background:linear-gradient(145deg,rgba(255,255,255,.58),rgba(255,255,255,.26));
    border-color:rgba(255,255,255,.78);
    box-shadow:inset 0 1px 0 #fff,0 4px 12px rgba(74,93,124,.04);
  }
  :root[data-theme="light"] .egs button:hover{
    background:rgba(255,255,255,.76);border-color:rgba(255,255,255,.98);
  }
  :root[data-theme="light"] .sect-h .rule{
    background:linear-gradient(90deg,rgba(74,93,124,.18),transparent);
  }
  :root[data-theme="light"] .sheet{
    background:linear-gradient(150deg,rgba(255,255,255,.56),rgba(255,255,255,.28));
    border-color:rgba(255,255,255,.82);
    -webkit-backdrop-filter:blur(24px) saturate(160%);
    backdrop-filter:blur(24px) saturate(160%);
    box-shadow:var(--shadow);
  }
  :root[data-theme="light"] .row{border-top-color:rgba(255,255,255,.62)}
  :root[data-theme="light"] .row:first-child{
    background:linear-gradient(90deg,rgba(155,94,45,.1),rgba(255,255,255,.32) 46%,rgba(255,255,255,.18));
  }
  :root[data-theme="light"] .row:hover{background:rgba(255,255,255,.38)}
  :root[data-theme="light"] .row .src{
    background:rgba(255,255,255,.42);border-color:rgba(255,255,255,.72);color:var(--sub);
  }
  :root[data-theme="light"] .act .ptext{
    background:rgba(255,255,255,.34);border-color:rgba(255,255,255,.72);
    -webkit-backdrop-filter:blur(10px);
    backdrop-filter:blur(10px);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .act button{
    background:rgba(255,255,255,.46);border-color:rgba(255,255,255,.78);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .act button:hover{background:rgba(255,255,255,.8)}
  :root[data-theme="light"] .conf .cv{
    background:rgba(255,255,255,.42);border-color:rgba(255,255,255,.7);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .conf.hi .cv{
    background:rgba(155,94,45,.12);border-color:rgba(155,94,45,.3);
  }
  :root[data-theme="light"] .switches{
    background:linear-gradient(145deg,rgba(255,255,255,.58),rgba(255,255,255,.26));
    border-color:rgba(255,255,255,.85);
    -webkit-backdrop-filter:blur(22px) saturate(160%);
    backdrop-filter:blur(22px) saturate(160%);
    box-shadow:0 12px 28px rgba(74,93,124,.08),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .chip[data-sw].on{
    background:linear-gradient(135deg,rgba(255,255,255,.92),rgba(255,255,255,.54));
    border-color:rgba(155,94,45,.28);color:var(--ink);
    box-shadow:inset 0 1px 0 #fff,0 8px 18px rgba(74,93,124,.09);
  }
  :root[data-theme="light"] .chip[data-sw].on b{color:var(--accent);opacity:1}
  :root[data-theme="light"] .search input{
    background:rgba(255,255,255,.44);border-color:rgba(255,255,255,.82);
    -webkit-backdrop-filter:blur(16px) saturate(150%);
    backdrop-filter:blur(16px) saturate(150%);
    box-shadow:inset 0 1px 0 #fff,0 8px 20px rgba(74,93,124,.05);
  }
  :root[data-theme="light"] .search input:focus{
    border-color:rgba(155,94,45,.35);
    box-shadow:0 0 0 3px rgba(155,94,45,.1),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .host{
    background:linear-gradient(150deg,rgba(255,255,255,.58),rgba(255,255,255,.27));
    border-color:rgba(255,255,255,.82);
    -webkit-backdrop-filter:blur(24px) saturate(155%);
    backdrop-filter:blur(24px) saturate(155%);
    box-shadow:var(--card-shadow);
  }
  :root[data-theme="light"] .host-h{border-bottom-color:rgba(255,255,255,.72)}
  :root[data-theme="light"] .host-h .n{
    background:rgba(255,255,255,.46);border-color:rgba(255,255,255,.7);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .item{border-top-color:rgba(255,255,255,.48)}
  :root[data-theme="light"] .item:hover{background:rgba(255,255,255,.35)}
  :root[data-theme="light"] .item .dp{border-color:rgba(255,255,255,.65)}
  :root[data-theme="light"] .plug{
    background:
      radial-gradient(120% 100% at 0% 0%,rgba(255,255,255,.8),transparent 58%),
      linear-gradient(150deg,rgba(255,255,255,.58),rgba(255,255,255,.27));
    border-color:rgba(255,255,255,.82);
    -webkit-backdrop-filter:blur(20px) saturate(155%);
    backdrop-filter:blur(20px) saturate(155%);
    box-shadow:var(--card-shadow);
  }
  :root[data-theme="light"] .plug .st{
    background:rgba(255,255,255,.35);border-color:rgba(255,255,255,.7);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .plug .ev{border-top-color:rgba(255,255,255,.62)}
  :root[data-theme="light"] .store-top{
    background:linear-gradient(145deg,rgba(255,255,255,.58),rgba(255,255,255,.28));
    border-color:rgba(255,255,255,.85);
    -webkit-backdrop-filter:blur(22px) saturate(160%);
    backdrop-filter:blur(22px) saturate(160%);
    box-shadow:0 16px 38px rgba(74,93,124,.09),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .seg{background:rgba(255,255,255,.34);border-color:rgba(255,255,255,.72)}
  :root[data-theme="light"] .seg button.on{
    background:linear-gradient(135deg,rgba(255,251,244,.96),rgba(255,255,255,.56));
    color:#74431d;
    box-shadow:inset 0 1px 0 #fff,inset 0 0 0 1px rgba(155,94,45,.18),0 6px 16px rgba(155,94,45,.12);
  }
  :root[data-theme="light"] .slist{
    background:linear-gradient(150deg,rgba(255,255,255,.56),rgba(255,255,255,.28));
    border-color:rgba(255,255,255,.82);
    -webkit-backdrop-filter:blur(24px) saturate(160%);
    backdrop-filter:blur(24px) saturate(160%);
    box-shadow:var(--shadow);
  }
  :root[data-theme="light"] .srow{border-top-color:rgba(255,255,255,.62)}
  :root[data-theme="light"] .srow:hover{background:rgba(255,255,255,.36)}
  :root[data-theme="light"] .relbar{border-top-color:rgba(255,255,255,.62)}
  :root[data-theme="light"] .card{
    background:
      radial-gradient(140% 100% at 0% 0%,rgba(255,255,255,.8),transparent 55%),
      linear-gradient(150deg,rgba(255,255,255,.54),rgba(255,255,255,.24));
    border-color:rgba(255,255,255,.84);
    -webkit-backdrop-filter:blur(20px) saturate(160%);
    backdrop-filter:blur(20px) saturate(160%);
    box-shadow:0 18px 42px rgba(74,93,124,.11),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .card::before{
    background:linear-gradient(90deg,transparent,rgba(255,255,255,.98),rgba(255,182,205,.5),rgba(170,200,255,.5),transparent);
    opacity:.8;
  }
  :root[data-theme="light"] .card:hover{
    border-color:rgba(255,255,255,1);
    box-shadow:0 26px 56px rgba(74,93,124,.16),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .card .del{
    background:rgba(255,255,255,.5);border-color:rgba(255,255,255,.75);
  }
  :root[data-theme="light"] .btn{
    background:linear-gradient(145deg,rgba(255,255,255,.68),rgba(255,255,255,.34));
    border-color:rgba(255,255,255,.82);
    box-shadow:inset 0 1px 0 #fff,0 6px 16px rgba(74,93,124,.05);
  }
  :root[data-theme="light"] .btn:hover{background:rgba(255,255,255,.8);border-color:rgba(255,255,255,1)}
  :root[data-theme="light"] .btn.pri{
    background:linear-gradient(135deg,#c58a52,#9b5e2d);color:#fffaf5;border-color:transparent;
    box-shadow:0 12px 28px rgba(155,94,45,.24),inset 0 1px 0 rgba(255,255,255,.4);
  }
  :root[data-theme="light"] .srow .btn.pri,
  :root[data-theme="light"] .dskill .btn.pri{
    background:rgba(155,94,45,.1);color:#7b4a22;border-color:rgba(155,94,45,.3);
    box-shadow:inset 0 1px 0 rgba(255,255,255,.7);
  }
  :root[data-theme="light"] .srow .btn.pri:hover,
  :root[data-theme="light"] .dskill .btn.pri:hover{
    background:linear-gradient(135deg,#c58a52,#9b5e2d);color:#fffaf5;border-color:transparent;
  }
  :root[data-theme="light"] .tsel{
    background:rgba(255,255,255,.4);border-color:rgba(255,255,255,.75);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .dbar .btn{background:rgba(255,255,255,.45);border-color:rgba(255,255,255,.78)}
  :root[data-theme="light"] .drawer-bg{
    background:rgba(232,239,249,.38);
    -webkit-backdrop-filter:blur(18px) saturate(140%);
    backdrop-filter:blur(18px) saturate(140%);
  }
  :root[data-theme="light"] .drawer-panel{
    background:linear-gradient(180deg,rgba(255,255,255,.68),rgba(255,255,255,.36));
    border-left-color:rgba(255,255,255,.9);
    -webkit-backdrop-filter:blur(34px) saturate(170%);
    backdrop-filter:blur(34px) saturate(170%);
    box-shadow:-30px 0 90px rgba(74,93,124,.16),inset 1px 0 0 #fff;
  }
  :root[data-theme="light"] .drawer-head{border-bottom-color:rgba(255,255,255,.72)}
  :root[data-theme="light"] .drawer-head .x{
    background:rgba(255,255,255,.46);border-color:rgba(255,255,255,.8);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .dfilter{border-bottom-color:rgba(255,255,255,.72)}
  :root[data-theme="light"] .dfilter input{
    background:rgba(255,255,255,.42);border-color:rgba(255,255,255,.78);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .dskill{border-bottom-color:rgba(255,255,255,.62)}
  :root[data-theme="light"] .modal-bg{
    background:rgba(232,239,249,.4);
    -webkit-backdrop-filter:blur(16px) saturate(140%);
    backdrop-filter:blur(16px) saturate(140%);
  }
  :root[data-theme="light"] .modal-box{
    background:
      radial-gradient(120% 90% at 8% 0%,rgba(255,255,255,.86),transparent 58%),
      linear-gradient(150deg,rgba(255,255,255,.68),rgba(255,255,255,.38));
    border-color:rgba(255,255,255,.94);
    -webkit-backdrop-filter:blur(34px) saturate(170%);
    backdrop-filter:blur(34px) saturate(170%);
    box-shadow:0 34px 90px rgba(74,93,124,.22),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .fld input{
    background:rgba(255,255,255,.42);border-color:rgba(255,255,255,.78);
    box-shadow:inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .toast{
    background:rgba(255,255,255,.6);color:var(--ink);border-color:rgba(255,255,255,.9);
    -webkit-backdrop-filter:blur(24px) saturate(160%);
    backdrop-filter:blur(24px) saturate(160%);
    box-shadow:0 18px 44px rgba(74,93,124,.18),inset 0 1px 0 #fff;
  }
  :root[data-theme="light"] .empty .ic{color:var(--accent);opacity:.42}
  :root[data-theme="light"] .empty .egs button{background:rgba(255,255,255,.4);border-color:rgba(255,255,255,.72)}
  :root[data-theme="light"] .skrow{border-bottom-color:rgba(255,255,255,.6)}
  :root[data-theme="light"] .go{
    background:linear-gradient(135deg,#c58a52,#9b5e2d);color:#fffaf5;
    box-shadow:0 14px 30px rgba(155,94,45,.24),inset 0 1px 0 rgba(255,255,255,.4);
  }
  :root[data-theme="light"] .sheet,
  :root[data-theme="light"] .slist,
  :root[data-theme="light"] .host,
  :root[data-theme="light"] .store-top{border-radius:8px}
  :root[data-theme="light"] .plug,
  :root[data-theme="light"] .card{border-radius:8px}
  :root[data-theme="light"] .modal-box{border-radius:8px}
  :root[data-theme="light"] .rail-foot{border-radius:8px}
  :root[data-theme="light"] .ghost{border-radius:8px}
  :root[data-theme="light"] .search input{border-radius:8px}
  :root[data-theme="light"] .switches{border-radius:8px}

  @media (max-width:980px){
    .rail{width:76px;padding:18px 9px}
    .brand{justify-content:center;padding:0 0 22px}
    .brand .tx,.rail-foot,.nav button span{display:none}
    .nav::before{display:none}
    .nav button{justify-content:center;padding:0}
    .nav button.on::after{display:none}
    .bar{padding:26px 24px 20px}
    .bar h1{font-size:22px}
    .stage{padding:24px 24px 48px}
    .item{grid-template-columns:1fr;gap:2px}
    .pgrid,.grid2,.grid3{grid-template-columns:1fr}
  }
  @media (prefers-reduced-motion:reduce){
    *,*::before,*::after{animation-duration:.001ms!important;transition-duration:.001ms!important;scroll-behavior:auto!important}
  }

  /* ============================================================
     v5.2 信息层级：结果提示词默认收起，商店来源改为行式清单
     只调整展示密度与阅读顺序，不动任何数据/接口
     ============================================================ */
  body{letter-spacing:0}
  .stage > .panel{width:100%;max-width:1080px}
  #p-store{max-width:none}

  /* 结果行：描述是主语，提示词是次级操作 */
  .row .idx{width:28px;height:28px;font-size:10px}
  .row .src{font-size:10.5px;padding:2px 8px}
  .row p{margin-top:5px;line-height:1.6;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .act{margin-top:8px;display:flex;flex-wrap:wrap;align-items:center;gap:8px}
  .act .ptext{
    order:3;flex:1 0 100%;margin-top:2px;padding:10px 12px;border-radius:var(--r-md);
    font-size:11.5px;line-height:1.65;white-space:pre-wrap;
  }
  .act .ptext[hidden]{display:none}
  .act .plabel{font-size:10px;letter-spacing:.12em;margin-bottom:4px}
  .prompt-toggle{
    appearance:none;background:transparent;border:1px solid var(--line);color:var(--sub);
    height:28px;padding:0 10px;border-radius:var(--r-md);font:inherit;font-size:11px;
    display:inline-flex;align-items:center;gap:6px;cursor:pointer;transition:.14s;
  }
  .prompt-toggle .chev{display:inline-block;transition:transform .16s;font-size:12px;line-height:1}
  .prompt-toggle:hover{border-color:var(--line2);color:var(--ink);background:var(--hover)}
  .prompt-toggle[aria-expanded="true"]{border-color:rgba(201,164,106,.38);color:var(--accent);background:var(--accent-soft)}
  .prompt-toggle[aria-expanded="true"] .chev{transform:rotate(180deg)}
  .act button[data-copy]{height:28px;border-radius:var(--r-md);font-size:11px}

  /* 商店来源：从三列大卡改为单列行清单，搜索/安装仍是主操作 */
  .source-list{
    border:1px solid var(--line);border-radius:var(--r-lg);overflow:hidden;
    background:var(--sheet);box-shadow:var(--shadow);
  }
  .source-row{
    position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(140px,220px) 16px;
    gap:16px;align-items:center;padding:14px 16px;border-top:1px solid var(--line);
    cursor:pointer;transition:background .14s,border-color .14s;
  }
  .source-row:first-child{border-top:0}
  .source-row:hover{background:var(--hover)}
  .source-row:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
  .source-row .source-main{min-width:0}
  .source-row .t{font-size:13.5px;font-weight:650;letter-spacing:-.01em;padding-right:22px;overflow-wrap:anywhere}
  .source-row .s{margin-top:2px;font-size:11.5px;line-height:1.55;color:var(--sub);overflow-wrap:anywhere}
  .source-row .r{font-family:var(--font-mono);font-size:10px;color:var(--faint);text-align:right;overflow-wrap:anywhere}
  .source-row .chev{font-size:16px;color:var(--line2);text-align:right;transition:transform .14s,color .14s}
  .source-row:hover .chev{color:var(--accent);transform:translateX(2px)}
  .source-row .del{
    position:absolute;top:8px;right:8px;width:22px;height:22px;display:grid;place-items:center;
    border:1px solid var(--line);border-radius:var(--r-sm);background:var(--surface2);color:var(--faint);
    opacity:0;transition:.14s;z-index:1;
  }
  .source-row:hover .del,.source-row:focus-within .del{opacity:1}
  .source-row .del:hover{background:var(--hover);color:var(--ink)}
  .source-row .del:focus-visible{opacity:1;outline:2px solid var(--accent);outline-offset:1px}

  /* 小字号只保留给真正的辅助信息，并统一提高到可读下限 */
  .brand .s{font-size:10px}
  .bar .tt::before{font-size:10px;letter-spacing:.16em}
  .rail-foot .tm{font-size:10px}
  .rowline .lb{font-size:10px}
  .row .src{font-size:10.5px}
  .conf .cv{font-size:10px}
  .gcap{font-size:10.5px}
  .host-h .n{font-size:10.5px}
  .host-h .p{font-size:10px}
  .item .dp{font-size:10px}
  .plug .st,.plug .ev,.plug .ev em{font-size:10px}
  .store-note,.localbar{font-size:11.5px}
  .fld span{font-size:10.5px}
  .drawer-head p{font-size:11.5px}

  /* 浅色只保留冷中性底 + 一点黄铜暖光，不再铺粉蓝渐变 */
  :root[data-theme="light"] body::before{
    background:
      radial-gradient(900px 520px at 92% -10%,rgba(138,90,43,.10),transparent 62%),
      radial-gradient(700px 500px at 0% 100%,rgba(47,107,79,.06),transparent 66%),
      linear-gradient(180deg,#f8f9f9,var(--bg) 58%,#eef1f2);
  }
  :root[data-theme="light"] body::after{opacity:.16}
  :root[data-theme="light"] .win-frame{border-color:rgba(23,32,43,.16);box-shadow:inset 0 0 0 1px rgba(255,255,255,.7)}
  :root[data-theme="light"] .card::before{background:linear-gradient(90deg,transparent,rgba(138,90,43,.28),transparent);opacity:.5}
  :root[data-theme="light"] .drawer-bg,
  :root[data-theme="light"] .modal-bg{background:rgba(23,32,43,.20);backdrop-filter:blur(6px)}
  :root[data-theme="light"] .drawer-panel,
  :root[data-theme="light"] .modal-box,
  :root[data-theme="light"] .rail,
  :root[data-theme="light"] .rail-foot,
  :root[data-theme="light"] .composer,
  :root[data-theme="light"] .sheet,
  :root[data-theme="light"] .slist,
  :root[data-theme="light"] .host,
  :root[data-theme="light"] .plug,
  :root[data-theme="light"] .card,
  :root[data-theme="light"] .modal-box{
    border-color:rgba(23,32,43,.12);
  }

  @media (max-width:980px){
    .source-row{grid-template-columns:minmax(0,1fr) 16px;gap:10px}
    .source-row .r{display:none}
  }

  /* 统一按压态与禁用态：让鼠标、键盘和触摸都有明确反馈 */
  button:disabled{cursor:not-allowed;opacity:.46}
  .chip:active,.prompt-toggle:active,.src-del:active{transform:translateY(1px)}
  .source-row:active{background:var(--hover)}
  .source-row:active .chev{transform:translateX(2px)}
"""
