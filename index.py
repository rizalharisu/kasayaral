html_content = '''<!DOCTYPE html>
<html lang="id" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0f766e">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Kas Ayaral">
<link rel="icon" type="image/png" href="logo-kaf.png">
<link rel="apple-touch-icon" href="logo-kaf.png">
<title>KAS AYARAL FAMILY</title>
<style>
:root{
  --bg:#f1f5f9;--cd:#ffffff;--cd2:#f8fafc;--tx:#0f172a;--mu:#64748b;--bd:#cbd5e1;
  --sb-bg:#dfe8f0;--hd-bg:#0e5a6d;--hd-tx:#ffffff;--hd-mu:rgba(255,255,255,.8);
  --pr:#0f766e;--pr-bg:rgba(15,118,110,.1);
  --inc:#059669;--inc-bg:rgba(5,150,105,.12);
  --out:#e11d48;--out-bg:rgba(225,29,72,.1);
  --tr:#0284c7;--tr-bg:rgba(2,132,199,.12);
  --or:#d97706;--or-bg:rgba(217,119,6,.12);
  --aset:#0d9488;--aset-bg:rgba(13,148,136,.12);
  --liq:#0369a1;--liq-bg:rgba(3,105,161,.12);
  --suami:#2563eb;--suami-bg:rgba(37,99,235,.12);
  --istri:#db2777;--istri-bg:rgba(219,39,119,.12);
  --saving:#d97706;--saving-bg:rgba(217,119,6,.12);
  --bisnis:#7c3aed;--bisnis-bg:rgba(124,58,237,.12);
  --sh:0 2px 10px -2px rgba(15,23,42,.06),0 1px 3px rgba(15,23,42,.04);
  --dock-bg:rgba(255,255,255,.94);
  --hd-h:56px;
}
[data-theme="dark"]{
  --bg:#0a1014;--cd:#131d23;--cd2:#18242b;--tx:#f1f5f9;--mu:#94a3b8;--bd:#23323b;
  --sb-bg:#1a2730;--hd-bg:#0c222b;--hd-tx:#f8fafc;--hd-mu:#94a3b8;
  --pr:#2dd4bf;--pr-bg:rgba(45,212,191,.14);
  --inc:#34d399;--inc-bg:rgba(52,211,153,.15);
  --out:#fb7185;--out-bg:rgba(251,113,133,.15);
  --tr:#38bdf8;--tr-bg:rgba(56,189,248,.15);
  --or:#fbbf24;--or-bg:rgba(251,191,36,.15);
  --aset:#2dd4bf;--aset-bg:rgba(45,212,191,.15);
  --liq:#38bdf8;--liq-bg:rgba(56,189,248,.15);
  --suami:#60a5fa;--suami-bg:rgba(96,165,250,.18);
  --istri:#f472b6;--istri-bg:rgba(244,114,182,.18);
  --saving:#fbbf24;--saving-bg:rgba(251,191,36,.18);
  --bisnis:#a78bfa;--bisnis-bg:rgba(167,139,250,.18);
  --sh:0 4px 16px -2px rgba(0,0,0,.38);
  --dock-bg:rgba(19,29,35,.94);
}
*{box-sizing:border-box}
html,body{max-width:100%;overflow-x:hidden}
body{margin:0;background:var(--bg);color:var(--tx);font:14.5px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;transition:background .2s,color .2s;-webkit-tap-highlight-color:transparent}
button,input,select{font:inherit;color:var(--tx)}
button{cursor:pointer}
small,.mu{color:var(--mu);font-size:12px}
.num{font-variant-numeric:tabular-nums}

/* Layout Shell - Fixed Header & Sidebar */
#app{min-height:100dvh;display:flex;flex-direction:column;width:100%}
.cn{flex:1;min-width:0;width:100%;display:flex;flex-direction:column;padding-top:calc(var(--hd-h) + env(safe-area-inset-top,0px))}
header{
  position:fixed;top:0;left:0;right:0;z-index:32;
  background:var(--hd-bg);color:var(--hd-tx);
  border-bottom:1px solid var(--bd);
  padding:calc(env(safe-area-inset-top,0px) + 10px) 14px 10px;
  min-height:calc(var(--hd-h) + env(safe-area-inset-top,0px));
  display:flex;align-items:center;gap:8px;
  transition:background .2s,color .2s;
  box-shadow:0 2px 10px rgba(0,0,0,.1);
}
header small,header .mu{color:var(--hd-mu)}
.hd-title{flex:1;min-width:0}
header h1{margin:0;font-size:15px;font-weight:700;letter-spacing:-.01em;display:flex;align-items:center;gap:7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dot-live{width:8px;height:8px;border-radius:50%;background:var(--inc);display:inline-block;flex:none;box-shadow:0 0 0 3px var(--inc-bg)}
.hd-ctrl{display:flex;align-items:center;gap:6px;flex:none}

/* Theme & Refresh Toggle */
.th-btn{width:34px;height:34px;border-radius:10px;border:1px solid var(--bd);background:var(--cd2);display:grid;place-items:center;font-size:14px;transition:all .15s;flex:none}
.th-btn:hover{border-color:var(--pr)}

/* Who Switcher */
.who{display:flex;background:var(--cd2);padding:3px;border-radius:99px;border:1px solid var(--bd);gap:2px}
.who button{border:0;background:none;padding:4px 10px;border-radius:99px;font-size:12px;font-weight:600;color:var(--mu);transition:all .18s;display:flex;align-items:center;gap:4px}
.who button .wdot{width:6px;height:6px;border-radius:50%;background:currentColor;opacity:.6}
.who button.on-suami{background:var(--suami);color:#fff;box-shadow:0 2px 6px rgba(37,99,235,.3)}
.who button.on-istri{background:var(--istri);color:#fff;box-shadow:0 2px 6px rgba(219,39,119,.3)}
.who button.on-other{background:var(--pr);color:#fff}
.who button.on .wdot{opacity:1;background:#fff}

/* Stabilized Bottom Navigation on Mobile */
nav{position:fixed;bottom:0;left:0;right:0;width:100%;display:flex;background:var(--sb-bg);border-top:1px solid var(--bd);z-index:35;padding-bottom:env(safe-area-inset-bottom,0px);transform:translate3d(0,0,0);-webkit-transform:translate3d(0,0,0);box-shadow:0 -2px 12px rgba(15,23,42,.08)}
nav .lg,nav .nav-foot{display:none}
nav button{flex:1;border:0;background:none;padding:9px 2px;color:var(--mu);font-size:11.5px;font-weight:600;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;transition:color .15s}
nav button svg{width:20px;height:20px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
nav button.on{color:var(--pr);font-weight:700}

/* Main Area */
main{width:100%;max-width:1440px;margin:0 auto;padding:14px 14px calc(92px + env(safe-area-inset-bottom,0px));flex:1;min-width:0}
main.has-dock{padding-bottom:calc(195px + env(safe-area-inset-bottom,0px))}

/* Cards & Grids */
.card{background:var(--cd);border:1px solid var(--bd);border-radius:16px;padding:15px;box-shadow:var(--sh);transition:background .2s,border-color .2s;width:100%;min-width:0;max-width:100%;overflow:hidden}
.g-dash{display:grid;gap:12px;grid-template-columns:minmax(0,1fr);margin-bottom:14px;width:100%}
.sal-wrap{display:flex;flex-direction:column;gap:10px;margin-bottom:12px;width:100%}
.g-sal-top{display:grid;gap:10px;grid-template-columns:repeat(2,minmax(0,1fr));width:100%}
.g-kpi{display:grid;gap:10px;grid-template-columns:minmax(0,1fr);margin-bottom:12px;width:100%}

/* Saldo Blocks */
.sc{border-radius:16px;padding:13px 14px;color:#fff;position:relative;overflow:hidden;box-shadow:var(--sh);display:flex;flex-direction:column;justify-content:space-between;min-height:84px;min-width:0}
.sc.clickable{cursor:pointer;transition:transform .14s,box-shadow .14s}
.sc.clickable:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(0,0,0,.16)}
.sc.clickable:active{transform:scale(.98)}
.sc::after{content:"";position:absolute;right:-16px;top:-16px;width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.12);pointer-events:none}
.sc small{color:rgba(255,255,255,.92);font-size:11px;font-weight:600;letter-spacing:.02em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc b{font-size:16.5px;font-weight:700;margin-top:4px;letter-spacing:-.02em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc .sc-hint{font-size:10.5px;color:rgba(255,255,255,.85);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sc-suami{background:linear-gradient(135deg,#1d4ed8,#3b82f6)}
.sc-istri{background:linear-gradient(135deg,#be185d,#ec4899)}
.sc-saving{background:linear-gradient(135deg,#b45309,#f59e0b)}
.sc-bisnis{background:linear-gradient(135deg,#5b21b6,#8b5cf6)}
.sc-siappakai{background:linear-gradient(135deg,#0369a1,#0ea5e9)}
.sc-aset{background:linear-gradient(135deg,#0f766e,#14b8a6)}
.sc-total{background:linear-gradient(135deg,#047857,#10b981);min-height:92px;padding:15px 18px}
.sc-total b{font-size:20px}

/* KPI Cards */
.kpi{display:flex;align-items:center;justify-content:space-between;gap:12px}
.kpi > div:first-child{min-width:0;flex:1}
.kpi b{display:block;font-size:19px;font-weight:700;margin:2px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kpi-ic{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;font-weight:700;font-size:18px;flex:none}
.inc{color:var(--inc)}.out{color:var(--out)}.tr{color:var(--tr)}

/* Filter Bar & Mobile Month/Year Width Fix */
.bar{display:flex;gap:8px;margin-bottom:12px;flex-wrap:wrap;align-items:center;width:100%}
.bar-sp{flex:1}
.rng-wrap{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap}
select,input:not([type=checkbox]){padding:9px 11px;border:1px solid var(--bd);border-radius:10px;background:var(--cd2);min-width:0;max-width:100%;outline:none;transition:border-color .15s,background .15s}
select:focus,input:not([type=checkbox]):focus{border-color:var(--pr);background:var(--cd)}
#pb{min-width:176px}
#py{min-width:108px}
#pm{min-width:136px}
@media(max-width:639px){
  #pb{flex:1 1 180px;min-width:180px;font-size:14px}
  #py{flex:0 0 116px;min-width:116px;font-size:14px}
  #pm{flex:1 1 138px;min-width:138px}
  .rng-wrap{width:100%}
  .rng-wrap input[type=date]{flex:1;min-width:130px}
}

/* Multi-Category Filter Chips */
.cat-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:12px;background:var(--cd);border:1px solid var(--bd);padding:10px 12px;border-radius:12px;width:100%}
.cat-bar-lbl{font-size:12px;font-weight:700;color:var(--mu);margin-right:4px}
.cat-chip{border:1px solid var(--bd);background:var(--cd2);color:var(--tx);border-radius:99px;padding:4px 10px;font-size:12px;font-weight:600;transition:all .15s}
.cat-chip.on{background:var(--pr);border-color:var(--pr);color:#fff}
.cat-clr{border:0;background:none;color:var(--out);font-size:11.5px;font-weight:700;padding:4px 8px;margin-left:auto}

/* Top Summary Chart in Riwayat */
.rw-top-chart{margin-bottom:14px}
.cat-tot-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:7px 0;border-bottom:1px solid var(--bd);font-size:13px}
.cat-tot-row:last-child{border:0}

/* Quick Jump Bar in Riwayat (Mobile & Tablet) */
.jump-bar{display:flex;gap:8px;margin-bottom:12px;position:sticky;top:calc(var(--hd-h) + env(safe-area-inset-top,0px));z-index:14;background:var(--bg);padding:6px 0}
.jump-btn{flex:1;border:1px solid var(--bd);background:var(--cd);color:var(--tx);border-radius:11px;padding:9px 12px;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:6px;box-shadow:var(--sh);transition:all .15s}
.jump-btn.on,.jump-btn:active{background:var(--pr);border-color:var(--pr);color:#fff}

/* Progress & Lists */
.pb{height:8px;border-radius:99px;background:var(--cd2);border:1px solid var(--bd);overflow:hidden;margin-top:5px}
.pb i{display:block;height:100%;border-radius:99px;transition:width .35s ease}
.ln{display:flex;justify-content:space-between;align-items:center;gap:8px;min-width:0}
.ln > span,.ln > b{min-width:0}
.mb{margin-bottom:11px}
h3{margin:0 0 12px;font-size:15px;font-weight:700;display:flex;align-items:center;justify-content:space-between;gap:8px}
.al{background:var(--or-bg);border:1px solid var(--or);color:var(--or);border-radius:12px;padding:10px 14px;margin-bottom:12px;font-size:13px;font-weight:600;display:flex;align-items:center;gap:8px}

/* Buttons & Icon Action Buttons */
.bt{border:0;border-radius:11px;background:var(--pr);color:#fff;font-weight:600;padding:10px 16px;transition:opacity .15s,transform .1s;display:inline-flex;align-items:center;justify-content:center;gap:6px}
.bt:active{transform:scale(.98)}
.bt:disabled{opacity:.65;cursor:not-allowed}
.bt2{border:1px solid var(--bd);background:var(--cd2);color:var(--tx);border-radius:11px;padding:9px 14px;font-weight:600;transition:all .15s;display:inline-flex;align-items:center;justify-content:center;gap:6px}
.bt2:hover{border-color:var(--pr);color:var(--pr)}
.bt2:disabled{opacity:.65;cursor:not-allowed}
.bt-sm{padding:5px 10px;font-size:12px;border-radius:8px;flex:none}
.act{display:flex;gap:8px;margin-top:12px}

.act-ico{border:1px solid var(--bd);background:var(--cd2);color:var(--mu);border-radius:8px;width:28px;height:28px;display:inline-grid;place-items:center;padding:0;transition:all .15s;flex:none}
.act-ico svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.act-ico.edit:hover{color:var(--tr);border-color:var(--tr);background:var(--tr-bg)}
.act-ico.del:hover{color:var(--out);border-color:var(--out);background:var(--out-bg)}

/* Budget Total Summary Box */
.bdg-sum{display:flex;align-items:center;justify-content:space-between;gap:8px;background:var(--pr-bg);border:1px solid var(--pr);border-radius:12px;padding:11px 14px;margin-bottom:12px}
.bdg-sum span{font-size:12.5px;font-weight:700;color:var(--pr)}
.bdg-sum b{font-size:17px;color:var(--pr);white-space:nowrap}

/* Segmented Tabs */
.s2{display:inline-flex;background:var(--cd);padding:4px;border-radius:12px;border:1px solid var(--bd);margin-bottom:14px;gap:4px;box-shadow:var(--sh);max-width:100%}
.s2 button{padding:8px 14px;border:0;border-radius:9px;background:none;color:var(--mu);font-weight:600;font-size:13px;transition:all .15s}
.s2 button.on{background:var(--pr);color:#fff}

/* Activity Block Input Cards */
.rows-wrap{display:flex;flex-direction:column;gap:12px}
.blk{background:var(--cd);border:1px solid var(--bd);border-left:4px solid var(--out);border-radius:16px;padding:14px;box-shadow:var(--sh);transition:all .2s;animation:slideIn .18s ease}
.blk.is-masuk{border-left-color:var(--inc)}
@keyframes slideIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}

.blk-hd{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:12px;padding-bottom:10px;border-bottom:1px dashed var(--bd)}
.blk-tag{display:flex;align-items:center;gap:8px;font-weight:700;font-size:13px}
.blk-num{background:var(--cd2);border:1px solid var(--bd);padding:2px 8px;border-radius:99px;font-size:11.5px;color:var(--mu)}
.blk-tools{display:flex;gap:4px}
.ic-btn{border:1px solid var(--bd);background:var(--cd2);color:var(--mu);border-radius:8px;padding:5px 9px;font-size:12px;font-weight:600;transition:all .15s}
.ic-btn:hover{color:var(--tx);border-color:var(--mu)}
.ic-btn.del:hover{color:var(--out);border-color:var(--out);background:var(--out-bg)}

.blk-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.fld{display:flex;flex-direction:column;gap:4px;min-width:0}
.fld label{font-size:11.5px;font-weight:600;color:var(--mu);text-transform:uppercase;letter-spacing:.03em}

/* Segmented Keluar/Masuk */
.sg{display:flex;background:var(--cd2);padding:3px;border-radius:10px;border:1px solid var(--bd);gap:3px}
.sg button{flex:1;border:0;background:none;padding:7px 10px;border-radius:7px;color:var(--mu);font-weight:600;font-size:13px;transition:all .15s}
.sg button.k{background:var(--out);color:#fff}
.sg button.m{background:var(--inc);color:#fff}

/* Rekening Pills */
.ch{display:flex;gap:5px;flex-wrap:wrap}
.ch button{flex:1;min-width:64px;border:1.5px solid var(--bd);background:var(--cd2);border-radius:10px;padding:7px 6px;font-size:12px;font-weight:600;transition:all .15s;display:flex;align-items:center;justify-content:center;gap:4px}
.ch button.sel-0{background:var(--suami);border-color:var(--suami);color:#fff}
.ch button.sel-1{background:var(--istri);border-color:var(--istri);color:#fff}
.ch button.sel-2{background:var(--saving);border-color:var(--saving);color:#fff}
.ch button.sel-3{background:var(--bisnis);border-color:var(--bisnis);color:#fff}

/* Nominal Box */
.nom-box{position:relative;display:flex;align-items:center}
.nom-prefix{position:absolute;left:12px;font-weight:700;color:var(--mu);font-size:14px;pointer-events:none}
.jm{width:100%;padding:9px 12px 9px 36px !important;font-size:18px;font-weight:700;text-align:right;font-variant-numeric:tabular-nums;border-radius:10px}

/* Sticky Action Dock */
.dock{position:fixed;left:0;right:0;bottom:calc(58px + env(safe-area-inset-bottom,0px));z-index:25;background:var(--dock-bg);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-top:1px solid var(--bd);padding:9px 14px;box-shadow:0 -4px 16px rgba(0,0,0,.06)}
.dock-in{max-width:1440px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.dock-stats{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.dock-stat small{display:block;font-size:10.5px}
.dock-stat b{font-size:13px}
.dock-btns{display:flex;gap:8px;flex:1;justify-content:flex-end;min-width:190px}

/* Riwayat List & Per-Category Charts */
.it{display:flex;gap:10px;padding:10px 0;border-bottom:1px solid var(--bd);align-items:center;min-width:0}
.it:last-child{border:0}
.it .d{width:4px;height:34px;border-radius:99px;flex:none}
.it-main{flex:1;min-width:0}
.it-title{font-weight:600;font-size:13.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.it-amt{display:flex;align-items:center;gap:5px;flex-shrink:0;font-size:13px}
.dh{font-size:12px;font-weight:700;color:var(--mu);background:var(--cd2);padding:5px 10px;border-radius:8px;margin:10px 0 4px;display:inline-block}
.badge-who{display:inline-block;padding:1px 7px;border-radius:99px;font-size:11px;font-weight:600}
.bw-suami{background:var(--suami-bg);color:var(--suami)}
.bw-istri{background:var(--istri-bg);color:var(--istri)}

.cf-wrap{width:100%;max-width:100%;overflow-x:auto}
.cf-svg{width:100%;height:auto;display:block}
.rw-layout{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;align-items:start;width:100%}
.rw-col{min-width:0;width:100%;scroll-margin-top:116px}
.rw-charts-stack{display:flex;flex-direction:column;gap:14px;width:100%}
.cat-chart-card{background:var(--cd);border:1px solid var(--bd);border-radius:16px;padding:14px;box-shadow:var(--sh);width:100%;min-width:0;overflow:hidden}
.cat-chart-fit{width:100%;max-width:100%;overflow:hidden}
.cat-chart-svg{width:100%;height:auto;display:block}

/* Modals */
.modal-ov{position:fixed;inset:0;background:rgba(15,23,42,.62);backdrop-filter:blur(4px);display:none;align-items:center;justify-content:center;padding:14px;z-index:50}
.modal-ov.show{display:flex}
.modal-box{background:var(--cd);border:1px solid var(--bd);border-radius:18px;width:100%;max-width:960px;max-height:90dvh;overflow:auto;padding:18px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.modal-box.sm{max-width:560px}
.modal-hd{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-bottom:12px;margin-bottom:14px;border-bottom:1px solid var(--bd)}
.modal-tbl{width:100%;border-collapse:collapse;margin-top:12px;font-size:13px}
.modal-tbl th,.modal-tbl td{padding:9px 8px;border-bottom:1px solid var(--bd);text-align:right}
.modal-tbl th:first-child,.modal-tbl td:first-child{text-align:left}
.modal-tbl th{background:var(--cd2);color:var(--mu);font-size:11.5px;text-transform:uppercase}

.aset-item{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--bd)}
.aset-item:last-child{border:0}
.aset-badge{display:inline-block;padding:2px 8px;border-radius:99px;font-size:11px;font-weight:700;background:var(--aset-bg);color:var(--aset)}

/* Custom Touch Keypad */
#kp{position:fixed;inset:0;background:rgba(0,0,0,.55);display:none;align-items:flex-end;z-index:55}
#kp.show{display:flex}
#kp>div{background:var(--cd);width:100%;max-width:480px;margin:0 auto;padding:14px 14px calc(env(safe-area-inset-bottom,0px) + 14px);border-radius:20px 20px 0 0;border-top:1px solid var(--bd)}
#kd{text-align:right;font-size:32px;font-weight:700;padding:8px 6px 12px;min-height:56px;font-variant-numeric:tabular-nums}
.keys{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.keys button{padding:15px 0;font-size:21px;font-weight:600;border:1px solid var(--bd);border-radius:12px;background:var(--cd2)}
.keys button:active{background:var(--pr-bg)}
.keys .ok{grid-column:span 3;background:var(--pr);color:#fff;font-size:17px;border:0}

/* PIN Screen */
#pinOv{
  position:fixed;inset:0;z-index:80;
  background:radial-gradient(circle at top right,rgba(124,58,237,.16),transparent 52%),var(--bg);
  display:none;align-items:center;justify-content:center;padding:16px;
}
#pinOv.show{display:flex}
.pin-card{
  width:100%;max-width:380px;background:var(--cd);border:1px solid var(--bd);
  border-radius:22px;padding:24px 20px;box-shadow:0 24px 60px rgba(0,0,0,.22);
  text-align:center;animation:slideIn .2s ease;
}
.pin-logo-img{
  width:72px;height:72px;border-radius:18px;margin:0 auto 12px;
  display:block;object-fit:cover;box-shadow:0 8px 20px rgba(124,58,237,.28);
}
.pin-dots{display:flex;justify-content:center;gap:10px;margin:16px 0 8px}
.pin-dot{
  width:13px;height:13px;border-radius:50%;border:2px solid var(--bd);
  background:transparent;transition:all .15s;
}
.pin-dot.fill{background:var(--pr);border-color:var(--pr);transform:scale(1.1)}
.pin-inp-row{display:flex;gap:8px;margin:12px 0 6px}
.pin-inp{
  flex:1;text-align:center;font-size:20px;font-weight:700;letter-spacing:.28em;
  padding:11px 12px !important;border-radius:12px !important;
}
.pin-pad{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
.pin-pad button{
  padding:13px 0;font-size:19px;font-weight:700;border:1px solid var(--bd);
  border-radius:12px;background:var(--cd2);transition:all .12s;
}
.pin-pad button:active{background:var(--pr-bg);border-color:var(--pr);transform:scale(.97)}
.pin-err{color:var(--out);font-size:12.5px;font-weight:600;min-height:18px;margin-top:4px}

/* Global Busy / Loading Banner + Spinner */
#busyBar{
  position:fixed;top:calc(var(--hd-h) + env(safe-area-inset-top,0px) + 10px);left:50%;
  transform:translateX(-50%);z-index:75;
  background:var(--cd);color:var(--tx);border:1px solid var(--pr);
  padding:9px 16px;border-radius:99px;box-shadow:0 10px 28px rgba(0,0,0,.22);
  display:none;align-items:center;gap:9px;font-size:13px;font-weight:600;
  max-width:92%;
}
#busyBar.show{display:flex}
.spin{
  width:15px;height:15px;border-radius:50%;
  border:2.2px solid var(--pr-bg);border-top-color:var(--pr);
  animation:sp .7s linear infinite;flex:none;
}
.spin.white{border-color:rgba(255,255,255,.3);border-top-color:#fff}
@keyframes sp{to{transform:rotate(360deg)}}

/* SVG Tooltip & Toast */
#tip{position:fixed;pointer-events:none;background:var(--tx);color:var(--bg);padding:6px 10px;border-radius:8px;font-size:12px;font-weight:600;display:none;z-index:60;box-shadow:0 4px 12px rgba(0,0,0,.2)}
#toast{position:fixed;left:50%;bottom:calc(125px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:var(--tx);color:var(--bg);padding:10px 18px;border-radius:99px;display:none;z-index:55;font-size:13px;font-weight:600;box-shadow:0 6px 20px rgba(0,0,0,.2);max-width:90%;text-align:center}

/* Breakpoints */
@media(min-width:640px){
  .g-sal-top{grid-template-columns:repeat(3,minmax(0,1fr))}
  .g-kpi{grid-template-columns:repeat(3,minmax(0,1fr))}
  .blk-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(min-width:960px){
  #app{flex-direction:row}
  nav{position:fixed;top:0;left:0;bottom:0;height:100dvh;overflow-y:auto;width:220px;flex:none;flex-direction:column;background:var(--sb-bg) !important;border-top:0;border-right:1px solid var(--bd);padding:18px 12px;gap:6px;box-shadow:none}
  header{left:220px}
  .cn{padding-left:220px}
  nav .lg{display:flex;align-items:center;gap:10px;color:var(--tx);font-size:14.5px;font-weight:800;padding:4px 8px 16px;line-height:1.25;border-bottom:1px solid var(--bd);margin-bottom:8px}
  .lg-img{width:38px;height:38px;border-radius:10px;object-fit:cover;flex:none;box-shadow:0 3px 10px rgba(124,58,237,.22)}
  nav button{flex-direction:row;justify-content:flex-start;gap:11px;padding:11px 14px;border-radius:11px;font-size:14px;flex:none}
  nav button.on{background:var(--pr-bg);color:var(--pr)}
  nav .nav-foot{display:block;margin-top:auto;padding:10px;font-size:11.5px;color:var(--mu);background:var(--cd2);border-radius:10px}
  main{padding:20px 24px 40px}
  main.has-dock{padding-bottom:125px}
  .g-sal-top{grid-template-columns:repeat(6,minmax(0,1fr))}
  .sc b{font-size:15.5px}
  .sc-total b{font-size:21px}
  .g-dash{grid-template-columns:repeat(2,minmax(0,1fr))}
  .jump-bar{display:none}
  .rw-layout{grid-template-columns:minmax(0,.78fr) minmax(0,1.22fr)}
  .blk-grid{grid-template-columns:1.1fr .9fr 1.3fr 1fr}
  .blk-grid .span-2{grid-column:span 2}
  .dock{left:220px;bottom:0;padding:12px 24px}
  #toast{bottom:84px}
}
@media(min-width:1280px){
  .g-dash{grid-template-columns:repeat(3,minmax(0,1fr))}
  .g-dash .wide-2{grid-column:span 1}
}
</style>
</head>
<body>
<!-- Layar PIN Masuk Aplikasi -->
<div id="pinOv" role="dialog" aria-modal="true" aria-labelledby="pinTitle">
  <div class="pin-card">
    <img src="logo-kaf.png" alt="Logo Kas Ayaral Family" class="pin-logo-img">
    <strong id="pinTitle" style="font-size:18px;display:block">KAS AYARAL FAMILY</strong>
    <small style="display:block;margin-top:2px">Masukkan PIN keluarga untuk membuka catatan kas</small>
    <div class="pin-dots" id="pinDots">
      <span class="pin-dot"></span><span class="pin-dot"></span><span class="pin-dot"></span><span class="pin-dot"></span>
    </div>
    <div class="pin-inp-row">
      <input type="password" inputmode="numeric" maxlength="12" id="pinInput" class="pin-inp" placeholder="••••" autocomplete="current-password">
      <button type="button" class="th-btn" id="pinEye" title="Tampilkan / Sembunyikan PIN" aria-label="Tampilkan PIN">👁️</button>
    </div>
    <div class="pin-err" id="pinErr"></div>
    <div class="pin-pad" id="pinPad">
      <button type="button" data-k="1">1</button><button type="button" data-k="2">2</button><button type="button" data-k="3">3</button>
      <button type="button" data-k="4">4</button><button type="button" data-k="5">5</button><button type="button" data-k="6">6</button>
      <button type="button" data-k="7">7</button><button type="button" data-k="8">8</button><button type="button" data-k="9">9</button>
      <button type="button" data-k="clr" style="font-size:13px;color:var(--mu)">Hapus</button>
      <button type="button" data-k="0">0</button>
      <button type="button" data-k="bs">&#9003;</button>
    </div>
    <button type="button" class="bt" id="pinSubmit" style="width:100%;margin-top:12px;padding:12px 16px;font-size:15px">Masuk Aplikasi</button>
  </div>
</div>

<!-- Indikator Proses / Loading Global -->
<div id="busyBar" role="status" aria-live="polite">
  <span class="spin"></span>
  <span id="busyText">Sedang memproses...</span>
</div>

<div id="app">
  <nav id="nav">
    <div class="lg">
      <img src="logo-kaf.png" alt="Logo KAF" class="lg-img">
      <span>KAS AYARAL<br><small style="font-weight:600">FAMILY FINANCE</small></span>
    </div>
    <button type="button" data-p="home" class="on">
      <svg viewBox="0 0 24 24"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
      <span>Beranda</span>
    </button>
    <button type="button" data-p="input">
      <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="16"/><line x1="8" y1="12" x2="16" y2="12"/></svg>
      <span>Input Kas</span>
    </button>
    <button type="button" data-p="rw">
      <svg viewBox="0 0 24 24"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
      <span>Riwayat</span>
    </button>
    <button type="button" data-p="set">
      <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
      <span>Pengaturan</span>
    </button>
    <div class="nav-foot">Terhubung ke Google Sheets<br><strong style="color:var(--inc)">● Sinkronisasi Aktif</strong></div>
  </nav>

  <div class="cn">
    <header>
      <div class="hd-title">
        <h1><span class="dot-live"></span>KAS AYARAL FAMILY</h1>
      </div>
      <div class="hd-ctrl">
        <div class="who" id="who" aria-label="Pilih Penginput"></div>
        <button type="button" class="th-btn" id="refBtn" title="Sinkronkan Ulang Data" aria-label="Refresh Data">🔄</button>
        <button type="button" class="th-btn" id="thBtn" title="Ganti Tema Gelap / Terang" aria-label="Ganti Tema">🌙</button>
      </div>
    </header>
    <main id="m"><p class="mu">Memuat data keluarga...</p></main>
  </div>
</div>

<!-- Modal Detail Arus Kas -->
<div class="modal-ov" id="cfModal">
  <div class="modal-box">
    <div class="modal-hd">
      <div>
        <strong style="font-size:17px">Detail Arus Kas Bulanan</strong>
        <div class="mu">Perbandingan pemasukan & pengeluaran lengkap dengan nominal</div>
      </div>
      <button type="button" class="bt2 bt-sm" data-close="cfModal">✕ Tutup</button>
    </div>
    <div id="cfModalBody"></div>
  </div>
</div>

<!-- Modal Rincian Saldo / Kategori per Periode -->
<div class="modal-ov" id="saldoModal">
  <div class="modal-box sm">
    <div class="modal-hd">
      <div>
        <strong id="saldoModalTitle" style="font-size:17px">Rincian Saldo</strong>
        <div class="mu" id="saldoModalSub">Ringkasan per kategori sesuai periode terpilih</div>
      </div>
      <button type="button" class="bt2 bt-sm" data-close="saldoModal">✕ Tutup</button>
    </div>
    <div id="saldoModalBody"></div>
  </div>
</div>

<!-- Modal Edit Item Riwayat -->
<div class="modal-ov" id="editModal">
  <div class="modal-box sm">
    <div class="modal-hd">
      <div>
        <strong style="font-size:17px">Edit Data Riwayat</strong>
        <div class="mu">Perbarui detail transaksi atau transfer yang tersimpan</div>
      </div>
      <button type="button" class="bt2 bt-sm" data-close="editModal">✕ Tutup</button>
    </div>
    <div id="editModalBody"></div>
  </div>
</div>

<div id="kp">
  <div>
    <div id="kd">0</div>
    <div class="keys">
      <button type="button">7</button><button type="button">8</button><button type="button">9</button>
      <button type="button">4</button><button type="button">5</button><button type="button">6</button>
      <button type="button">1</button><button type="button">2</button><button type="button">3</button>
      <button type="button">000</button><button type="button">0</button><button type="button" id="bs">&#9003;</button>
      <button type="button" class="ok" id="ok">Selesai</button>
    </div>
  </div>
</div>

<div id="tip"></div>
<div id="toast"></div>

<script>
const API='https://script.google.com/macros/s/AKfycbzlvaYErQAW2t_1TZIZV0WJP5C5IT_bIyeFZnLN3yqhPTcBYTKs780Rde4AQ4TcEKneSQ/exec';
const $=s=>document.querySelector(s),M=$('#m'),LS=localStorage,COARSE=matchMedia('(pointer:coarse)').matches;
const fm=n=>Number(n||0).toLocaleString('id-ID');
const jt=n=>Math.abs(n)>=1e6?(n/1e6).toFixed(1).replace('.',',')+' jt':(Math.abs(n)>=1e3?Math.round(n/1e3)+' rb':fm(n));
const jtShort=n=>Math.abs(n)>=1e6?(n/1e6).toFixed(1).replace('.',',')+'jt':(Math.abs(n)>=1e3?Math.round(n/1e3)+'rb':String(n));
const td=()=>{const d=new Date();return new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,10)};
const BL=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'];
const RC=['var(--suami)','var(--istri)','var(--saving)','var(--bisnis)'];
const SC_CLS=['sc-suami','sc-istri','sc-saving','sc-bisnis'];
const CAT_PAL=['#0f766e','#2563eb','#db2777','#d97706','#7c3aed','#059669','#e11d48','#0284c7'];

const ICO_EDIT='<svg viewBox="0 0 24 24"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>';
const ICO_DEL='<svg viewBox="0 0 24 24"><polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><line x1="10" y1="11" x2="10" y2="17"/><line x1="14" y1="11" x2="14" y2="17"/></svg>';

let PIN=LS.kasPin||'',D,who=LS.kasWho||'Suami',page='home',it='trx',rows=[],tf={jumlah:0,dari:0,ke:2},sc='',kpCb,kv='';
const firstOfMonth=()=>td().slice(0,8)+'01';
let P={mode:'bulan',bulan:td().slice(0,7),tahun:td().slice(0,4),dari:firstOfMonth(),sampai:td()};
let RF={jenis:'Semua',rek:'Semua',q:'',cats:[]};
let rwCache=[];
let homePeriodTrx=[];
let lastArusKas=[];
let editingAssetId='';
let isBusy=false;

const CACHE={dash:{},rw:{}};
function clearDataCache(){CACHE.dash={};CACHE.rw={}}

// Helper indikator loading saat transaksi/pengaturan dikirim ke Google Sheets
function setBusy(on,msg='Sedang menyimpan ke Google Sheets...',btn=null,btnLabel='Menyimpan...'){
  isBusy=on;
  const bar=$('#busyBar');
  $('#busyText').textContent=msg;
  bar.classList.toggle('show',on);
  if(btn){
    if(on){
      btn.dataset.origHtml=btn.innerHTML;
      btn.disabled=true;
      btn.innerHTML=`<span class="spin white"></span><span>${esc(btnLabel)}</span>`;
    }else{
      btn.disabled=false;
      if(btn.dataset.origHtml!==undefined)btn.innerHTML=btn.dataset.origHtml;
    }
  }
}

async function runAction(opts,fn){
  if(isBusy)return;
  const {msg='Sedang menyimpan...',btn=null,btnLabel='Menyimpan...'}=opts||{};
  setBusy(true,msg,btn,btnLabel);
  try{
    return await fn();
  }finally{
    setBusy(false,msg,btn,btnLabel);
  }
}

// Tema default mengikuti pengaturan perangkat
let manualTheme='';
const sysScheme=matchMedia('(prefers-color-scheme:dark)');
function syncDeviceTheme(){
  if(manualTheme)return;
  const t=sysScheme.matches?'dark':'light';
  document.documentElement.setAttribute('data-theme',t);
  $('#thBtn').textContent=t==='dark'?'☀️':'🌙';
}
syncDeviceTheme();
sysScheme.addEventListener('change',syncDeviceTheme);

$('#thBtn').onclick=()=>{
  const cur=document.documentElement.getAttribute('data-theme')==='dark'?'dark':'light';
  const next=cur==='dark'?'light':'dark';
  manualTheme=next;
  document.documentElement.setAttribute('data-theme',next);
  $('#thBtn').textContent=next==='dark'?'☀️':'🌙';
};
$('#refBtn').onclick=()=>{clearDataCache();toast('Memperbarui data dari server...');render()};

// Tutup modal lewat tombol close atau klik backdrop
document.querySelectorAll('.modal-ov').forEach(ov=>{
  ov.addEventListener('click',e=>{if(e.target===ov)ov.classList.remove('show')});
});
document.querySelectorAll('[data-close]').forEach(btn=>{
  btn.addEventListener('click',()=>{
    const id=btn.dataset.close;
    const el=document.getElementById(id);
    if(el)el.classList.remove('show');
  });
});

// Logika Layar PIN
function updatePinDots(){
  const len=$('#pinInput').value.length;
  document.querySelectorAll('#pinDots .pin-dot').forEach((d,i)=>d.classList.toggle('fill',i<len));
}
function showPinScreen(errMsg=''){
  $('#pinOv').classList.add('show');
  $('#pinErr').textContent=errMsg;
  $('#pinInput').value='';
  updatePinDots();
  setTimeout(()=>$('#pinInput').focus(),60);
}
function hidePinScreen(){
  $('#pinOv').classList.remove('show');
  $('#pinErr').textContent='';
}

$('#pinInput').oninput=()=>{$('#pinErr').textContent='';updatePinDots()};
$('#pinInput').onkeydown=e=>{if(e.key==='Enter')$('#pinSubmit').click()};
$('#pinEye').onclick=()=>{
  const inp=$('#pinInput');
  const show=inp.type==='password';
  inp.type=show?'text':'password';
  $('#pinEye').textContent=show?'🙈':'👁️';
};
$('#pinPad').onclick=e=>{
  const b=e.target.closest('button');if(!b)return;
  const k=b.dataset.k, inp=$('#pinInput');
  if(k==='clr')inp.value='';
  else if(k==='bs')inp.value=inp.value.slice(0,-1);
  else if(inp.value.length<12)inp.value+=k;
  $('#pinErr').textContent='';
  updatePinDots();
};
$('#pinSubmit').onclick=()=>{
  const val=$('#pinInput').value.trim();
  if(!val){$('#pinErr').textContent='Masukkan PIN terlebih dahulu';return}
  PIN=val;
  loadInitWithPin($('#pinSubmit'));
};

const rc=n=>{
  const idx=D.rekening.findIndex(r=>r.nama.toLowerCase()===String(n||'').toLowerCase());
  return RC[idx]||'#64748b';
};
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

function toast(t){
  const e=$('#toast');e.textContent=t;e.style.display='block';
  clearTimeout(e._t);e._t=setTimeout(()=>e.style.display='none',2800);
}

function saveDraft(){try{LS.kasDraft=JSON.stringify(rows)}catch(e){}}
function loadDraft(){
  try{
    const d=JSON.parse(LS.kasDraft||'[]');
    if(Array.isArray(d)&&d.length)return d;
  }catch(e){}
  return null;
}

async function get(q){return(await fetch(API+'?pin='+encodeURIComponent(PIN)+'&'+q)).json()}
async function post(d){d.pin=PIN;return(await fetch(API,{method:'POST',body:JSON.stringify(d)})).json()}

async function loadInitWithPin(btn=null){
  await runAction({msg:'Memverifikasi PIN & memuat data...',btn,btnLabel:'Memeriksa PIN...'},async()=>{
    let res;
    try{res=await get('action=init')}catch(e){
      if($('#pinOv').classList.contains('show'))$('#pinErr').textContent='Gagal terhubung ke server. Cek internet Anda.';
      else M.innerHTML='<div class="card"><p class="out" style="margin:0">Tidak bisa terhubung ke server. Periksa koneksi internet lalu muat ulang halaman.</p></div>';
      return;
    }
    if(res.error){
      if(res.error==='PIN salah'){
        LS.removeItem('kasPin');
        PIN='';
        showPinScreen('PIN salah. Silakan coba lagi.');
      }else{
        hidePinScreen();
        M.innerHTML='<div class="card"><p class="out" style="margin:0">'+esc(res.error)+'</p></div>';
      }
      return;
    }
    D=res;
    LS.kasPin=PIN;
    hidePinScreen();
    nm();drawWho();
    sc=cats('Keluar')[0]||'';
    const draft=loadDraft();
    if(draft)rows=draft;else newRow();
    go('home');
  });
}

async function init(){
  if(!PIN){
    showPinScreen();
    return;
  }
  await loadInitWithPin();
}

const nm=()=>{
  const def=['Suami','Istri','Tabungan','Bisnis'];
  D.rekening.forEach((r,i)=>{r.nama=r.nama||def[i]||('Rekening '+(i+1))});
  if(!D.aset)D.aset={hargaEmas:0,total:0,items:[]};
  if(!Array.isArray(D.aset.items))D.aset.items=[];
};
const upd=r=>{
  D={...D,...(r.init||{})};
  if(r.budget)D.budget=r.budget;
  if(r.aset)D.aset=r.aset;
  nm();
  clearDataCache();
};

function drawWho(){
  $('#who').innerHTML=D.inputter.map(n=>{
    const active=n===who;
    const cls=active?(n==='Suami'?'on on-suami':n==='Istri'?'on on-istri':'on on-other'):'';
    return `<button type="button" data-w="${esc(n)}" class="${cls}"><span class="wdot"></span>${esc(n)}</button>`;
  }).join('');
}

$('#who').onclick=e=>{
  const b=e.target.closest('[data-w]');if(!b)return;
  who=b.dataset.w;LS.kasWho=who;drawWho();
  rows.forEach(r=>{if(!r.jumlah)r.rek=Math.max(0,D.rekening.findIndex(x=>x.nama===who))});
  saveDraft();
  if(page==='input')render();
};

const act=(j,k)=>D.master.filter(m=>m.jenis===j&&(!k||m.kategori===k)&&m.status!=='Sembunyi');
const cats=j=>[...new Set(act(j).map(m=>m.kategori))];
const subs=(j,k)=>act(j,k).map(m=>m.sub);

$('#nav').onclick=e=>{const b=e.target.closest('[data-p]');if(b)go(b.dataset.p)};
function go(p){
  page=p;
  document.querySelectorAll('nav button').forEach(b=>b.classList.toggle('on',b.dataset.p===p));
  render();scrollTo(0,0);
}
function render(){
  M.classList.toggle('has-dock',page==='input'&&it==='trx');
  ({home,input:inputP,rw:riwayat,set:settings})[page]();
}

function periodLabel(){
  if(P.mode==='bulan'){
    const [y,m]=P.bulan.split('-');
    return `${BL[(Number(m)||1)-1]} ${y}`;
  }
  if(P.mode==='tahun')return `Tahun ${P.tahun}`;
  if(P.mode==='rentang')return `${P.dari} s/d ${P.sampai}`;
  return 'Semua Waktu';
}

function perBar(extra=''){
  const y=+td().slice(0,4);
  return`<div class="bar">
    <select id="pm">
      <option value="bulan"${P.mode==='bulan'?' selected':''}>Per Bulan</option>
      <option value="tahun"${P.mode==='tahun'?' selected':''}>Per Tahun</option>
      <option value="rentang"${P.mode==='rentang'?' selected':''}>Rentang Tanggal</option>
      <option value="semua"${P.mode==='semua'?' selected':''}>Semua Data</option>
    </select>
    ${P.mode==='bulan'?`<input type="month" id="pb" value="${P.bulan}" aria-label="Pilih Bulan">`:''}
    ${P.mode==='tahun'?`<select id="py" aria-label="Pilih Tahun">${[y,y-1,y-2,y-3].map(v=>`<option${String(v)===P.tahun?' selected':''}>${v}</option>`).join('')}</select>`:''}
    ${P.mode==='rentang'?`<div class="rng-wrap">
      <input type="date" id="pDari" value="${P.dari}" aria-label="Dari Tanggal">
      <span class="mu">s/d</span>
      <input type="date" id="pSampai" value="${P.sampai}" aria-label="Sampai Tanggal">
    </div>`:''}
    ${extra}
  </div>`;
}
function bindPer(){
  $('#pm').onchange=e=>{P.mode=e.target.value;render()};
  const b=$('#pb'),y=$('#py'),d1=$('#pDari'),d2=$('#pSampai');
  if(b)b.onchange=()=>{if(b.value){P.bulan=b.value;render()}};
  if(y)y.onchange=()=>{if(y.value){P.tahun=y.value;render()}};
  if(d1)d1.onchange=()=>{if(d1.value){P.dari=d1.value;if(P.sampai&&P.dari>P.sampai)P.sampai=P.dari;render()}};
  if(d2)d2.onchange=()=>{if(d2.value){P.sampai=d2.value;if(P.dari&&P.sampai<P.dari)P.dari=P.sampai;render()}};
}

const pcol=p=>p>=1?'var(--out)':p>=.8?'var(--or)':'var(--inc)';

function bars(a,detailed=false){
  if(!a||!a.length)return'<p class="mu">Belum ada data arus kas.</p>';
  const n=a.length;
  const W=detailed?Math.max(n*96,680):Math.max(n*52,360);
  const H=detailed?270:185;
  const baseY=detailed?228:152;
  const plotH=detailed?180:114;
  const mx=Math.max(1,...a.map(x=>Math.max(x.masuk,x.keluar)));
  const gw=(W-24)/n;
  const bw=Math.min(detailed?28:16,Math.max(6,gw*0.36));

  const svg=`<svg class="cf-svg" viewBox="0 0 ${W} ${H}" ${detailed?`style="min-width:${W}px"`:''} role="img" aria-label="Arus kas">
    <line x1="12" y1="${baseY}" x2="${W-12}" y2="${baseY}" stroke="var(--bd)"/>
    <line x1="12" y1="${baseY-plotH}" x2="${W-12}" y2="${baseY-plotH}" stroke="var(--bd)" stroke-dasharray="3 3" opacity=".55"/>
    <text x="12" y="14" font-size="11" fill="var(--mu)">Maks: Rp ${fm(mx)}</text>
    ${a.map((x,i)=>{
      const c=12+i*gw+gw/2,h1=(x.masuk/mx)*plotH,h2=(x.keluar/mx)*plotH;
      const lbl=BL[+x.bulan.slice(5)-1]+(detailed?' '+x.bulan.slice(2,4):'');
      const y1=baseY-h1,y2=baseY-h2;
      return`<g class="svg-tip" data-tip="${BL[+x.bulan.slice(5)-1]} ${x.bulan.slice(0,4)}: Masuk Rp ${fm(x.masuk)} | Keluar Rp ${fm(x.keluar)}">
        <rect x="${(c-bw-1.5).toFixed(1)}" y="${y1.toFixed(1)}" width="${bw.toFixed(1)}" height="${h1.toFixed(1)}" rx="3" fill="var(--inc)"/>
        ${detailed&&x.masuk>0?`<text x="${(c-bw/2-1.5).toFixed(1)}" y="${Math.max(26,y1-5).toFixed(1)}" font-size="10" font-weight="700" text-anchor="middle" fill="var(--inc)">${jt(x.masuk)}</text>`:''}
        <rect x="${(c+1.5).toFixed(1)}" y="${y2.toFixed(1)}" width="${bw.toFixed(1)}" height="${h2.toFixed(1)}" rx="3" fill="var(--out)"/>
        ${detailed&&x.keluar>0?`<text x="${(c+bw/2+1.5).toFixed(1)}" y="${Math.max(26,y2-5).toFixed(1)}" font-size="10" font-weight="700" text-anchor="middle" fill="var(--out)">${jt(x.keluar)}</text>`:''}
        <text x="${c.toFixed(1)}" y="${baseY+18}" font-size="${detailed?'11.5':'10.5'}" font-weight="600" text-anchor="middle" fill="var(--mu)">${lbl}</text>
      </g>`;
    }).join('')}
  </svg>`;

  return (detailed?`<div class="cf-wrap">${svg}</div>`:svg)+
  `<small style="display:block;margin-top:6px"><span style="color:var(--inc)">&#9632;</span> Pemasukan &nbsp;&nbsp;<span style="color:var(--out)">&#9632;</span> Pengeluaran</small>`;
}

function openArusKasModal(){
  if(!lastArusKas.length)return toast('Belum ada data arus kas untuk ditampilkan');
  const tbl=`<table class="modal-tbl">
    <thead><tr><th>Bulan</th><th>Pemasukan</th><th>Pengeluaran</th><th>Selisih</th></tr></thead>
    <tbody>
      ${lastArusKas.map(x=>{
        const diff=Number(x.masuk||0)-Number(x.keluar||0);
        const lbl=BL[+x.bulan.slice(5)-1]+' 20'+x.bulan.slice(2,4);
        return`<tr>
          <td><strong>${lbl}</strong></td>
          <td class="inc num">Rp ${fm(x.masuk)}</td>
          <td class="out num">Rp ${fm(x.keluar)}</td>
          <td class="${diff>=0?'inc':'out'} num"><strong>${diff>=0?'+':''}Rp ${fm(diff)}</strong></td>
        </tr>`;
      }).join('')}
    </tbody>
  </table>`;
  $('#cfModalBody').innerHTML=bars(lastArusKas,true)+tbl;
  $('#cfModal').classList.add('show');
}

function summarizeByCategory(trxList){
  const map=new Map();
  (trxList||[]).forEach(x=>{
    const cat=x.kategori||'Tanpa Kategori';
    if(!map.has(cat))map.set(cat,{kategori:cat,keluar:0,masuk:0,count:0});
    const row=map.get(cat);
    const amt=Number(x.jumlah)||0;
    if(x.jenis==='Masuk')row.masuk+=amt;
    else row.keluar+=amt;
    row.count+=1;
  });
  return [...map.values()].sort((a,b)=>(b.keluar+b.masuk)-(a.keluar+a.masuk));
}

function openSaldoSummaryModal(kind, rekName=''){
  const pLbl=periodLabel();
  const aset=D.aset||{hargaEmas:0,total:0,items:[]};
  const items=aset.items||[];

  if(kind==='aset'){
    $('#saldoModalTitle').textContent='Rincian Saldo Aset';
    $('#saldoModalSub').textContent=`Harga Emas Acuan: Rp ${fm(aset.hargaEmas)}/gram · Total: Rp ${fm(aset.total)}`;
    $('#saldoModalBody').innerHTML=`
      <div class="bdg-sum" style="margin-bottom:14px">
        <span>Total Nilai Saldo Aset</span>
        <b class="num">Rp ${fm(aset.total)}</b>
      </div>
      ${items.length?items.map(it=>`<div class="aset-item">
        <div style="min-width:0">
          <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">
            <span class="aset-badge">${esc(it.tipe||'Aset')}</span>
            <strong>${esc(it.nama)}</strong>
          </div>
          <small>${it.mode==='Gram'?`${esc(it.gram)} gram × Rp ${fm(aset.hargaEmas)}`:'Nilai terukur/taksiran'}${it.catatan?' · '+esc(it.catatan):''}</small>
        </div>
        <b class="num" style="color:var(--aset);white-space:nowrap">Rp ${fm(it.nilai)}</b>
      </div>`).join(''):'<p class="mu">Belum ada item aset yang tercatat.</p>'}
      <div class="act" style="margin-top:16px">
        <button type="button" class="bt" style="width:100%" id="btnGoAsetSet">Kelola / Update Harga & Aset di Pengaturan</button>
      </div>`;
    $('#saldoModal').classList.add('show');
    const goBtn=$('#btnGoAsetSet');
    if(goBtn)goBtn.onclick=()=>{$('#saldoModal').classList.remove('show');go('set')};
    return;
  }

  let scopedTrx=homePeriodTrx||[];
  let title='Rangkuman per Kategori';
  let sub=`Periode: ${pLbl}`;
  if(kind==='rek'&&rekName){
    scopedTrx=scopedTrx.filter(x=>String(x.rekening||'').toLowerCase()===String(rekName).toLowerCase());
    title=`Rekening ${rekName} · Per Kategori`;
    sub=`Periode: ${pLbl} · Transaksi langsung rekening ${rekName}`;
  }else if(kind==='siappakai'){
    title='Total Saldo Siap Pakai · Per Kategori';
    sub=`Periode: ${pLbl} · Gabungan Suami, Istri, Tabungan & Bisnis`;
  }else if(kind==='grandtotal'){
    title='Total Saldo & Aset · Ringkasan';
    sub=`Periode: ${pLbl} · Kas Siap Pakai + Saldo Aset`;
  }

  const catsSummary=summarizeByCategory(scopedTrx);
  const totK=scopedTrx.filter(x=>x.jenis==='Keluar').reduce((s,x)=>s+(Number(x.jumlah)||0),0);
  const totM=scopedTrx.filter(x=>x.jenis==='Masuk').reduce((s,x)=>s+(Number(x.jumlah)||0),0);

  $('#saldoModalTitle').textContent=title;
  $('#saldoModalSub').textContent=sub;
  $('#saldoModalBody').innerHTML=`
    <div class="g-kpi" style="margin-bottom:12px">
      <div class="card" style="padding:10px 12px"><small>Masuk (${esc(pLbl)})</small><b class="inc num" style="font-size:15px">Rp ${fm(totM)}</b></div>
      <div class="card" style="padding:10px 12px"><small>Keluar (${esc(pLbl)})</small><b class="out num" style="font-size:15px">Rp ${fm(totK)}</b></div>
      <div class="card" style="padding:10px 12px"><small>Jumlah Trx</small><b class="num" style="font-size:15px">${scopedTrx.length} item</b></div>
    </div>
    ${kind==='grandtotal'?`<div class="bdg-sum" style="margin-bottom:12px">
      <span>Komposisi Saldo Aset</span>
      <b class="num">Rp ${fm(aset.total)}</b>
    </div>`:''}
    ${catsSummary.length?catsSummary.map(c=>`<div class="aset-item">
      <div style="min-width:0">
        <strong>${esc(c.kategori)}</strong>
        <div><small>${c.count} transaksi${c.masuk>0?' · Masuk Rp '+fm(c.masuk):''}${c.keluar>0?' · Keluar Rp '+fm(c.keluar):''}</small></div>
      </div>
      <div style="text-align:right;flex:none">
        ${c.keluar>0?`<div class="out num" style="font-weight:700;font-size:13px">-Rp ${fm(c.keluar)}</div>`:''}
        ${c.masuk>0?`<div class="inc num" style="font-weight:700;font-size:13px">+Rp ${fm(c.masuk)}</div>`:''}
      </div>
    </div>`).join(''):'<p class="mu">Tidak ada transaksi masuk/keluar pada periode yang dipilih.</p>'}`;
  $('#saldoModal').classList.add('show');
}

function donut(k){
  const sg=[['Kebutuhan',k.Kebutuhan,'var(--pr)'],['Keinginan',k.Keinginan,'var(--or)'],['Tabungan',Math.max(0,k.Tabungan),'var(--inc)'],['Lainnya',k.Lainnya,'#94a3b8']];
  const t=sg.reduce((s,x)=>s+x[1],0);let c=0;
  return`<div class="ln" style="align-items:center;gap:14px">
    <svg viewBox="0 0 100 100" width="104" height="104" style="flex:none" role="img" aria-label="Porsi pengeluaran">
      <g transform="rotate(-90 50 50)" fill="none" stroke-width="16">
        <circle cx="50" cy="50" r="40" stroke="var(--bd)"/>
        ${t?sg.map(x=>{const l=x[1]/t*251.3,o=-c;c+=l;return`<circle cx="50" cy="50" r="40" stroke="${x[2]}" stroke-dasharray="${l} 251.3" stroke-dashoffset="${o}"/>`}).join(''):''}
      </g>
    </svg>
    <div style="flex:1;min-width:0;font-size:13px">
      ${sg.filter(x=>x[1]>0||x[0]!=='Lainnya').map(x=>`<div class="mb" style="margin-bottom:7px">
        <div class="ln"><span><span style="color:${x[2]}">&#9632;</span> ${x[0]}</span><strong>${t?Math.round(x[1]/t*100):0}%</strong></div>
        <small class="num">Rp ${fm(x[1])}</small>
      </div>`).join('')}
    </div>
  </div>`;
}

function line(h,bt){
  const dim=h.hariDalamBulan,d=h.data,mx=Math.max(1,bt,...d.map(x=>x.kumulatif)),X=i=>10+i/dim*280,Y=v=>92-v/mx*80;
  return`<svg viewBox="0 0 300 112" style="width:100%;height:auto;display:block" role="img" aria-label="Tren pengeluaran harian">
    <line x1="10" y1="92" x2="290" y2="92" stroke="var(--bd)"/>
    ${bt>0?`<line x1="10" x2="290" y1="${Y(bt)}" y2="${Y(bt)}" stroke="var(--or)" stroke-dasharray="4 4"/>`:''}
    <polyline fill="none" stroke="var(--out)" stroke-width="2.5" stroke-linejoin="round" points="${d.map(x=>X(x.hari)+','+Y(x.kumulatif)).join(' ')}"/>
    ${d.map(x=>`<circle class="svg-tip" data-tip="Tgl ${x.hari}: Kumulatif Rp ${fm(x.kumulatif)}" cx="${X(x.hari)}" cy="${Y(x.kumulatif)}" r="3.5" fill="var(--out)"/>`).join('')}
    <text x="10" y="106" font-size="11" fill="var(--mu)">Tgl 1</text>
    <text x="290" y="106" font-size="11" text-anchor="end" fill="var(--mu)">Tgl ${dim}</text>
  </svg>
  <small>${bt>0?'<span style="color:var(--or)">- - -</span> Batas total budget bulanan':'Isi budget di menu Pengaturan untuk melihat garis batas'}</small>`;
}

function renderDashboardBody(r,rwForRek){
  lastArusKas=r.arusKas||[];
  homePeriodTrx=(rwForRek&&Array.isArray(rwForRek.transaksi))?rwForRek.transaksi:[];
  const dl=(a,b)=>b>0&&P.mode!=='semua'&&P.mode!=='rentang'?`<small>${a>=b?'▲ Naik':'▼ Turun'} ${Math.round(Math.abs(a-b)/b*100)}% vs ${P.mode} lalu</small>`:'<small>Periode aktif</small>';
  const ks=r.kategori.filter(k=>k.realisasi>0||k.budget>0).sort((a,b)=>b.realisasi-a.realisasi);
  const al=r.kategori.filter(k=>k.persen!==null&&k.persen>=.8);
  const tb=r.tabungan,tp=tb.target>0?tb.tercapai/tb.target:null;

  const pr={};
  D.rekening.forEach(dr=>{pr[dr.nama]=0});
  if(r.perRekening&&typeof r.perRekening==='object'){
    Object.keys(r.perRekening).forEach(k=>{pr[k]=Number(r.perRekening[k])||0});
  }else if(rwForRek&&Array.isArray(rwForRek.transaksi)){
    rwForRek.transaksi.forEach(t=>{
      if(t.jenis==='Keluar'){
        const namaRek=t.rekening||'Lainnya';
        pr[namaRek]=(pr[namaRek]||0)+(Number(t.jumlah)||0);
      }
    });
  }
  const rekSpendKeys=[...new Set([...D.rekening.map(x=>x.nama),...Object.keys(pr)])];
  const rekSpendTotal=rekSpendKeys.reduce((s,k)=>s+(pr[k]||0),0);

  const rekList=D.rekening.map((dr,i)=>{
    const found=(r.rekening||[]).find(x=>String(x.nama).toLowerCase()===String(dr.nama).toLowerCase())||r.rekening[i]||{nama:dr.nama,saldo:0};
    return {nama:dr.nama,saldo:Number(found.saldo||0)};
  });
  const totalSaldoSiapPakai=rekList.reduce((sum,x)=>sum+x.saldo,0);
  const saldoAset=Number((r.aset&&r.aset.total)??(D.aset&&D.aset.total)??0);
  const totalKeseluruhan=totalSaldoSiapPakai+saldoAset;

  $('#hm').outerHTML=`
    <div class="sal-wrap">
      <div class="g-sal-top">
        ${rekList.map((x,i)=>`<div class="sc ${SC_CLS[i]||'sc-siappakai'} clickable" data-saldo-kind="rek" data-saldo-rek="${esc(x.nama)}" role="button" tabindex="0" title="Klik untuk rangkuman kategori ${esc(x.nama)}">
          <small>Saldo ${esc(x.nama)}</small>
          <b class="num">Rp ${fm(x.saldo)}</b>
          <span class="sc-hint">Klik rangkuman kategori ›</span>
        </div>`).join('')}
        <div class="sc sc-siappakai clickable" data-saldo-kind="siappakai" role="button" tabindex="0" title="Klik untuk rangkuman kategori total saldo siap pakai">
          <small>TOTAL SALDO SIAP PAKAI</small>
          <b class="num">Rp ${fm(totalSaldoSiapPakai)}</b>
          <span class="sc-hint">Suami + Istri + Tabungan + Bisnis ›</span>
        </div>
        <div class="sc sc-aset clickable" data-saldo-kind="aset" role="button" tabindex="0" title="Klik untuk rincian aset">
          <small>Saldo Aset</small>
          <b class="num">Rp ${fm(saldoAset)}</b>
          <span class="sc-hint">Klik untuk rincian aset ›</span>
        </div>
      </div>
      <div class="sc sc-total clickable" data-saldo-kind="grandtotal" role="button" tabindex="0" title="Klik untuk ringkasan total saldo & aset">
        <small>Total Saldo & Aset (Grand Total)</small>
        <b class="num">Rp ${fm(totalKeseluruhan)}</b>
        <span class="sc-hint">Saldo Siap Pakai: Rp ${fm(totalSaldoSiapPakai)} · Aset: Rp ${fm(saldoAset)}</span>
      </div>
    </div>

    <div class="g-kpi">
      <div class="card kpi">
        <div><small>Pemasukan</small><b class="inc num">Rp ${jt(r.masuk)}</b>${dl(r.masuk,r.prev&&r.prev.masuk)}</div>
        <div class="kpi-ic" style="background:var(--inc-bg);color:var(--inc)">↓</div>
      </div>
      <div class="card kpi">
        <div><small>Pengeluaran</small><b class="out num">Rp ${jt(r.keluar)}</b>${dl(r.keluar,r.prev&&r.prev.keluar)}</div>
        <div class="kpi-ic" style="background:var(--out-bg);color:var(--out)">↑</div>
      </div>
      <div class="card kpi">
        <div><small>Selisih Kas</small><b class="${r.selisih<0?'out':'inc'} num">Rp ${jt(r.selisih)}</b><small>${r.selisih>=0?'Surplus kas':'Defisit kas'}</small></div>
        <div class="kpi-ic" style="background:var(--pr-bg);color:var(--pr)">=</div>
      </div>
    </div>

    ${al.length?al.map(k=>`<div class="al">⚠️ Pengeluaran <strong>${esc(k.kategori)}</strong> sudah mencapai <strong>${Math.round(k.persen*100)}%</strong> dari batas budget!</div>`).join(''):''}

    <div class="g-dash">
      <div class="card wide-2">
        <h3>
          <span>Arus Kas Bulanan</span>
          <button type="button" class="bt2 bt-sm" id="btnCfDetail">Lihat Detail</button>
        </h3>
        ${bars(r.arusKas,false)}
      </div>
      <div class="card"><h3>Porsi Pengeluaran</h3>${donut(r.kelompok)}</div>

      ${r.harian?`<div class="card"><h3>Tren Harian Bulan Ini</h3>${line(r.harian,r.totalBudget)}</div>`:''}

      <div class="card">
        <h3>Target Tabungan & Pengeluaran per Rekening</h3>
        <div class="ln"><b class="num" style="font-size:17px">Rp ${fm(tb.tercapai)}</b><small class="num">${tb.target>0?'Target Rp '+fm(tb.target):'Belum ada target'}</small></div>
        ${tp!==null?`<div class="pb"><i style="width:${Math.min(100,Math.max(0,tp*100))}%;background:var(--inc)"></i></div><small>${Math.round(tp*100)}% tercapai</small>`:''}
        <h3 style="margin-top:16px">Pengeluaran per Rekening</h3>
        ${rekSpendKeys.map(n=>{
          const val=pr[n]||0;
          const col=rc(n);
          return`<div class="mb">
            <div class="ln"><span>${esc(n)}</span><small class="num">Rp ${fm(val)}</small></div>
            <div class="pb"><i style="width:${rekSpendTotal?val/rekSpendTotal*100:0}%;background:${col}"></i></div>
          </div>`;
        }).join('')}
      </div>

      <div class="card">
        <h3>Budget per Kategori</h3>
        ${ks.length?ks.map(k=>`<div class="mb">
          <div class="ln"><span style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(k.kategori)}</span><small class="num" style="flex:none">${k.persen!==null?Math.round(k.persen*100)+'% · ':''}Rp ${jt(k.realisasi)}${k.budget?' / '+jt(k.budget):''}</small></div>
          <div class="pb"><i style="width:${Math.min(100,(k.persen===null?0:k.persen)*100)}%;background:${k.persen===null?'var(--mu)':pcol(k.persen)}"></i></div>
        </div>`).join(''):'<p class="mu">Belum ada pengeluaran pada periode ini.</p>'}
      </div>

      <div class="card">
        <h3>5 Pengeluaran Terbesar</h3>
        ${r.top5.length?r.top5.map(x=>`<div class="it">
          <div class="d" style="background:${rc(x.rekening)}"></div>
          <div class="it-main"><div class="it-title">${esc(x.kategori)} · ${esc(x.sub)}</div><small>${x.tanggal}${x.catatan?' · '+esc(x.catatan):''}</small></div>
          <b class="out num" style="flex:none">Rp ${fm(x.jumlah)}</b>
        </div>`).join(''):'<p class="mu">Belum ada data.</p>'}
      </div>
    </div>`;

  const detBtn=$('#btnCfDetail');
  if(detBtn)detBtn.onclick=openArusKasModal;
  M.querySelectorAll('[data-saldo-kind]').forEach(card=>{
    const openFn=()=>openSaldoSummaryModal(card.dataset.saldoKind,card.dataset.saldoRek||'');
    card.onclick=openFn;
    card.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();openFn()}};
  });
}

function filterByPeriodList(list){
  if(P.mode==='bulan')return list.filter(x=>(x.tanggal||'').slice(0,7)===P.bulan);
  if(P.mode==='tahun')return list.filter(x=>(x.tanggal||'').slice(0,4)===String(P.tahun));
  if(P.mode==='rentang'){
    return list.filter(x=>{
      const t=x.tanggal||'';
      if(P.dari&&t<P.dari)return false;
      if(P.sampai&&t>P.sampai)return false;
      return true;
    });
  }
  return list;
}

async function home(){
  M.innerHTML=perBar(`<div class="bar-sp"></div><button type="button" class="bt" data-go="input">+ Catat Transaksi</button>`)+'<p class="mu" id="hm">Memuat ringkasan...</p>';
  bindPer();
  const dashMode=P.mode==='rentang'?'semua':P.mode;
  const key=`${dashMode}|${P.bulan}|${P.tahun}`;
  const rwKey=`${dashMode}|${P.bulan}|${P.tahun}`;

  let r=CACHE.dash[key];
  let rw=CACHE.rw[rwKey];
  try{
    if(!r)r=await get(`action=dashboard&mode=${dashMode}&bulan=${P.bulan}&tahun=${P.tahun}`);
    if(!r.error&&!rw){
      const q=dashMode==='bulan'?'&bulan='+P.bulan:dashMode==='tahun'?'&tahun='+P.tahun:'';
      rw=await get('action=riwayat'+q);
      if(!rw.error)CACHE.rw[rwKey]=rw;
    }
  }catch(e){$('#hm').textContent='Gagal memuat data beranda';return}
  if(r.error){$('#hm').textContent=r.error;return}
  CACHE.dash[key]=r;

  let rFinal=r;
  let rwFinal=rw;
  if(P.mode==='rentang'&&rw&&!rw.error){
    const trxRng=filterByPeriodList(rw.transaksi||[]);
    const trfRng=filterByPeriodList(rw.transfer||[]);
    const masuk=trxRng.filter(x=>x.jenis==='Masuk').reduce((s,x)=>s+(Number(x.jumlah)||0),0);
    const keluar=trxRng.filter(x=>x.jenis==='Keluar').reduce((s,x)=>s+(Number(x.jumlah)||0),0);
    const kelMap={Kebutuhan:0,Keinginan:0,Lainnya:0};
    const katMap={};
    const rekMap={};
    trxRng.filter(x=>x.jenis==='Keluar').forEach(x=>{
      const amt=Number(x.jumlah)||0;
      const g=x.kelompok||'Lainnya';
      kelMap[g]=(kelMap[g]||0)+amt;
      katMap[x.kategori]=(katMap[x.kategori]||0)+amt;
      rekMap[x.rekening||'Lainnya']=(rekMap[x.rekening||'Lainnya']||0)+amt;
    });
    const setor=trfRng.reduce((s,x)=>{
      const amt=Number(x.jumlah)||0;
      if(x.ke==='Tabungan'||x.ke==='Saving')return s+amt;
      if(x.dari==='Tabungan'||x.dari==='Saving')return s-amt;
      return s;
    },0);
    const top5=[...trxRng.filter(x=>x.jenis==='Keluar')].sort((a,b)=>(Number(b.jumlah)||0)-(Number(a.jumlah)||0)).slice(0,5);
    rFinal={
      ...r,
      masuk,keluar,selisih:masuk-keluar,prev:null,harian:null,
      kelompok:{Kebutuhan:kelMap.Kebutuhan||0,Keinginan:kelMap.Keinginan||0,Tabungan:setor,Lainnya:kelMap.Lainnya||0},
      kategori:(r.kategori||[]).map(k=>({...k,realisasi:katMap[k.kategori]||0,persen:k.budget>0?(katMap[k.kategori]||0)/k.budget:null})),
      tabungan:{...(r.tabungan||{target:0}),tercapai:setor},
      perRekening:rekMap,
      top5
    };
    rwFinal={transaksi:trxRng,transfer:trfRng};
  }
  renderDashboardBody(rFinal,rwFinal);
}

function newRow(p){
  const j=p?p.jenis:'Keluar';
  const k=p&&cats(j).includes(p.kat)?p.kat:cats(j)[0];
  rows.push({
    tgl:p?p.tgl:td(),
    jenis:j,
    rek:p?p.rek:Math.max(0,D.rekening.findIndex(x=>x.nama===who)),
    kat:k,
    sub:subs(j,k)[0]||'',
    jumlah:0,
    cat:''
  });
  saveDraft();
}

const opt=(a,v)=>a.map(x=>`<option${x===v?' selected':''}>${esc(x)}</option>`).join('');
const chips=(sel,at)=>D.rekening.map((r,i)=>`<button type="button" ${at}="${i}" class="${sel===i?'sel-'+i:''}">${esc(r.nama)}</button>`).join('');

function rowH(r,i){
  const isM=r.jenis==='Masuk';
  return`<div class="blk ${isM?'is-masuk':''}" data-i="${i}">
    <div class="blk-hd">
      <div class="blk-tag">
        <span class="blk-num">#${i+1}</span>
        <span style="color:${isM?'var(--inc)':'var(--out)'}">${isM?'Pemasukan':'Pengeluaran'}</span>
      </div>
      <div class="blk-tools">
        <button type="button" class="ic-btn" data-a="dup" title="Salin blok ini">Salin</button>
        <button type="button" class="ic-btn del" data-a="del" title="Hapus blok ini">Hapus</button>
      </div>
    </div>
    <div class="blk-grid">
      <div class="fld">
        <label>Jenis Aktivitas</label>
        <div class="sg">
          <button type="button" data-j="Keluar" class="${!isM?'k':''}">Keluar</button>
          <button type="button" data-j="Masuk" class="${isM?'m':''}">Masuk</button>
        </div>
      </div>
      <div class="fld">
        <label>Tanggal</label>
        <input type="date" data-f="tgl" value="${r.tgl}">
      </div>
      <div class="fld">
        <label>Rekening / Sumber</label>
        <div class="ch">${chips(r.rek,'data-r')}</div>
      </div>
      <div class="fld">
        <label>Nominal</label>
        <div class="nom-box">
          <span class="nom-prefix">Rp</span>
          <input class="jm" data-f="jumlah" inputmode="numeric" placeholder="0" value="${r.jumlah?fm(r.jumlah):''}"${COARSE?' readonly':''}>
        </div>
      </div>
      <div class="fld">
        <label>Kategori</label>
        <select data-f="kat">${opt(cats(r.jenis),r.kat)}</select>
      </div>
      <div class="fld">
        <label>Sub-Kategori</label>
        <select data-f="sub">${opt(subs(r.jenis,r.kat),r.sub)}</select>
      </div>
      <div class="fld span-2">
        <label>Catatan ${r.kat==='Lainnya'?'<span class="out">(Wajib diisi)</span>':'(Opsional)'}</label>
        <input data-f="cat" value="${esc(r.cat)}" placeholder="${r.kat==='Lainnya'?'Jelaskan keperluan transaksi ini...':'Keterangan tambahan / nama toko...'}">
      </div>
    </div>
  </div>`;
}

function dockHtml(){
  const valid=rows.filter(r=>r.jumlah>0);
  const totK=valid.filter(r=>r.jenis==='Keluar').reduce((s,r)=>s+r.jumlah,0);
  const totM=valid.filter(r=>r.jenis==='Masuk').reduce((s,r)=>s+r.jumlah,0);
  return`<div class="dock" id="dock">
    <div class="dock-in">
      <div class="dock-stats">
        <div class="dock-stat"><small>Siap Simpan</small><b class="num">${valid.length}/${rows.length} baris</b></div>
        <div class="dock-stat"><small>Total Keluar</small><b class="out num">Rp ${fm(totK)}</b></div>
        <div class="dock-stat"><small>Total Masuk</small><b class="inc num">Rp ${fm(totM)}</b></div>
      </div>
      <div class="dock-btns">
        <button type="button" class="bt2" data-a="add">+ Baris</button>
        <button type="button" class="bt" data-a="save">Simpan Semua</button>
      </div>
    </div>
  </div>`;
}

function updateDock(){
  const d=$('#dock');
  if(d)d.outerHTML=dockHtml();
}

function inputP(){
  M.classList.toggle('has-dock',it==='trx');
  M.innerHTML=`<div class="s2">
    <button type="button" data-it="trx" class="${it==='trx'?'on':''}">Transaksi Multi-Baris</button>
    <button type="button" data-it="tf" class="${it==='tf'?'on':''}">Transfer Rekening</button>
  </div>`+(it==='trx'
    ?`<div class="rows-wrap" id="rows">${rows.map(rowH).join('')}</div>${dockHtml()}`
    :`<div class="card" style="max-width:560px">
      <h3>Pindah Saldo Antar Rekening</h3>
      <div class="fld mb"><label>Tanggal Transfer</label><input type="date" id="tft" value="${td()}"></div>
      <div class="fld mb"><label>Dari Rekening</label><div class="ch">${chips(tf.dari,'data-td')}</div></div>
      <div style="text-align:center;margin:6px 0"><button type="button" class="bt2" data-a="swap" style="padding:6px 14px;font-size:12.5px">&#8645; Tukar Posisi</button></div>
      <div class="fld mb"><label>Ke Rekening</label><div class="ch">${chips(tf.ke,'data-tk')}</div></div>
      <div class="fld mb"><label>Nominal Transfer</label><div class="nom-box"><span class="nom-prefix">Rp</span><input class="jm" id="tfa" inputmode="numeric" placeholder="0" value="${tf.jumlah?fm(tf.jumlah):''}"${COARSE?' readonly':''}></div></div>
      <div class="fld mb"><label>Catatan (Opsional)</label><input id="tfc" placeholder="Misal: Setor tabungan bulanan..."></div>
      <div class="act"><button type="button" class="bt" style="width:100%" data-a="tfs">Kirim Transfer</button></div>
    </div>`);
}

function keypad(v,cb){kv=v?String(v):'';kpCb=cb;$('#kd').textContent=fm(kv);$('#kp').classList.add('show')}
$('.keys').onclick=e=>{
  const b=e.target.closest('button');if(!b)return;
  if(b.id==='ok'){$('#kp').classList.remove('show');kpCb(+kv||0);return}
  if(b.id==='bs')kv=kv.slice(0,-1);
  else if(kv.length<12&&!(kv===''&&b.textContent[0]==='0'))kv+=b.textContent;
  $('#kd').textContent=fm(kv);
};
$('#kp').onclick=e=>{if(e.target.id==='kp')$('#kp').classList.remove('show')};

async function sendTf(btn){
  const d=D.rekening[tf.dari].nama,k=D.rekening[tf.ke].nama;
  if(d===k)return toast('Rekening asal dan tujuan harus berbeda');
  if(!(tf.jumlah>0))return toast('Isi nominal transfer terlebih dahulu');
  await runAction({msg:'Menyimpan transfer...',btn,btnLabel:'Mengirim Transfer...'},async()=>{
    try{
      const r=await post({action:'saveTransfer',inputter:who,tanggal:$('#tft').value,dari:d,ke:k,jumlah:tf.jumlah,catatan:$('#tfc').value});
      if(r.error)return toast(r.error);
      upd(r);tf.jumlah=0;inputP();toast('Transfer berhasil disimpan');
    }catch(e){toast('Gagal terhubung ke server')}
  });
}

async function saveAll(b){
  const use=rows.filter(r=>r.jumlah>0||r.cat.trim());
  for(const[i,r]of use.entries()){
    if(!(r.jumlah>0))return toast('Baris #'+(i+1)+': isi nominal transaksi');
    if(r.kat==='Lainnya'&&!r.cat.trim())return toast('Baris #'+(i+1)+': catatan wajib untuk kategori Lainnya');
  }
  if(!use.length)return toast('Belum ada transaksi yang diisi');
  await runAction({msg:`Menyimpan ${use.length} transaksi ke Google Sheets...`,btn:b,btnLabel:'Menyimpan...'},async()=>{
    try{
      const r=await post({
        action:'saveBatch',
        inputter:who,
        rows:use.map(r=>({tanggal:r.tgl,jenis:r.jenis,rekening:D.rekening[r.rek].nama,kategori:r.kat,sub:r.sub,jumlah:Number(r.jumlah),catatan:r.cat}))
      });
      if(r.error)toast(r.error);
      else{upd(r);rows=[];LS.removeItem('kasDraft');newRow();toast(r.saved+' transaksi tersimpan ke Google Sheets')}
    }catch(e){toast('Gagal terhubung, draf tetap tersimpan lokal')}
  });
  inputP();
}

function getFilteredRw(){
  const q=RF.q.toLowerCase().trim();
  return rwCache.filter(x=>{
    if(RF.jenis!=='Semua'){
      if(RF.jenis==='Transfer'&&x.s!=='Transfer')return false;
      if(RF.jenis!=='Transfer'&&(x.s==='Transfer'||x.jenis!==RF.jenis))return false;
    }
    if(RF.rek!=='Semua'){
      const targetRek=RF.rek.toLowerCase();
      if(x.s==='Transfer'){
        const matchDari=String(x.dari||'').toLowerCase()===targetRek;
        const matchKe=String(x.ke||'').toLowerCase()===targetRek;
        if(!matchDari&&!matchKe)return false;
      }else{
        if(String(x.rekening||'').toLowerCase()!==targetRek)return false;
      }
    }
    if(RF.cats.length){
      const label=x.s==='Transfer'?'Transfer':(x.kategori||'Tanpa Kategori');
      if(!RF.cats.includes(label))return false;
    }
    if(q){
      const hay=[x.kategori,x.sub,x.rekening,x.dari,x.ke,x.inputter,x.catatan,String(x.jumlah)].join(' ').toLowerCase();
      if(!hay.includes(q))return false;
    }
    return true;
  });
}

function renderCatChips(){
  const bar=$('#catBar');if(!bar)return;
  const set=new Set(rwCache.map(x=>x.s==='Transfer'?'Transfer':(x.kategori||'Tanpa Kategori')));
  const allCats=[...set];
  if(!allCats.length){bar.innerHTML='';return}
  bar.innerHTML=`<span class="cat-bar-lbl">Kategori (multi-pilih):</span>`+
    allCats.map(c=>{
      const on=RF.cats.includes(c);
      return `<button type="button" class="cat-chip ${on?'on':''}" data-cat="${esc(c)}">${on?'✓ ':''}${esc(c)}</button>`;
    }).join('')+
    (RF.cats.length?`<button type="button" class="cat-clr" id="catClr">Reset (${RF.cats.length})</button>`:'');
  bar.querySelectorAll('.cat-chip').forEach(btn=>{
    btn.onclick=()=>{
      const val=btn.dataset.cat;
      RF.cats=RF.cats.includes(val)?RF.cats.filter(v=>v!==val):[...RF.cats,val];
      renderCatChips();renderRwList();
    };
  });
  const clr=$('#catClr');
  if(clr)clr.onclick=()=>{RF.cats=[];renderCatChips();renderRwList()};
}

function renderTopCategoryChart(list){
  const box=$('#rwTopCatChart');if(!box)return;
  if(!list.length){
    box.innerHTML='<div class="card"><h3>Total per Kategori</h3><p class="mu">Tidak ada data transaksi pada filter saat ini.</p></div>';
    return;
  }

  const summary=summarizeByCategory(list);
  const maxVal=Math.max(1,...summary.map(s=>Math.max(s.keluar,s.masuk)));
  const W=Math.max(summary.length*64,360);
  const H=185,baseY=148,plotH=108;
  const gw=(W-24)/summary.length;
  const bw=Math.min(22,Math.max(8,gw*0.34));

  const rekInfo=RF.rek==='Semua'?'Semua Rekening':`Rekening: ${RF.rek}`;
  const jenisInfo=RF.jenis==='Semua'?'Masuk & Keluar':`Jenis: ${RF.jenis}`;

  const svg=`<svg class="cf-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Total per kategori">
    <line x1="12" y1="${baseY}" x2="${W-12}" y2="${baseY}" stroke="var(--bd)"/>
    <line x1="12" y1="${baseY-plotH}" x2="${W-12}" y2="${baseY-plotH}" stroke="var(--bd)" stroke-dasharray="3 3" opacity=".55"/>
    <text x="12" y="14" font-size="11" fill="var(--mu)">Maks: Rp ${fm(maxVal)}</text>
    ${summary.map((item,i)=>{
      const cx=12+i*gw+gw/2;
      const hK=(item.keluar/maxVal)*plotH;
      const hM=(item.masuk/maxVal)*plotH;
      const yK=baseY-hK;
      const yM=baseY-hM;
      const lbl=item.kategori.length>10?item.kategori.slice(0,9)+'…':item.kategori;
      return`<g class="svg-tip" data-tip="${esc(item.kategori)}: Keluar Rp ${fm(item.keluar)} · Masuk Rp ${fm(item.masuk)}">
        <rect x="${(cx-bw-1.5).toFixed(1)}" y="${yK.toFixed(1)}" width="${bw.toFixed(1)}" height="${hK.toFixed(1)}" rx="3" fill="var(--out)"/>
        ${item.keluar>0?`<text x="${(cx-bw/2-1.5).toFixed(1)}" y="${Math.max(25,yK-4).toFixed(1)}" font-size="9.5" font-weight="700" text-anchor="middle" fill="var(--out)">${jtShort(item.keluar)}</text>`:''}
        <rect x="${(cx+1.5).toFixed(1)}" y="${yM.toFixed(1)}" width="${bw.toFixed(1)}" height="${hM.toFixed(1)}" rx="3" fill="var(--inc)"/>
        ${item.masuk>0?`<text x="${(cx+bw/2+1.5).toFixed(1)}" y="${Math.max(25,yM-4).toFixed(1)}" font-size="9.5" font-weight="700" text-anchor="middle" fill="var(--inc)">${jtShort(item.masuk)}</text>`:''}
        <text x="${cx.toFixed(1)}" y="${baseY+17}" font-size="10.5" font-weight="600" text-anchor="middle" fill="var(--mu)">${esc(lbl)}</text>
      </g>`;
    }).join('')}
  </svg>`;

  box.innerHTML=`<div class="card">
    <h3>
      <span>Total per Kategori (${esc(rekInfo)} · ${esc(jenisInfo)})</span>
      <small>${summary.length} kategori</small>
    </h3>
    <div class="cf-wrap">${svg}</div>
    <small style="display:block;margin-top:6px"><span style="color:var(--out)">&#9632;</span> Total Keluar &nbsp;&nbsp;<span style="color:var(--inc)">&#9632;</span> Total Masuk</small>
    <div style="margin-top:12px">
      ${summary.map(s=>`<div class="cat-tot-row">
        <span style="font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(s.kategori)} <small>(${s.count}x)</small></span>
        <span class="num" style="white-space:nowrap;flex:none">
          ${s.keluar>0?`<strong class="out">-Rp ${fm(s.keluar)}</strong>`:''}
          ${s.keluar>0&&s.masuk>0?' · ':''}
          ${s.masuk>0?`<strong class="inc">+Rp ${fm(s.masuk)}</strong>`:''}
        </span>
      </div>`).join('')}
    </div>
  </div>`;
}

function buildTimeSeriesForCat(catItems){
  if(P.mode==='bulan'){
    const [yr,mo]=P.bulan.split('-').map(Number);
    const daysInMonth=new Date(yr,mo,0).getDate();
    const map={};
    catItems.forEach(x=>{
      const d=Number((x.tanggal||'').slice(8,10));
      if(d>=1&&d<=daysInMonth)map[d]=(map[d]||0)+Number(x.jumlah||0);
    });
    const out=[];
    for(let d=1;d<=daysInMonth;d++){
      out.push({key:String(d),label:String(d),tip:`Tgl ${d} ${BL[(mo-1)||0]} ${yr}`,val:map[d]||0});
    }
    return {gran:'Harian (per hari di bulan terpilih)',points:out};
  }
  if(P.mode==='tahun'){
    const yr=P.tahun||td().slice(0,4);
    const map={};
    catItems.forEach(x=>{
      const m=Number((x.tanggal||'').slice(5,7));
      if(m>=1&&m<=12)map[m]=(map[m]||0)+Number(x.jumlah||0);
    });
    const out=[];
    for(let m=1;m<=12;m++){
      out.push({key:String(m),label:BL[m-1],tip:`${BL[m-1]} ${yr}`,val:map[m]||0});
    }
    return {gran:'Bulanan (per bulan di tahun terpilih)',points:out};
  }
  const map={};
  catItems.forEach(x=>{
    const key=P.mode==='rentang'?(x.tanggal||''):(x.tanggal||'').slice(0,4);
    if(key)map[key]=(map[key]||0)+Number(x.jumlah||0);
  });
  const keys=Object.keys(map).sort();
  return {
    gran:P.mode==='rentang'?'Per tanggal dalam rentang terpilih':'Tahunan (per tahun)',
    points:keys.map(k=>({key:k,label:P.mode==='rentang'?k.slice(5):k,tip:k,val:map[k]||0}))
  };
}

function singleCatBarSvg(points,col,catName){
  if(!points.length)return'<p class="mu">Tidak ada titik waktu pada periode ini.</p>';
  const n=points.length;
  const W=620;
  const H=215,baseY=178,plotH=132;
  const maxVal=Math.max(1,...points.map(p=>p.val));
  const padX=12;
  const gw=(W-padX*2)/n;
  const bw=Math.min(32,Math.max(6,gw*0.64));
  const isDaily=n>20;
  const lblStep=isDaily?5:1;

  return`<div class="cat-chart-fit">
    <svg class="cat-chart-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="Grafik ${esc(catName)}">
      <line x1="${padX}" y1="${baseY}" x2="${W-padX}" y2="${baseY}" stroke="var(--bd)"/>
      <line x1="${padX}" y1="${baseY-plotH}" x2="${W-padX}" y2="${baseY-plotH}" stroke="var(--bd)" stroke-dasharray="3 3" opacity=".55"/>
      <text x="${padX}" y="14" font-size="11.5" font-weight="600" fill="var(--mu)">Tertinggi: Rp ${fm(maxVal)}</text>
      ${points.map((pt,i)=>{
        const cx=padX+i*gw+gw/2;
        const bh=(pt.val/maxVal)*plotH;
        const by=baseY-bh;
        const valText=pt.val>0?(isDaily?jtShort(pt.val):jt(pt.val)):'';
        const showAxisLbl=!isDaily||(i===0)||((i+1)%lblStep===0)||(i===n-1);
        return`<g class="svg-tip" data-tip="${esc(catName)} · ${esc(pt.tip)}: Rp ${fm(pt.val)}">
          <rect x="${(cx-bw/2).toFixed(1)}" y="${by.toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" rx="2.5" fill="${col}" opacity="${pt.val>0?'1':'.22'}"/>
          ${valText?`<text x="${cx.toFixed(1)}" y="${Math.max(26,by-4).toFixed(1)}" font-size="${isDaily?'8.5':'10.5'}" font-weight="700" text-anchor="middle" fill="var(--tx)">${esc(valText)}</text>`:''}
          ${showAxisLbl?`<text x="${cx.toFixed(1)}" y="198" font-size="${isDaily?'10.5':'11.5'}" font-weight="600" text-anchor="middle" fill="var(--mu)">${esc(pt.label)}</text>`:''}
        </g>`;
      }).join('')}
    </svg>
  </div>`;
}

function renderRwCharts(list){
  const box=$('#rwCharts');if(!box)return;
  if(!list.length){
    box.innerHTML='<div class="card"><h3>Grafik per Kategori</h3><p class="mu">Tidak ada data riwayat untuk digambarkan pada filter saat ini.</p></div>';
    return;
  }

  const byCat=new Map();
  list.forEach(x=>{
    const c=x.s==='Transfer'?'Transfer':(x.kategori||'Tanpa Kategori');
    if(!byCat.has(c))byCat.set(c,[]);
    byCat.get(c).push(x);
  });

  const orderedCats=[...byCat.keys()];
  box.innerHTML=orderedCats.map((cat,idx)=>{
    const items=byCat.get(cat);
    const total=items.reduce((s,x)=>s+Number(x.jumlah||0),0);
    const col=CAT_PAL[idx%CAT_PAL.length];
    const {gran,points}=buildTimeSeriesForCat(items);
    return`<div class="cat-chart-card">
      <div class="ln" style="margin-bottom:4px">
        <span style="display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">
          <span style="width:12px;height:12px;border-radius:3px;background:${col};display:inline-block;flex:none"></span>
          ${esc(cat)}
        </span>
        <b class="num" style="font-size:14px;color:${col};flex:none">Total: Rp ${fm(total)}</b>
      </div>
      <small style="display:block;margin-bottom:10px">${esc(gran)} · ${items.length} transaksi</small>
      ${singleCatBarSvg(points,col,cat)}
    </div>`;
  }).join('');
}

function openEditModal(item){
  if(!item)return;
  const isTrf=item.s==='Transfer';
  if(isTrf){
    $('#editModalBody').innerHTML=`
      <div class="fld mb"><label>Tanggal</label><input type="date" id="edTgl" value="${esc(item.tanggal)}"></div>
      <div class="fld mb"><label>Dari Rekening</label><select id="edDari">${opt(D.rekening.map(r=>r.nama),item.dari)}</select></div>
      <div class="fld mb"><label>Ke Rekening</label><select id="edKe">${opt(D.rekening.map(r=>r.nama),item.ke)}</select></div>
      <div class="fld mb"><label>Nominal</label><input type="text" inputmode="numeric" id="edJml" value="${fm(item.jumlah)}"></div>
      <div class="fld mb"><label>Catatan</label><input id="edCat" value="${esc(item.catatan||'')}"></div>
      <div class="act"><button type="button" class="bt" style="width:100%" id="edSaveTf">Simpan Perubahan Transfer</button></div>`;
    $('#edJml').oninput=e=>{const v=parseNum(e.target.value);e.target.value=v?fm(v):''};
    $('#edSaveTf').onclick=async()=>{
      const jumlah=parseNum($('#edJml').value);
      const dari=$('#edDari').value, ke=$('#edKe').value;
      if(dari===ke)return toast('Rekening asal dan tujuan harus berbeda');
      if(!(jumlah>0))return toast('Nominal harus lebih dari 0');
      await runAction({msg:'Menyimpan perubahan transfer...',btn:$('#edSaveTf'),btnLabel:'Menyimpan...'},async()=>{
        const res=await post({
          action:'editTransfer',id:item.id,tanggal:$('#edTgl').value,
          dari,ke,jumlah,catatan:$('#edCat').value.trim()
        });
        if(res.error)return toast(res.error);
        upd(res);$('#editModal').classList.remove('show');riwayat();toast('Transfer berhasil diperbarui');
      });
    };
  }else{
    const jList=['Keluar','Masuk'];
    const curJenis=jList.includes(item.jenis)?item.jenis:'Keluar';
    const kList=cats(curJenis);
    const curKat=kList.includes(item.kategori)?item.kategori:(kList[0]||'');
    const sList=subs(curJenis,curKat);
    const curSub=sList.includes(item.sub)?item.sub:(sList[0]||'');
    $('#editModalBody').innerHTML=`
      <div class="fld mb"><label>Jenis</label><select id="edJenis">${opt(jList,curJenis)}</select></div>
      <div class="fld mb"><label>Tanggal</label><input type="date" id="edTgl" value="${esc(item.tanggal)}"></div>
      <div class="fld mb"><label>Rekening</label><select id="edRek">${opt(D.rekening.map(r=>r.nama),item.rekening)}</select></div>
      <div class="fld mb"><label>Kategori</label><select id="edKat">${opt(kList,curKat)}</select></div>
      <div class="fld mb"><label>Sub-Kategori</label><select id="edSub">${opt(sList,curSub)}</select></div>
      <div class="fld mb"><label>Nominal</label><input type="text" inputmode="numeric" id="edJml" value="${fm(item.jumlah)}"></div>
      <div class="fld mb"><label>Catatan</label><input id="edCat" value="${esc(item.catatan||'')}"></div>
      <div class="act"><button type="button" class="bt" style="width:100%" id="edSaveTrx">Simpan Perubahan Transaksi</button></div>`;
    $('#edJml').oninput=e=>{const v=parseNum(e.target.value);e.target.value=v?fm(v):''};
    $('#edJenis').onchange=()=>{
      const j=$('#edJenis').value;
      const kl=cats(j);
      $('#edKat').innerHTML=opt(kl,kl[0]);
      const sl=subs(j,kl[0]);
      $('#edSub').innerHTML=opt(sl,sl[0]);
    };
    $('#edKat').onchange=()=>{
      const j=$('#edJenis').value, k=$('#edKat').value;
      const sl=subs(j,k);
      $('#edSub').innerHTML=opt(sl,sl[0]);
    };
    $('#edSaveTrx').onclick=async()=>{
      const jumlah=parseNum($('#edJml').value);
      const kat=$('#edKat').value, cat=$('#edCat').value.trim();
      if(!(jumlah>0))return toast('Nominal harus lebih dari 0');
      if(kat==='Lainnya'&&!cat)return toast('Catatan wajib untuk kategori Lainnya');
      await runAction({msg:'Menyimpan perubahan transaksi...',btn:$('#edSaveTrx'),btnLabel:'Menyimpan...'},async()=>{
        const res=await post({
          action:'editTrx',id:item.id,tanggal:$('#edTgl').value,
          jenis:$('#edJenis').value,rekening:$('#edRek').value,
          kategori:kat,sub:$('#edSub').value,jumlah,catatan:cat
        });
        if(res.error)return toast(res.error);
        upd(res);$('#editModal').classList.remove('show');riwayat();toast('Transaksi berhasil diperbarui');
      });
    };
  }
  $('#editModal').classList.add('show');
}

function renderRwList(){
  const list=getFilteredRw();
  renderTopCategoryChart(list);
  let last='';
  $('#rwList').innerHTML=list.length?list.map(x=>{
    const h=x.tanggal!==last?`<div class="dh">${x.tanggal.split('-').reverse().join('/')}</div>`:'';
    last=x.tanggal;
    const whoCls=x.inputter==='Suami'?'bw-suami':x.inputter==='Istri'?'bw-istri':'';
    const btns=`<button type="button" class="act-ico edit" title="Edit" aria-label="Edit" data-ed="${esc(x.s)}|${esc(x.id)}">${ICO_EDIT}</button>
      <button type="button" class="act-ico del" title="Hapus" aria-label="Hapus" data-s="${esc(x.s)}" data-id="${esc(x.id)}">${ICO_DEL}</button>`;
    if(x.s==='Transfer'){
      return h+`<div class="it">
        <div class="d" style="background:var(--tr)"></div>
        <div class="it-main">
          <div class="it-title">Transfer ${esc(x.dari)} &rarr; ${esc(x.ke)}</div>
          <small><span class="badge-who ${whoCls}">${esc(x.inputter)}</span>${x.catatan?' · '+esc(x.catatan):''}</small>
        </div>
        <div class="it-amt">
          <b class="tr num">Rp ${jt(x.jumlah)}</b>
          ${btns}
        </div>
      </div>`;
    }
    return h+`<div class="it">
      <div class="d" style="background:${rc(x.rekening)}"></div>
      <div class="it-main">
        <div class="it-title">${esc(x.kategori)} · ${esc(x.sub)}</div>
        <small>${esc(x.rekening)} · <span class="badge-who ${whoCls}">${esc(x.inputter)}</span>${x.catatan?' · '+esc(x.catatan):''}</small>
      </div>
      <div class="it-amt">
        <b class="${x.jenis==='Masuk'?'inc':'out'} num">${x.jenis==='Masuk'?'+':'-'}Rp ${jt(x.jumlah)}</b>
        ${btns}
      </div>
    </div>`;
  }).join(''):'<p class="mu">Tidak ada transaksi yang cocok dengan filter.</p>';
  renderRwCharts(list);
}

function applyRwData(r){
  const merged=[...r.transaksi.map(x=>({...x,s:'Transaksi'})),...r.transfer.map(x=>({...x,s:'Transfer'}))];
  rwCache=filterByPeriodList(merged).sort((p,q)=>p.tanggal<q.tanggal?1:-1).slice(0,300);
  const avail=new Set(rwCache.map(x=>x.s==='Transfer'?'Transfer':(x.kategori||'Tanpa Kategori')));
  RF.cats=RF.cats.filter(c=>avail.has(c));
  renderCatChips();
  renderRwList();
}

async function riwayat(){
  const rekOpts=['Semua',...D.rekening.map(r=>r.nama)];
  M.innerHTML=perBar(`
    <select id="rfRek" aria-label="Filter Rekening">
      ${rekOpts.map(rk=>`<option value="${esc(rk)}"${RF.rek===rk?' selected':''}>${rk==='Semua'?'Semua Rekening':esc(rk)}</option>`).join('')}
    </select>
    <select id="rfJenis" aria-label="Filter Jenis">
      <option value="Semua"${RF.jenis==='Semua'?' selected':''}>Semua Jenis</option>
      <option value="Keluar"${RF.jenis==='Keluar'?' selected':''}>Keluar</option>
      <option value="Masuk"${RF.jenis==='Masuk'?' selected':''}>Masuk</option>
      <option value="Transfer"${RF.jenis==='Transfer'?' selected':''}>Transfer</option>
    </select>
    <input id="rfSearch" placeholder="Cari kategori, catatan, nominal..." value="${esc(RF.q)}" style="flex:1;min-width:160px">
  `)+'<div id="rwTopCatChart" class="rw-top-chart"><div class="card"><p class="mu">Menyiapkan chart total per kategori...</p></div></div>'+
  '<div id="catBar" class="cat-bar"></div>'+
  `<div class="jump-bar">
    <button type="button" class="jump-btn on" data-jump="secList">📋 Daftar Transaksi</button>
    <button type="button" class="jump-btn" data-jump="secCharts">📊 Grafik Kategori</button>
  </div>`+
  '<div class="rw-layout"><div class="rw-col" id="secList"><div class="card" id="rwList"><p class="mu">Memuat riwayat...</p></div></div><div class="rw-col" id="secCharts"><div class="rw-charts-stack" id="rwCharts"><div class="card"><p class="mu">Menyiapkan grafik per kategori...</p></div></div></div></div>';
  bindPer();
  $('#rfRek').onchange=e=>{RF.rek=e.target.value;renderRwList()};
  $('#rfJenis').onchange=e=>{RF.jenis=e.target.value;renderRwList()};
  $('#rfSearch').oninput=e=>{RF.q=e.target.value;renderRwList()};

  M.querySelectorAll('[data-jump]').forEach(btn=>{
    btn.onclick=()=>{
      M.querySelectorAll('[data-jump]').forEach(x=>x.classList.remove('on'));
      btn.classList.add('on');
      const target=document.getElementById(btn.dataset.jump);
      if(target)target.scrollIntoView({behavior:'smooth',block:'start'});
    };
  });

  const apiMode=P.mode==='rentang'?'semua':P.mode;
  const key=`${apiMode}|${P.bulan}|${P.tahun}`;
  if(CACHE.rw[key])return applyRwData(CACHE.rw[key]);

  const q=apiMode==='bulan'?'&bulan='+P.bulan:apiMode==='tahun'?'&tahun='+P.tahun:'';
  let r;
  try{r=await get('action=riwayat'+q)}catch(e){$('#rwList').innerHTML='<p class="out">Gagal memuat riwayat</p>';return}
  if(r.error){$('#rwList').innerHTML='<p class="out">'+esc(r.error)+'</p>';return}
  CACHE.rw[key]=r;
  applyRwData(r);
}

const parseNum=v=>+String(v??'').replace(/\D/g,'')||0;
const parseDec=v=>parseFloat(String(v??'').replace(/,/g,'.').replace(/[^0-9.]/g,''))||0;

function calcBudgetTotal(){
  let sum=0;
  M.querySelectorAll('[data-b]').forEach(el=>{
    if(el.dataset.b!=='Target Tabungan')sum+=parseNum(el.value);
  });
  const out=$('#bdgTotalVal');
  if(out)out.textContent='Rp '+fm(sum);
}

function settings(){
  const kk=[...new Set(D.master.map(m=>m.kategori))];
  const ms=D.master.filter(m=>m.kategori===sc);
  const keluar=ms[0]&&ms[0].jenis==='Keluar';
  const katBudget=cats('Keluar');
  const initTot=katBudget.reduce((s,k)=>s+(Number(D.budget[k])||0),0);

  const aset=D.aset||{hargaEmas:0,total:0,items:[]};
  const edItem=(aset.items||[]).find(x=>x.id===editingAssetId)||null;
  const edTipe=edItem?edItem.tipe:'Emas';

  M.innerHTML=`<div class="g-dash">
    <div class="card">
      <h3>Budget Bulanan per Kategori</h3>
      <div class="bdg-sum">
        <span>Total Alokasi Pengeluaran / Bulan</span>
        <b class="num" id="bdgTotalVal">Rp ${fm(initTot)}</b>
      </div>
      <small>Kosongkan kolom jika kategori tidak memakai batas budget. (Target Tabungan tidak dihitung dalam total pengeluaran).</small>
      ${katBudget.concat(['Target Tabungan']).map(k=>{
        const val=Number(D.budget[k])||0;
        return`<div class="ln" style="margin-top:10px">
          <span style="flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(k)}</span>
          <div class="nom-box" style="width:158px;flex:none">
            <span class="nom-prefix" style="font-size:13px;left:10px">Rp</span>
            <input type="text" inputmode="numeric" data-b="${esc(k)}" value="${val?fm(val):''}" placeholder="0" style="width:100%;padding:8px 10px 8px 32px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums">
          </div>
        </div>`;
      }).join('')}
      <div class="act"><button type="button" class="bt" style="width:100%" data-a="sb">Simpan Budget</button></div>
    </div>

    <div class="card">
      <h3>Kelola Sub-Kategori</h3>
      <select id="sck" style="width:100%;margin-bottom:10px">${opt(kk,sc)}</select>
      ${ms.map(m=>`<div class="ln" style="padding:8px 0;border-bottom:1px solid var(--bd);${m.status==='Sembunyi'?'opacity:.5':''}">
        <span style="flex:1;font-weight:500">${esc(m.sub)}</span>
        ${keluar?`<select data-kel="${esc(m.sub)}">${opt(['Kebutuhan','Keinginan','Lainnya'],m.kelompok)}</select>`:''}
        <button type="button" class="bt2" style="padding:6px 10px;font-size:12px" data-hs="${esc(m.sub)}" data-st="${m.status==='Sembunyi'?'Aktif':'Sembunyi'}">${m.status==='Sembunyi'?'Aktifkan':'Sembunyikan'}</button>
      </div>`).join('')}

      <h3 style="margin-top:18px">Tambah Sub-Kategori Baru</h3>
      <div class="ln">
        <input id="nsn" placeholder="Nama sub-kategori" maxlength="40" style="flex:1">
        ${keluar?`<select id="nsk"><option>Kebutuhan</option><option>Keinginan</option></select>`:''}
      </div>
      <div class="act"><button type="button" class="bt" style="width:100%" data-a="as">Tambah Sub-Kategori</button></div>
    </div>

    <div class="card">
      <h3>Harga Emas & Kelola Saldo Aset</h3>
      <div class="fld mb">
        <label>Update Harga Emas per Gram (Rp)</label>
        <div class="ln">
          <div class="nom-box" style="flex:1">
            <span class="nom-prefix" style="font-size:13px;left:10px">Rp</span>
            <input type="text" inputmode="numeric" id="goldPriceInp" value="${aset.hargaEmas?fm(aset.hargaEmas):''}" placeholder="0" style="width:100%;padding:8px 10px 8px 32px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums">
          </div>
          <button type="button" class="bt bt-sm" style="padding:9px 12px" id="btnSaveGold">Update</button>
        </div>
        <small>Mengubah harga emas otomatis memperbarui valuasi seluruh aset emas berbasis gram.</small>
      </div>

      <div style="border-top:1px dashed var(--bd);padding-top:12px;margin-top:12px">
        <strong style="display:block;margin-bottom:8px;font-size:13.5px">${edItem?'Edit Item Aset':'Tambah Aset Baru (Emas, Tanah, Mobil, Motor, dll.)'}</strong>
        <div class="fld mb">
          <label>Tipe Aset</label>
          <select id="astTipe">${opt(['Emas','Tanah','Kendaraan','Lainnya'],edTipe)}</select>
        </div>
        <div class="fld mb">
          <label>Nama Aset</label>
          <input id="astNama" placeholder="Misal: Antam 5g, Tanah Kavling, Mobil Avanza, Motor Vario" value="${esc(edItem?edItem.nama:'')}">
        </div>
        <div class="fld mb" id="astGramWrap" style="${edTipe==='Emas'?'':'display:none'}">
          <label>Berat Emas (gram)</label>
          <input type="text" inputmode="decimal" id="astGram" placeholder="Misal: 5 atau 2.5" value="${esc(edItem&&edItem.gram!=null?edItem.gram:'')}">
        </div>
        <div class="fld mb" id="astNilaiWrap" style="${edTipe==='Emas'?'display:none':''}">
          <label>Nilai Aset (Rp)</label>
          <div class="nom-box">
            <span class="nom-prefix" style="font-size:13px;left:10px">Rp</span>
            <input type="text" inputmode="numeric" id="astNilai" placeholder="0" value="${edItem&&edItem.mode!=='Gram'?fm(edItem.nilai):''}" style="width:100%;padding:8px 10px 8px 32px;text-align:right;font-weight:700;font-variant-numeric:tabular-nums">
          </div>
        </div>
        <div class="fld mb">
          <label>Catatan (Opsional)</label>
          <input id="astCat" placeholder="Tahun, lokasi, surat/sertifikat, dll." value="${esc(edItem?edItem.catatan:'')}">
        </div>
        <div class="act" style="margin-top:8px">
          <button type="button" class="bt" style="flex:1" id="btnSaveAsset">${edItem?'Simpan Perubahan':'+ Simpan Aset'}</button>
          ${edItem?'<button type="button" class="bt2" id="btnCancelAsset">Batal</button>':''}
        </div>
      </div>

      <div style="border-top:1px solid var(--bd);margin-top:16px;padding-top:10px">
        <div class="ln" style="margin-bottom:6px">
          <strong style="font-size:13px">Daftar Aset Terinput (${(aset.items||[]).length})</strong>
          <b class="num" style="font-size:13px;color:var(--aset)">Rp ${fm(aset.total)}</b>
        </div>
        ${(aset.items||[]).length?(aset.items||[]).map(it=>`<div class="aset-item">
          <div style="min-width:0">
            <div><span class="aset-badge">${esc(it.tipe||'Aset')}</span> <strong>${esc(it.nama)}</strong></div>
            <small>${it.mode==='Gram'?`${esc(it.gram)} gr · `:''}Rp ${fm(it.nilai)}${it.catatan?' · '+esc(it.catatan):''}</small>
          </div>
          <div style="display:flex;gap:4px;flex:none">
            <button type="button" class="act-ico edit" title="Edit Aset" aria-label="Edit Aset" data-edit-aset="${esc(it.id)}">${ICO_EDIT}</button>
            <button type="button" class="act-ico del" title="Hapus Aset" aria-label="Hapus Aset" data-del-aset="${esc(it.id)}">${ICO_DEL}</button>
          </div>
        </div>`).join(''):'<small>Belum ada item aset tersimpan.</small>'}
      </div>
    </div>
  </div>`;

  $('#goldPriceInp').oninput=e=>{const n=parseNum(e.target.value);e.target.value=n?fm(n):''};
  const astValEl=$('#astNilai');
  if(astValEl)astValEl.oninput=e=>{const n=parseNum(e.target.value);e.target.value=n?fm(n):''};

  $('#astTipe').onchange=e=>{
    const isGold=e.target.value==='Emas';
    $('#astGramWrap').style.display=isGold?'':'none';
    $('#astNilaiWrap').style.display=isGold?'none':'';
  };

  $('#btnSaveGold').onclick=async()=>{
    const harga=parseNum($('#goldPriceInp').value);
    await runAction({msg:'Memperbarui harga emas...',btn:$('#btnSaveGold'),btnLabel:'Updating...'},async()=>{
      const res=await post({action:'saveGoldPrice',hargaEmas:harga});
      if(res.error)return toast(res.error);
      upd(res);settings();toast('Harga emas per gram diperbarui');
    });
  };

  $('#btnSaveAsset').onclick=async()=>{
    const tipe=$('#astTipe').value;
    const nama=$('#astNama').value.trim();
    if(!nama)return toast('Isi nama aset terlebih dahulu');
    const payload={
      action:'saveAsset',
      id:editingAssetId||undefined,
      tipe,
      nama,
      catatan:$('#astCat').value.trim()
    };
    if(tipe==='Emas'){
      payload.mode='Gram';
      payload.gram=parseDec($('#astGram').value);
      if(!(payload.gram>0))return toast('Berat emas (gram) harus lebih dari 0');
    }else{
      payload.mode='Nominal';
      payload.nilai=parseNum($('#astNilai').value);
    }
    await runAction({msg:'Menyimpan data aset...',btn:$('#btnSaveAsset'),btnLabel:'Menyimpan...'},async()=>{
      const res=await post(payload);
      if(res.error)return toast(res.error);
      editingAssetId='';
      upd(res);settings();toast('Data aset tersimpan');
    });
  };

  const cancelBtn=$('#btnCancelAsset');
  if(cancelBtn)cancelBtn.onclick=()=>{editingAssetId='';settings()};
}

M.onclick=async e=>{
  const t=e.target.closest('button')||e.target;
  if(t.dataset.go)return go(t.dataset.go);

  if(t.dataset.editAset){
    editingAssetId=t.dataset.editAset;
    return settings();
  }
  if(t.dataset.delAset){
    if(!confirm('Hapus item aset ini?'))return;
    await runAction({msg:'Menghapus item aset...',btn:t,btnLabel:''},async()=>{
      const res=await post({action:'deleteAsset',id:t.dataset.delAset});
      if(res.error)return toast(res.error);
      if(editingAssetId===t.dataset.delAset)editingAssetId='';
      upd(res);settings();toast('Item aset dihapus');
    });
    return;
  }

  if(t.dataset.ed){
    const [s,id]=t.dataset.ed.split('|');
    const found=rwCache.find(x=>x.s===s&&String(x.id)===String(id));
    return openEditModal(found);
  }

  const blk=t.closest('.blk');
  const i=blk?+blk.dataset.i:-1,r=rows[i];

  if(t.dataset.it){it=t.dataset.it;return inputP()}
  if(t.dataset.j&&r){
    r.jenis=t.dataset.j;r.kat=cats(r.jenis)[0];r.sub=subs(r.jenis,r.kat)[0];
    saveDraft();return inputP();
  }
  if(t.dataset.r!==undefined&&r){r.rek=+t.dataset.r;saveDraft();return inputP()}
  if(t.dataset.td!==undefined){tf.dari=+t.dataset.td;return inputP()}
  if(t.dataset.tk!==undefined){tf.ke=+t.dataset.tk;return inputP()}
  if(t.dataset.f==='jumlah'&&COARSE&&r)return keypad(r.jumlah,v=>{r.jumlah=v;saveDraft();inputP()});
  if(t.id==='tfa'&&COARSE)return keypad(tf.jumlah,v=>{tf.jumlah=v;inputP()});

  if(t.dataset.id){
    if(!confirm('Hapus data transaksi ini secara permanen?'))return;
    await runAction({msg:'Menghapus data...',btn:t,btnLabel:''},async()=>{
      const x=await post({action:'delete',sheet:t.dataset.s,id:t.dataset.id});
      if(x.error)return toast(x.error);
      upd(x);riwayat();toast('Data berhasil dihapus');
    });
    return;
  }
  if(t.dataset.hs){
    await runAction({msg:'Memperbarui status sub-kategori...',btn:t,btnLabel:'Proses...'},async()=>{
      const x=await post({action:'setSub',kategori:sc,sub:t.dataset.hs,status:t.dataset.st});
      if(x.error)return toast(x.error);
      upd(x);settings();toast('Status sub-kategori diperbarui');
    });
    return;
  }

  const a=t.dataset.a;if(!a)return;
  if(a==='add'){
    newRow(rows[rows.length-1]);inputP();
    setTimeout(()=>scrollTo({top:document.body.scrollHeight,behavior:'smooth'}),40);
  }else if(a==='del'){
    rows.splice(i,1);if(!rows.length)newRow();saveDraft();inputP();
  }else if(a==='dup'){
    rows.splice(i+1,0,{...r,cat:''});saveDraft();inputP();
  }else if(a==='save')saveAll(t);
  else if(a==='swap'){[tf.dari,tf.ke]=[tf.ke,tf.dari];inputP()}
  else if(a==='tfs')sendTf(t);
  else if(a==='sb'){
    const b={};
    M.querySelectorAll('[data-b]').forEach(x=>{
      const raw=x.value.replace(/\D/g,'');
      b[x.dataset.b]=raw===''?'':Number(raw);
    });
    await runAction({msg:'Menyimpan budget bulanan...',btn:t,btnLabel:'Menyimpan...'},async()=>{
      const x=await post({action:'saveBudget',budget:b});
      if(x.error)return toast(x.error);upd(x);toast('Budget bulanan tersimpan');
    });
  }else if(a==='as'){
    const n=$('#nsn').value.trim();if(!n)return toast('Isi nama sub-kategori');
    await runAction({msg:'Menambahkan sub-kategori...',btn:t,btnLabel:'Menambahkan...'},async()=>{
      const x=await post({action:'addSub',kategori:sc,sub:n,kelompok:$('#nsk')?$('#nsk').value:''});
      if(x.error)return toast(x.error);upd(x);settings();toast('Sub-kategori ditambahkan');
    });
  }
};

M.onchange=async e=>{
  const t=e.target,f=t.dataset.f,blk=t.closest('.blk'),r=blk?rows[+blk.dataset.i]:null;
  if(t.id==='sck'){sc=t.value;return settings()}
  if(t.dataset.kel){
    await runAction({msg:'Mengubah kelompok kategori...'},async()=>{
      const x=await post({action:'setSub',kategori:sc,sub:t.dataset.kel,kelompok:t.value});
      if(x.error)toast(x.error);else{upd(x);toast('Kelompok kategori diubah')}
    });
    return;
  }
  if(!f||!r)return;
  if(f==='jumlah'){
    r.jumlah=+t.value.replace(/\D/g,'')||0;
    saveDraft();
    return;
  }
  r[f]=t.value;
  if(f==='kat'){r.sub=subs(r.jenis,r.kat)[0];saveDraft();inputP()}
  else saveDraft();
};

M.oninput=e=>{
  const t=e.target,f=t.dataset.f,blk=t.closest('.blk'),r=blk?rows[+blk.dataset.i]:null;
  if(t.dataset.b!==undefined){
    const num=parseNum(t.value);
    t.value=num?fm(num):'';
    return calcBudgetTotal();
  }
  if(f==='cat'&&r){r.cat=t.value;saveDraft()}
  if(f==='jumlah'&&r&&!COARSE){
    r.jumlah=+t.value.replace(/\D/g,'')||0;
    t.value=r.jumlah?fm(r.jumlah):'';
    saveDraft();updateDock();
  }
  if(t.id==='tfa'&&!COARSE){
    tf.jumlah=+t.value.replace(/\D/g,'')||0;
    t.value=tf.jumlah?fm(tf.jumlah):'';
  }
};

document.addEventListener('pointermove',e=>{
  const g=e.target.closest('.svg-tip'),tip=$('#tip');
  if(!g){tip.style.display='none';return}
  tip.textContent=g.dataset.tip;
  tip.style.display='block';
  tip.style.left=Math.min(innerWidth-tip.offsetWidth-12,e.clientX+12)+'px';
  tip.style.top=Math.max(12,e.clientY-34)+'px';
});

init();
</script>
</body>
</html>'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("Saved index.html successfully")