# -*- coding: utf-8 -*-
"""界面模板：外框、样式、前端逻辑。纯静态字符串，改样式只动这里。"""

PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230b0c0e'/%3E%3Cpath d='M16 4l3.4 8.6L28 16l-8.6 3.4L16 28l-3.4-8.6L4 16l8.6-3.4z' fill='%23d6ae72'/%3E%3Ccircle cx='16' cy='16' r='1.8' fill='%230b0c0e'/%3E%3C/svg%3E">
<title>天枢</title>
<style>
  :root[data-theme="light"]{
    --bg:#f4f2ee; --rail:#efece6; --surface:#fffefb; --surface2:#faf8f4; --sheet:#fffefb;
    --ink:#1b1a17; --ink2:#3b3a35; --sub:#6d6b64; --faint:#9c9a91;
    --line:#e0dcd3; --line2:#cbc6ba; --hover:#f2efe9;
    --accent:#8a5a2b; --accent-soft:rgba(138,90,43,.09); --ok:#4a6b52; --warn:#8a5a2b;
    --shadow:0 1px 2px rgba(28,26,22,.04),0 8px 24px rgba(28,26,22,.04);
  }
  :root[data-theme="dark"]{
    --bg:#0c0c0d; --rail:#111113; --surface:#171718; --surface2:#1c1c1e; --sheet:#151517;
    --ink:#f2f1ee; --ink2:#d8d6d0; --sub:#9b9994; --faint:#6b6a66;
    --line:#26262a; --line2:#37373d; --hover:#1e1e21;
    --accent:#c9a06a; --accent-soft:rgba(201,160,106,.12); --ok:#84bd97; --warn:#d3a163;
    --shadow:0 1px 2px rgba(0,0,0,.3);
  }
  *{box-sizing:border-box}
  html,body{height:100%}
  html{scrollbar-color:var(--line2) transparent;scrollbar-width:thin}
  ::-webkit-scrollbar{width:11px;height:11px}
  ::-webkit-scrollbar-thumb{background:var(--line2);border-radius:8px;border:3px solid var(--bg)}
  ::-webkit-scrollbar-track{background:transparent}
  ::selection{background:var(--accent-soft)}
  body{
    margin:0;background:var(--bg);color:var(--ink);
    font-family:"Segoe UI Variable Text","Segoe UI","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
    font-size:14px;line-height:1.6;-webkit-font-smoothing:antialiased;
    font-feature-settings:"ss01" 1,"cv05" 1;
  }
  .app{display:flex;min-height:100%}

  /* ---------- 左侧栏 ---------- */
  .rail{width:238px;flex:none;background:var(--rail);border-right:1px solid var(--line);
    display:flex;flex-direction:column;padding:22px 14px 16px;position:sticky;top:0;height:100vh}
  .brand{display:flex;align-items:center;gap:10px;padding:0 8px 22px}
  .mark{width:26px;height:26px;flex:none;border-radius:7px;background:var(--ink);color:var(--bg);
    display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:600;letter-spacing:.04em}
  .brand .tx{min-width:0}
  .brand .n{font-size:14px;font-weight:600;letter-spacing:-.01em;line-height:1.3}
  .brand .s{font-size:9.5px;color:var(--faint);letter-spacing:.16em;text-transform:uppercase;line-height:1.4}
  .nav{display:flex;flex-direction:column;gap:2px}
  .nav button{appearance:none;background:none;border:none;font-family:inherit;text-align:left;
    display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:7px;cursor:pointer;
    color:var(--sub);font-size:13px;letter-spacing:.01em;transition:background .14s,color .14s;position:relative}
  .nav button svg{width:15px;height:15px;flex:none;opacity:.8}
  .nav button .kbd{margin-left:auto;font-size:10px;color:var(--faint);opacity:0;transition:opacity .12s}
  .nav button:hover{background:var(--hover);color:var(--ink2)}
  .nav button:hover .kbd{opacity:1}
  .nav button.on{background:var(--surface);color:var(--ink);font-weight:600;box-shadow:inset 2px 0 0 var(--accent),0 1px 2px rgba(0,0,0,.04)}
  .nav button.on svg{opacity:1}
  .rail-foot{margin-top:auto;padding:14px 8px 0;border-top:1px solid var(--line);color:var(--faint);font-size:11px;line-height:1.9}
  .rail-foot b{color:var(--sub);font-weight:600;font-variant-numeric:tabular-nums}
  .rail-foot .tm{font-variant-numeric:tabular-nums}

  /* ---------- 主区 ---------- */
  .main{flex:1;min-width:0;display:flex;flex-direction:column}
  .bar{display:flex;align-items:flex-end;gap:14px;padding:34px 46px 0;flex-wrap:wrap}
  .bar .tt{min-width:0}
  .bar h1{margin:0;font-size:21px;font-weight:600;letter-spacing:-.02em;line-height:1.35}
  .bar p{margin:3px 0 0;font-size:12.5px;color:var(--sub)}
  .bar .right{margin-left:auto;display:flex;gap:8px;align-items:center}
  .ghost{appearance:none;background:transparent;border:1px solid var(--line);color:var(--sub);
    border-radius:7px;padding:6px 11px;font-size:12px;font-family:inherit;cursor:pointer;
    transition:border-color .14s,color .14s,background .14s;display:flex;align-items:center;gap:6px}
  .ghost:hover{border-color:var(--line2);color:var(--ink);background:var(--surface)}
  .ghost svg{width:13px;height:13px}
  .ghost:disabled{opacity:.5;cursor:default}
  .ghost:focus-visible{outline:2px solid var(--accent-soft);outline-offset:2px}

  .stage{padding:26px 46px 64px;flex:1}
  .panel{display:none;animation:fade .22s ease}
  .panel.on{display:block}
  @keyframes fade{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}

  /* ---------- 输入 ---------- */
  .composer{background:var(--surface);border:1px solid var(--line2);border-radius:12px;
    padding:16px 18px 12px;box-shadow:var(--shadow);transition:border-color .16s,box-shadow .16s}
  .composer:focus-within{border-color:var(--ink2);box-shadow:0 0 0 3px var(--accent-soft)}
  textarea{width:100%;min-height:56px;resize:none;border:none;outline:none;background:transparent;
    color:var(--ink);font-size:16px;line-height:1.65;font-family:inherit;padding:0;letter-spacing:-.01em}
  textarea::placeholder{color:var(--faint)}
  .composer-bar{display:flex;align-items:center;gap:10px;margin-top:10px;padding-top:11px;border-top:1px solid var(--line)}
  .kbd{font-family:inherit;font-size:10.5px;border:1px solid var(--line);border-radius:4px;
    padding:1px 5px;color:var(--sub);background:var(--surface2);line-height:1.5}
  .composer-bar .hint{font-size:11.5px;color:var(--faint);display:flex;align-items:center;gap:5px;margin-right:auto}
  .go{appearance:none;border:none;background:var(--ink);color:var(--bg);border-radius:8px;
    padding:8px 20px;font-size:12.5px;font-weight:600;font-family:inherit;cursor:pointer;
    letter-spacing:.02em;transition:opacity .14s,transform .14s}
  .go:hover{opacity:.88}
  .go:active{transform:translateY(1px)}
  .go:disabled{opacity:.4;cursor:default;transform:none}

  .rowline{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-top:14px}
  .rowline .lb{font-size:10.5px;color:var(--faint);letter-spacing:.12em;text-transform:uppercase}
  .egs{display:flex;gap:6px;flex-wrap:wrap}
  .egs button{appearance:none;background:transparent;border:1px solid transparent;color:var(--sub);
    border-radius:6px;padding:3px 9px;font-size:12px;font-family:inherit;cursor:pointer;transition:.14s}
  .egs button:hover{background:var(--surface);border-color:var(--line);color:var(--ink)}
  .hist{display:flex;gap:4px;flex-wrap:wrap;align-items:center}
  .hist button{appearance:none;background:none;border:none;color:var(--faint);font-size:12px;
    font-family:inherit;cursor:pointer;padding:3px 8px;border-radius:6px;max-width:230px;
    overflow:hidden;text-overflow:ellipsis;white-space:nowrap;transition:.14s}
  .hist button:hover{background:var(--surface);color:var(--ink2)}
  .hist-empty{font-size:12px;color:var(--faint);padding:3px 0}
  .hist-clear{appearance:none;background:transparent;border:1px solid var(--line);color:var(--faint);
    border-radius:999px;padding:3px 10px;font-size:11.5px;font-family:inherit;cursor:pointer;
    transition:.14s;white-space:nowrap}
  .hist-clear:hover{background:var(--surface);border-color:var(--line2);color:var(--ink)}
  .note{margin-top:18px;margin-bottom:6px;font-size:12px;color:var(--faint);line-height:1.7;max-width:640px}

  /* ---------- 结果 ---------- */
  .sect{margin-top:36px}
  .sect:first-child{margin-top:0}
  .sect-h{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
  .sect-h h2{margin:0;font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--ink2)}
  .sect-h em{font-style:normal;font-size:11.5px;color:var(--faint)}
  .sect-h .rule{flex:1;height:1px;background:var(--line)}
  .copyall{appearance:none;background:none;border:none;color:var(--sub);font-family:inherit;
    font-size:11.5px;cursor:pointer;padding:2px 0;border-bottom:1px solid transparent;transition:.14s}
  .copyall:hover{color:var(--ink);border-bottom-color:var(--line2)}
  .copyall.done{color:var(--ok);border-bottom-color:var(--ok)}

  .sheet{border:1px solid var(--line);border-radius:12px;background:var(--sheet);overflow:hidden}
  .row{display:grid;grid-template-columns:26px 1fr 72px;gap:14px;padding:16px 18px;
    border-top:1px solid var(--line);transition:background .14s;align-items:start}
  .row:first-child{border-top:none}
  .row:hover{background:var(--surface2)}
  .row .idx{font-size:11px;color:var(--faint);font-variant-numeric:tabular-nums;padding-top:3px;letter-spacing:.04em}
  .row .body{min-width:0}
  .row .head{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .row .nm{font-size:14.5px;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
  .row .src{font-size:10px;color:var(--faint);border:1px solid var(--line);border-radius:4px;
    padding:0 5px;line-height:1.7;letter-spacing:.04em}
  .row p{margin:4px 0 0;font-size:12.5px;line-height:1.65;color:var(--sub);
    display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .why{display:flex;gap:0;flex-wrap:wrap;margin-top:6px;font-size:11px;color:var(--faint)}
  .why span:after{content:"·";margin:0 6px;color:var(--line2)}
  .why span:last-child:after{content:""}
  .act{margin-top:9px;display:flex;align-items:flex-start;gap:10px}
  .act .ptext{flex:1;min-width:0;font-size:11.5px;line-height:1.65;color:var(--sub);
    border-left:2px solid var(--accent);padding:1px 0 1px 10px;white-space:pre-wrap;
    word-break:break-word}
  .act .plabel{display:block;margin-bottom:4px;font-size:9px;letter-spacing:.14em;
    text-transform:uppercase;color:var(--accent);opacity:.72}
  .act button{appearance:none;flex:none;background:transparent;border:1px solid var(--line);
    color:var(--sub);border-radius:6px;padding:2px 9px;font-size:11px;font-family:inherit;
    cursor:pointer;transition:.14s;white-space:nowrap}
  .act button:hover{border-color:var(--line2);color:var(--ink);background:var(--surface2)}
  .act button.done{color:var(--ok);border-color:var(--ok)}
  .conf{padding-top:4px;display:flex;flex-direction:column;gap:6px;align-items:flex-end}
  .conf .cv{font-size:10.5px;color:var(--faint);letter-spacing:.04em}
  .conf .cb{width:56px;height:3px;background:var(--line);border-radius:2px;overflow:hidden}
  .conf .cb i{display:block;height:100%;background:var(--faint);border-radius:2px}
  .conf.hi .cv{color:var(--ink2)}
  .conf.hi .cb i{background:var(--ink2)}

  /* ---------- 清单 ---------- */
  .switches{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:18px}
  .chip{appearance:none;font-family:inherit;font-size:12px;color:var(--sub);border:1px solid transparent;
    border-radius:6px;padding:4px 10px;background:transparent;white-space:nowrap;cursor:default}
  .chip b{color:var(--faint);font-weight:500;margin-left:6px;font-variant-numeric:tabular-nums}
  .chip[data-sw]{cursor:pointer;border-color:var(--line);transition:.14s}
  .chip[data-sw]:hover{border-color:var(--line2);color:var(--ink)}
  .chip[data-sw].on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
  .chip[data-sw].on b{color:var(--bg);opacity:.6}
  .chip.mute{color:var(--faint);border-color:transparent;padding-left:2px}
  .search{position:relative;margin-bottom:20px;max-width:420px}
  .search input{width:100%;padding:8px 30px 8px 30px;border:1px solid var(--line);border-radius:8px;
    background:var(--surface);color:var(--ink);font-size:13px;font-family:inherit;outline:none;transition:.15s}
  .search input:focus{border-color:var(--line2);box-shadow:0 0 0 3px var(--accent-soft)}
  .search .ic{position:absolute;left:10px;top:50%;transform:translateY(-50%);width:13px;height:13px;
    color:var(--faint);pointer-events:none}
  .search .clr{position:absolute;right:6px;top:50%;transform:translateY(-50%);display:none;background:none;
    border:none;color:var(--faint);font-size:15px;cursor:pointer;padding:0 5px;font-family:inherit;line-height:1}
  .search .clr:hover{color:var(--ink)}
  .search.has .clr{display:block}

  .host{margin-bottom:26px}
  .host-h{display:flex;align-items:baseline;gap:10px;padding-bottom:8px;border-bottom:1px solid var(--line2);flex-wrap:wrap}
  .host-h .t{font-size:13.5px;font-weight:600;letter-spacing:-.01em}
  .host-h .n{font-size:11px;color:var(--faint);font-variant-numeric:tabular-nums}
  .host-h .p{font-size:10.5px;color:var(--faint);margin-left:auto;font-family:"Cascadia Mono",Consolas,monospace;
    max-width:54%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .host-b{padding-top:2px}
  .gcap{font-size:10px;color:var(--faint);letter-spacing:.05em;padding:14px 0 4px}
  .item{padding:8px 0;min-width:0;display:grid;grid-template-columns:228px 1fr;gap:0 22px;align-items:baseline;border-top:1px solid transparent}
  @media (max-width:1000px){.item{grid-template-columns:1fr;gap:1px}}
  .item:hover .nm{color:var(--accent)}
  .item .h{display:flex;align-items:baseline;gap:7px;flex-wrap:wrap}
  .item .nm{font-size:13px;font-weight:600;color:var(--ink2);overflow-wrap:anywhere;letter-spacing:-.005em;transition:color .14s}
  .item .dp{font-size:10px;color:var(--faint)}
  .item .ds{font-size:12px;color:var(--sub);line-height:1.55;margin-top:0;
    display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
  .item.dup{opacity:.55}

  /* ---------- 插件 ---------- */
  .pgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding-top:14px}
  @media (max-width:1080px){.pgrid{grid-template-columns:1fr}}
  .plug{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:12px 14px;
    display:flex;flex-direction:column;gap:3px;min-width:0;transition:border-color .15s,box-shadow .15s}
  .plug:hover{border-color:var(--line2);box-shadow:var(--shadow)}
  .plug .ph{display:flex;align-items:center;gap:8px;min-width:0}
  .plug .nm{font-size:13px;font-weight:600;letter-spacing:-.005em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .plug .st{font-size:10.5px;color:var(--ok);flex:none;display:flex;align-items:center;gap:6px;margin-left:2px;letter-spacing:.02em}
  .plug .st:before{content:"";width:5px;height:5px;border-radius:50%;background:currentColor}
  .plug .st.no{color:var(--warn)}
  .plug p{margin:0;font-size:11.5px;color:var(--sub);line-height:1.6}
  .plug .act{display:block;margin-top:10px}
  .plug .act button{margin-top:7px}
  .plug .ev{font-size:10px;color:var(--faint);font-family:"Cascadia Mono",Consolas,monospace;
    margin-top:5px;display:flex;gap:6px;align-items:center;min-width:0}
  .plug .ev em{font-style:normal;letter-spacing:.1em;text-transform:uppercase;font-size:9px;flex:none}
  .plug .ev span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

  /* ---------- 商店 ---------- */
  .store-top{display:flex;gap:12px;align-items:center;margin-bottom:12px;flex-wrap:wrap}
  .search.wide{flex:1;min-width:260px;margin:0;max-width:none}
  .seg{display:inline-flex;border:1px solid var(--line);border-radius:8px;padding:2px;background:var(--surface)}
  .seg button{appearance:none;border:none;background:none;font-family:inherit;font-size:12.5px;
    color:var(--sub);padding:5px 13px;border-radius:6px;cursor:pointer;transition:.14s}
  .seg button.on{background:var(--ink);color:var(--bg)}
  .store-note{font-size:11.5px;color:var(--faint);margin-bottom:16px;line-height:1.7}
  .store-note .warn{color:var(--warn)}
  .slist{border:1px solid var(--line);border-radius:12px;background:var(--sheet);overflow:hidden}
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
  .jobbar{display:none;margin:0 0 14px;border:1px solid var(--line);border-radius:10px;background:var(--sheet);overflow:hidden}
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
    border-radius:7px;padding:5px 12px;font-size:12px;font-family:inherit;cursor:pointer;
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
  .card{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:14px 16px;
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
  .dfilter input{width:100%;height:32px;border:1px solid var(--line);border-radius:7px;
    background:var(--surface);color:var(--ink);font-family:inherit;font-size:12.5px;padding:0 10px;outline:none}
  .dfilter input:focus{border-color:var(--line2)}
  .dbar{display:flex;gap:8px;align-items:center;margin-bottom:10px;flex-wrap:wrap}
  .dbar .lb{font-size:11px;color:var(--faint)}
  .tsel{
    height:31px;padding:0 10px;border-radius:7px;border:1px solid var(--line);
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
    border:none;background:transparent;color:var(--faint);border-radius:5px;cursor:pointer;font-size:13px;
    opacity:0;transition:.14s}
  .card:hover .del{opacity:1}
  .card .del:hover{background:var(--hover);color:var(--ink)}
  .addbtn{height:32px;white-space:nowrap}
  .modal{position:fixed;inset:0;z-index:80;display:none}
  .modal.on{display:grid;place-items:center}
  .modal-bg{position:absolute;inset:0;background:rgba(0,0,0,.42)}
  .modal-box{position:relative;width:430px;background:var(--surface);border:1px solid var(--line);
    border-radius:12px;padding:22px;box-shadow:var(--shadow)}
  .modal-box h3{margin:0 0 4px;font-size:15px;font-weight:600}
  .modal-box>p{margin:0 0 16px;font-size:12px;color:var(--sub);line-height:1.6}
  .fld{display:block;margin-bottom:12px}
  .fld span{display:block;font-size:11px;color:var(--faint);letter-spacing:.08em;text-transform:uppercase;margin-bottom:5px}
  .fld input{width:100%;height:34px;border:1px solid var(--line2);border-radius:7px;background:var(--surface2);
    color:var(--ink);font-family:inherit;font-size:13px;padding:0 10px;outline:none}
  .fld input:focus{border-color:var(--ink2);box-shadow:0 0 0 3px var(--accent-soft)}
  .modal-act{display:flex;justify-content:flex-end;gap:8px;margin-top:18px}
  .modal-act .btn{height:32px;padding:0 16px}

  /* ============================================================
     v5 visual layer — Obsidian & Brass
     只改视觉，不改任何数据与交互逻辑
     ============================================================ */
  :root{
    --font-ui:"Noto Sans SC","Segoe UI Variable Text","Segoe UI","Microsoft YaHei UI","Microsoft YaHei",system-ui,sans-serif;
    --font-display:"Noto Sans SC","Segoe UI Variable Display","Segoe UI","Microsoft YaHei UI",system-ui,sans-serif;
    --font-brand:"Noto Serif SC","Noto Sans SC","Songti SC",Georgia,serif;
    --font-mono:"Cascadia Mono","SFMono-Regular",Consolas,monospace;
    --r-sm:8px; --r-md:12px; --r-lg:18px;
  }
  :root[data-theme="dark"]{
    --bg:#08090c; --rail:#0d0f13; --surface:#12151b; --surface2:#171b22; --sheet:#11141a; --well:#0b0d11;
    --ink:#f2efe7; --ink2:#d9d4c8; --sub:#a09b8f; --faint:#706c63;
    --line:rgba(255,255,255,.075); --line2:rgba(255,255,255,.15); --hover:#1a1e25;
    --accent:#c9a46a; --accent-soft:rgba(201,164,106,.13); --on-accent:#1a140c;
    --ok:#8fc2a2; --warn:#d8a66a;
    --shadow:0 1px 0 rgba(255,255,255,.035) inset,0 18px 44px rgba(0,0,0,.26);
    --card-shadow:0 14px 34px rgba(0,0,0,.16);
    --grain:rgba(255,255,255,.032);
    --rail-top:#12151a; --rail-bottom:#090b0e; --rail-hover:rgba(255,255,255,.04);
    --rail-line:rgba(255,255,255,.025); --rail-on:rgba(255,255,255,.015);
    --rail-glow:rgba(201,164,106,.12); --halo:rgba(201,164,106,.09); --halo2:rgba(255,255,255,.035);
    --sk1:rgba(255,255,255,.07); --sk2:rgba(255,255,255,.16);
    --scroll:rgba(255,255,255,.14);
  }
  :root[data-theme="light"]{
    --bg:#edf1f8; --rail:rgba(255,255,255,.45);
    --surface:rgba(255,255,255,.56); --surface2:rgba(255,255,255,.42);
    --sheet:rgba(255,255,255,.52); --well:rgba(255,255,255,.34);
    --ink:#182133; --ink2:#34445c; --sub:#4d5b70; --faint:#6f7b8e;
    --line:rgba(255,255,255,.74); --line2:rgba(255,255,255,.94); --hover:rgba(255,255,255,.48);
    --accent:#9b5e2d; --accent-soft:rgba(155,94,45,.12); --on-accent:#fffaf2;
    --ok:#2f7659; --warn:#9b5e2d;
    --shadow:0 24px 60px rgba(74,93,124,.15),inset 0 1px 0 rgba(255,255,255,.92),inset 0 -1px 0 rgba(255,255,255,.35);
    --card-shadow:0 16px 40px rgba(74,93,124,.12),inset 0 1px 0 rgba(255,255,255,.95);
    --grain:rgba(64,82,110,.025);
    --rail-top:rgba(255,255,255,.64); --rail-bottom:rgba(255,255,255,.34);
    --rail-hover:rgba(255,255,255,.55);
    --rail-line:rgba(255,255,255,.7); --rail-on:rgba(255,255,255,.3);
    --rail-glow:rgba(255,255,255,.4); --halo:rgba(255,255,255,0); --halo2:rgba(255,255,255,0);
    --sk1:rgba(74,93,124,.1); --sk2:rgba(74,93,124,.18);
    --scroll:rgba(74,93,124,.22);
  }
  html{background:var(--bg);scrollbar-color:var(--scroll) transparent;scrollbar-width:thin}
  ::-webkit-scrollbar{width:10px;height:10px}
  ::-webkit-scrollbar-track{background:transparent}
  ::-webkit-scrollbar-thumb{
    background:var(--scroll);border:3px solid transparent;background-clip:content-box;border-radius:10px;
  }
  ::-webkit-scrollbar-thumb:hover{background:var(--line2);background-clip:content-box}
  body{font-family:var(--font-ui);background:var(--bg);color:var(--ink);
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
  :focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  textarea:focus-visible,input:focus-visible,select:focus-visible{outline:none}
  button,input,textarea,select{font-family:inherit}
  button{cursor:pointer}
  .rail{
    width:248px;padding:26px 16px 18px;position:sticky;z-index:2;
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
    width:32px;height:32px;border:1px solid rgba(201,164,106,.45);border-radius:9px;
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
    height:38px;padding:0 12px;border-radius:9px;gap:11px;font-size:12.5px;color:var(--sub);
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
    margin-top:auto;padding:12px 13px 11px;border:1px solid var(--line);border-radius:11px;
    background:var(--surface);box-shadow:0 1px 0 rgba(255,255,255,.035) inset;
    font-size:10.5px;color:var(--faint);letter-spacing:.02em;
  }
  .rail-foot::before{
    content:"INDEX STATUS";display:block;margin-bottom:6px;font-family:var(--font-mono);
    font-size:7.5px;letter-spacing:.18em;color:var(--accent);opacity:.6;
  }
  .rail-foot b{color:var(--ink2);font-weight:600}
  .rail-foot .tm{display:block;margin-top:3px;font-family:var(--font-mono);font-size:9px;opacity:.7}

  .bar{padding:38px 52px 24px;align-items:flex-end;border-bottom:1px solid var(--line)}
  .bar .tt{position:relative}
  .bar .tt::before{
    content:"TIANSHU / LOCAL SKILL INDEX";display:block;margin-bottom:9px;
    font-family:var(--font-mono);font-size:8.5px;font-weight:500;letter-spacing:.2em;
    color:var(--accent);opacity:.68;white-space:nowrap;
  }
  .bar h1{
    font-family:var(--font-brand);font-size:30px;font-weight:700;
    letter-spacing:-.025em;line-height:1.16;color:var(--ink);
  }
  .bar p{margin-top:7px;font-size:12px;color:var(--sub);letter-spacing:.005em}
  .bar .right{gap:8px}
  .ghost{
    height:34px;padding:0 12px;border-radius:9px;border-color:var(--line);
    background:rgba(255,255,255,.025);color:var(--sub);font-size:11.5px;letter-spacing:.02em;
    transition:background .16s,border-color .16s,color .16s,transform .16s;
  }
  .ghost:hover{background:var(--surface);border-color:rgba(201,164,106,.42);color:var(--ink);transform:translateY(-1px)}
  .ghost svg{width:13px;height:13px;color:var(--accent);opacity:.8}
  .stage{padding:32px 52px 72px}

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
    height:38px;padding:0 24px;border-radius:10px;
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
  .sheet{border-radius:16px;background:var(--sheet);border-color:var(--line);box-shadow:var(--shadow)}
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
  .act button{height:28px;border-radius:7px;background:var(--surface);padding:0 10px;font-size:10.5px}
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
    width:fit-content;max-width:100%;background:var(--surface);border:1px solid var(--line);border-radius:12px;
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
    height:38px;padding:0 32px;border-radius:10px;border-color:var(--line);
    background:var(--surface);font-size:12.5px;color:var(--ink);box-shadow:0 1px 0 rgba(255,255,255,.035) inset;
  }
  .search input:focus{border-color:rgba(201,164,106,.45);box-shadow:0 0 0 3px var(--accent-soft)}
  .search .ic{left:12px;width:14px;height:14px;color:var(--accent);opacity:.7}
  .search .clr{right:10px;color:var(--faint)}

  .host{
    margin-bottom:18px;padding:0 18px;border:1px solid var(--line);border-radius:16px;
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
    min-height:116px;padding:17px 18px;border-radius:14px;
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
    padding:10px;margin-bottom:16px;border:1px solid var(--line);border-radius:14px;
    background:linear-gradient(180deg,rgba(255,255,255,.03),transparent),var(--surface);
    box-shadow:0 1px 0 rgba(255,255,255,.03) inset;
  }
  .search.wide{min-width:240px}
  .search.wide input{height:38px}
  .seg{padding:3px;border-radius:9px;background:var(--well);border-color:var(--line)}
  .seg button{height:30px;padding:0 14px;border-radius:7px;font-size:11px;letter-spacing:.02em}
  .seg button.on{
    background:linear-gradient(180deg,#e4cda0,var(--accent));color:var(--on-accent);
    box-shadow:0 3px 10px rgba(201,164,106,.14);
  }
  .addbtn{height:34px;border-color:var(--line);background:rgba(255,255,255,.02)}
  .store-note{margin-bottom:18px;font-size:10.5px;line-height:1.8;color:var(--faint)}
  .localbar{margin:10px 0 14px;font-size:10.5px}
  .slist{border-radius:16px;box-shadow:var(--shadow)}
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
    position:relative;min-height:126px;padding:18px 18px 16px;border-radius:14px;overflow:hidden;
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
  .card .del{top:8px;right:8px;width:22px;height:22px;border:1px solid var(--line);background:var(--surface2);color:var(--faint);border-radius:7px}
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
    font-size:11.5px;padding:10px 18px;border-radius:10px;backdrop-filter:blur(12px);
  }
  .modal-bg{background:rgba(4,5,8,.4);backdrop-filter:blur(4px)}
  .modal-box{
    width:460px;padding:26px;border-radius:18px;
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
  /* 液体玻璃的软边：浅色单独放宽圆角，深色保持原样 */
  :root[data-theme="light"] .composer{border-radius:22px}
  :root[data-theme="light"] .sheet,
  :root[data-theme="light"] .slist,
  :root[data-theme="light"] .host,
  :root[data-theme="light"] .store-top{border-radius:20px}
  :root[data-theme="light"] .plug,
  :root[data-theme="light"] .card{border-radius:18px}
  :root[data-theme="light"] .modal-box{border-radius:22px}
  :root[data-theme="light"] .rail-foot{border-radius:14px}
  :root[data-theme="light"] .ghost{border-radius:10px}
  :root[data-theme="light"] .search input{border-radius:11px}
  :root[data-theme="light"] .switches{border-radius:12px}

  @media (max-width:900px){
    .rail{width:76px;padding:18px 9px}
    .brand{justify-content:center;padding:0 0 22px}
    .brand .tx,.rail-foot,.nav button span{display:none}
    .nav::before{display:none}
    .nav button{justify-content:center;padding:0}
    .nav button.on::after{display:none}
    .bar{padding:26px 24px 20px}
    .bar h1{font-size:25px}
    .stage{padding:24px 24px 52px}
    .item{grid-template-columns:1fr;gap:2px}
    .pgrid,.grid2,.grid3{grid-template-columns:1fr}
  }
  @media (prefers-reduced-motion:reduce){
    *,*::before,*::after{animation-duration:.001ms!important;transition-duration:.001ms!important;scroll-behavior:auto!important}
  }
</style>
</head>
<body>
<div class="app">
  <aside class="rail">
    <div class="brand">
      <div class="mark">枢</div>
      <div class="tx"><div class="n" data-i18n="brand">天枢</div><div class="s" data-i18n="brand.sub">万器归枢</div></div>
    </div>
    <nav class="nav">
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
      <div id="cnt" data-i18n="cnt.scanning">正在检测…</div>
      <div class="tm" id="tstamp"></div>
    </div>
  </aside>

  <div class="main">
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
          <textarea id="q" rows="2" data-ph="match.ph"></textarea>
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
        <div id="out"></div>
      </section>

      <section class="panel" id="p-list">
        <div class="switches" id="switches"></div>
        <div class="search" id="sbar">
          <svg class="ic" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8.5" cy="8.5" r="5"/><path d="M12.5 12.5L16 16" stroke-linecap="round"/></svg>
          <input id="lq" type="text" data-ph="list.ph">
          <button class="clr" id="lqclr" data-title="btn.clear">×</button>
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
            <input id="sq" type="text" data-ph="store.ph">
            <button class="clr" id="sqclr" data-title="btn.clear">×</button>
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
        <div class="jobbar" id="jobBar"></div>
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
          <div class="dfilter"><input id="dFilter" type="text" data-ph="repo.filter" spellcheck="false"></div>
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
    'copied': '已复制', 'prompt': '提示词', 'copyPrompt': '复制提示词',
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
    'copied': 'Copied', 'prompt': 'Prompt', 'copyPrompt': 'Copy prompt',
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
    b.classList.toggle('on', b.dataset.tab === id);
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
function rowHTML(item, idx, offset){
  var n = idx + (offset || 0) + 1;
  var pct = Math.round((item.score || 0) * 100);
  var lv = lvlOf(pct);
  var why = (item.why || []).map(function(w){ return '<span>' + esc(w) + '</span>'; }).join('');
  var prompt = item.prompt || item.action || '';
  return '<div class="row"><span class="idx">' + (n < 10 ? '0' : '') + n + '</span>' +
    '<div class="body"><div class="head"><span class="nm">' + esc(item.name) + '</span>' +
    '<span class="src">' + esc(item.source) + '</span></div>' +
    '<p>' + esc(item.desc) + '</p>' +
    (why ? '<div class="why">' + why + '</div>' : '') +
    '<div class="act"><div class="ptext"><span class="plabel">' + t('prompt') + '</span>' + esc(prompt) + '</div>' +
    '<button data-copy="' + esc(prompt) + '">' + t('copyPrompt') + '</button></div></div>' +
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
        (pp ? '<div class="act"><div class="ptext"><span class="plabel">' + t('prompt') + '</span>' + esc(pp) + '</div>' +
          '<button data-copy="' + esc(pp) + '">' + t('copyPrompt') + '</button></div>' : '') +
        '<div class="ev"><em>' + t('plug.belongs') + '</em><span>' + esc(hostLabel(p.host)) + '</span></div></div>';
    });
    html += '</div></div>';
  }

  out.innerHTML = html;
  out.querySelectorAll('button[data-copy]').forEach(function(b){
    b.addEventListener('click', function(){ copyText(b.getAttribute('data-copy'), b); });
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

/* ---------- 技能 ---------- */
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

/* ---------- 商店 ---------- */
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
    html += '<div class="sect" style="margin-top:0"><div class="sect-h"><h2>' + esc(g) + '</h2><span class="rule"></span></div><div class="grid3">';
    map[g].forEach(function(c){
      html += '<div class="card" data-repo="' + esc(c.repo) + '">' +
        (c.custom ? '<button class="del" data-del="' + esc(c.repo) + '" title="×">×</button>' : '') +
        '<div class="t">' + esc(srcName(c)) + '</div>' +
        '<div class="s">' + esc(srcNote(c)) + '</div><div class="r">' + esc(c.repo) + '</div></div>';
    });
    html += '</div></div>';
  });
  html += '<div class="sect"><div class="sect-h"><h2>' + t('store.how') + '</h2><span class="rule"></span></div>' +
    '<div class="note" style="margin:0">' + t('store.howBody') + '</div></div>';
  storeBody.innerHTML = html;
  storeBody.querySelectorAll('[data-repo]').forEach(function(el){
    el.addEventListener('click', function(){ openRepo(el.getAttribute('data-repo')); });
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
</script>
</body>
</html>
"""
