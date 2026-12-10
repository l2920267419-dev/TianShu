# -*- coding: utf-8 -*-
"""设计令牌、左侧栏、主区、输入、结果、清单、插件样式。"""
CSS_BASE = r"""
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

  """
