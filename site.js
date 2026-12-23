// Copy link
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{
  const u=b.dataset.copy;let ok=true;
  try{await navigator.clipboard.writeText(u)}catch(e){const t=document.createElement('textarea');t.value=u;t.style.position='fixed';t.style.opacity=0;document.body.append(t);t.select();try{ok=document.execCommand('copy')}catch(_){ok=false}t.remove()}
  const o=b.textContent;b.textContent=ok?'Copied':'Copy failed';setTimeout(()=>b.textContent=o,1800)}));
// The video loads only after the visitor presses play
document.querySelectorAll('[data-yt]').forEach(a=>a.addEventListener('click',e=>{
  if(!/(^|\.)travertinejournal\.com$/.test(location.hostname))return; // elsewhere the link opens YouTube
  e.preventDefault();const f=document.createElement('iframe');
  f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.yt+'?autoplay=1&playsinline=1&rel=0';f.title=a.dataset.title;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;
  f.referrerPolicy='strict-origin-when-cross-origin';const y=scrollY,x=scrollX;let user=false;const mine=()=>{user=true};['wheel','touchstart','keydown','mousedown'].forEach(t=>addEventListener(t,mine,{once:true,passive:true}));
  const hold=()=>{if(!user&&(scrollY!==y||scrollX!==x))scrollTo({left:x,top:y,behavior:'instant'})};addEventListener('scroll',hold,{passive:true});
  setTimeout(()=>removeEventListener('scroll',hold),2500);a.replaceWith(f)}));
// Preview only: the form has no email service yet
document.querySelectorAll('form[data-preview]').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault();f.querySelector('.note').textContent='Sign-up opens when the website goes live.'}));
