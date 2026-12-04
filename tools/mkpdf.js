const { chromium } = require('playwright'); const fs=require('fs');
const NM='/tmp/claude-0/-home-user-mathlockin/c9e03384-e47f-5b46-8b97-b3dfcf7f4194/scratchpad/npm/node_modules/';
const { marked } = require(NM+'marked');
(async () => {
  let md = fs.readFileSync('cheatsheet.md','utf8');
  md = md.replace(/([A-Za-zλμ\)])_\{?([A-Za-z0-9]+)\}?/g, '$1<sub>$2</sub>').replace(/\^\(([^)]+)\)/g, '<sup>$1</sup>').replace(/\^([A-Za-z0-9])/g, '<sup>$1</sup>');
  const html = `<!doctype html><meta charset="utf-8"><style>
  body{font-family:Arial,Helvetica,sans-serif;font-size:10.5px;line-height:1.35;margin:0;color:#111}
  h1{font-size:16px;margin:0 0 4px} h2{font-size:13px;margin:10px 0 4px;padding:2px 6px;background:#1d4ed8;color:#fff;border-radius:3px;break-after:avoid}
  table{border-collapse:collapse;margin:3px 0 6px;break-inside:avoid} td,th{border:1px solid #bbb;padding:2px 5px;vertical-align:top} th{background:#eef2ff}
  p{margin:3px 0} ul,ol{margin:3px 0;padding-left:18px} hr{display:none} code{font-size:10px}
  </style><body>${marked.parse(md)}</body>`;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(html); await p.pdf({ path:'cheatsheet.pdf', format:'A4', margin:{top:'12mm',bottom:'12mm',left:'12mm',right:'12mm'}, printBackground:true });
  await p.screenshot({path:'src/cheat.png', fullPage:false}); await b.close();
})();
