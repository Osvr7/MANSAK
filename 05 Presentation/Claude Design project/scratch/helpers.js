export const G='#C9A46B',CR='#F2EDE4',MU='#A8B2AC',DI='#6E7B74',CA='#131A18',BG='#0B0F0E',RD='#C46A55',AM='#D98E3F',TE='#6FB3A6',LN='rgba(242,237,228,0.12)';
export const SEC=['Introduction','Market Study and Literature','Solution and Architecture','Software Design','Prototype and Demo'];
export const LBL="font-family:'IBM Plex Sans Arabic',sans-serif";
export function hdr(s){
  const bars=SEC.map((n,i)=>`<span style="width:${i===s?96:44}px;height:8px;border-radius:4px;background:${i<s?'rgba(201,164,107,0.45)':i===s?G:'rgba(242,237,228,0.14)'}"></span>`).join('');
  return `<div style="position:absolute;left:110px;right:110px;top:76px;display:flex;justify-content:space-between;align-items:center;${LBL};font-size:24px"><span style="color:${G}">0${s+1} — ${SEC[s]}</span><div style="display:flex;gap:8px;align-items:center">${bars}</div></div>
  <div style="position:absolute;left:110px;right:110px;top:126px;height:1px;background:${LN}"></div>`;
}
export function foot(num,src=''){
  return `<div style="position:absolute;left:110px;right:110px;bottom:34px;display:flex;justify-content:space-between;gap:40px;${LBL};font-size:24px;color:${DI}"><span>${src}</span><span>${num}</span></div>`;
}
export function slide(label,notes,s,num,body,src=''){
  return `<section data-label="${label}" data-speaker-notes="${notes}" style="background:${BG};color:${CR};font-family:'Tajawal',sans-serif;padding:166px 110px 96px;box-sizing:border-box;display:flex;flex-direction:column;overflow:hidden">
${hdr(s)}
${body}
${foot(num,src)}
</section>`;
}
export function h2(txt,d=0.1){return `<h2 data-a="rise" style="margin:0;font-weight:700;font-size:72px;line-height:1.05;letter-spacing:-0.01em;max-width:1600px;text-wrap:balance;animation-delay:${d}s">${txt}</h2>`;}
export const dly=d=>`animation-delay:${d.toFixed(2)}s`;
export function dot(path,dur,delay,size=12,color=CR,extra=''){
  return `<span data-loop="move" style="position:absolute;left:0;top:0;width:${size}px;height:${size}px;border-radius:50%;background:${color};offset-path:path('${path}');offset-rotate:0deg;animation-duration:${dur}s;animation-delay:${delay}s;${extra}"></span>`;
}
export function chip(txt,c=G,fill=false){return `<span style="${LBL};font-size:24px;padding:4px 14px;border-radius:6px;${fill?`background:${c};color:${BG}`:`border:2px solid ${c};color:${c}`};white-space:nowrap">${txt}</span>`;}
export function divider(label,notes,n,name,sub){
  return `<section data-label="${label}" data-speaker-notes="${notes}" style="background:${BG};color:${CR};font-family:'Tajawal',sans-serif;box-sizing:border-box;overflow:hidden">
  <div style="position:absolute;right:-180px;top:90px;width:900px;height:900px;opacity:0.16"><img data-loop="spin" src="assets/mansak-logo.png" alt="" style="width:100%;height:100%;object-fit:contain;animation-duration:90s"></div>
  <div style="position:absolute;left:110px;top:260px;display:flex;flex-direction:column;gap:30px">
    <span data-a="pop" style="font-weight:800;font-size:300px;line-height:0.8;color:${G};transform-origin:left bottom">${n}</span>
    <span data-a="grow" style="width:220px;height:4px;background:${G};${dly(0.3)}"></span>
    <h2 data-a="rise" style="margin:0;font-weight:800;font-size:100px;line-height:1;max-width:1300px;${dly(0.35)}">${name}</h2>
    <p data-a="rise" style="margin:0;font-size:40px;color:${MU};max-width:1200px;${dly(0.5)}">${sub}</p>
  </div>
  <div style="position:absolute;left:110px;bottom:60px;display:flex;gap:10px">${SEC.map((x,i)=>`<span style="width:${i===+n-1?120:60}px;height:8px;border-radius:4px;background:${i===+n-1?G:'rgba(242,237,228,0.14)'}"></span>`).join('')}</div>
  ${foot('').replace('<span></span><span></span>','')}
</section>`;
}
// dots legend: full/half/none
export function dotc(v,size=34,c=G){
  if(v===2) return `<span style="width:${size}px;height:${size}px;border-radius:50%;background:${c}"></span>`;
  if(v===1) return `<span style="width:${size}px;height:${size}px;border-radius:50%;box-sizing:border-box;border:3px solid ${c};background:linear-gradient(90deg,${c} 50%,transparent 50%)"></span>`;
  return `<span style="width:${size}px;height:${size}px;border-radius:50%;box-sizing:border-box;border:3px solid #34403B"></span>`;
}
