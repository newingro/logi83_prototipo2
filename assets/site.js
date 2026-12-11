/* Logi83, prototipo di fascia intermedia: menu, comparse allo scorrimento, contatori, linea del tempo, mappa, moduli.
   Nessuna libreria. Con prefers-reduced-motion tutto compare subito e senza animazioni. */
(()=>{
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const html=document.documentElement;

/* testata: stato «scorsa» e barra di avanzamento della lettura */
const hd=$('.hd'),ovh=document.body.classList.contains('ovh');
const onScroll=()=>{if(!hd)return;const y=scrollY,max=document.documentElement.scrollHeight-innerHeight;
 hd.classList.toggle('scrolled',ovh?y>innerHeight*.12:y>8);hd.style.setProperty('--sp',max>0?(y/max).toFixed(4):0)};
addEventListener('scroll',onScroll,{passive:true});onScroll();

/* tendine del menu */
const dds=$$('.dd');
const closeDD=(d,focus)=>{d.classList.remove('open');const b=$('.ddb',d);b.setAttribute('aria-expanded','false');if(focus)b.focus()};
const openDD=d=>{dds.forEach(o=>{if(o!==d)closeDD(o)});d.classList.add('open');$('.ddb',d).setAttribute('aria-expanded','true')};
const hover=matchMedia('(hover: hover) and (pointer: fine)');
dds.forEach(d=>{
 const b=$('.ddb',d);let t=0;
 b.addEventListener('click',()=>d.classList.contains('open')?closeDD(d):openDD(d));
 d.addEventListener('mouseenter',()=>{if(!hover.matches)return;clearTimeout(t);openDD(d)});
 d.addEventListener('mouseleave',()=>{if(!hover.matches)return;t=setTimeout(()=>closeDD(d),160)});
 d.addEventListener('focusout',e=>{if(!d.contains(e.relatedTarget))closeDD(d)});
 d.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&d.classList.contains('open')){e.preventDefault();closeDD(d,true)}
  if(e.key==='ArrowDown'&&e.target===b){e.preventDefault();openDD(d);const a=$('.ddp a',d);if(a)a.focus()}
  if((e.key==='ArrowDown'||e.key==='ArrowUp')&&e.target.closest('.ddp')){e.preventDefault();const L=$$('.ddp a',d),i=L.indexOf(e.target);
   const n=L[(i+(e.key==='ArrowDown'?1:-1)+L.length)%L.length];if(n)n.focus()}});
});
document.addEventListener('click',e=>{dds.forEach(d=>{if(!d.contains(e.target))closeDD(d)})});

/* menu a cassetto (telefono e tablet) */
const burg=$('.burg'),drw=$('#drw');
let lastF=null;
const focusables=()=>$$('a[href],button:not([disabled])',drw).filter(el=>el.offsetParent!==null);
function openDrw(){lastF=document.activeElement;drw.hidden=false;html.classList.add('lock');burg.setAttribute('aria-expanded','true');
 requestAnimationFrame(()=>requestAnimationFrame(()=>{drw.classList.add('on');$('.drx',drw).focus()}))}
function closeDrw(refocus=true){if(!drw.classList.contains('on'))return;drw.classList.remove('on');html.classList.remove('lock');burg.setAttribute('aria-expanded','false');
 setTimeout(()=>{if(!drw.classList.contains('on'))drw.hidden=true},RM?0:720);if(refocus&&lastF)lastF.focus()}
if(burg&&drw){
 burg.addEventListener('click',openDrw);
 $('.drx',drw).addEventListener('click',()=>closeDrw());
 drw.addEventListener('keydown',e=>{
  if(e.key==='Escape'){e.preventDefault();closeDrw()}
  if(e.key==='Tab'){const f=focusables(),a=f[0],z=f[f.length-1];
   if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
 drw.addEventListener('click',e=>{if(e.target.closest('a[href]'))closeDrw(false)});
 addEventListener('resize',()=>{if(innerWidth>1060)closeDrw(false)});
}

/* comparse allo scorrimento */
const rv=$$('.rv,.sw:not(h1)');
if(RM||!('IntersectionObserver' in window)){rv.forEach(el=>el.classList.add('in'))}
else{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.12});
 rv.forEach(el=>io.observe(el))}

/* contatori */
const nums=$$('[data-n]');
function count(el){const n=+el.dataset.n;if(RM||!n){el.textContent=n;return}
 const t0=performance.now(),dur=1500;el.textContent='0';
 const step=t=>{const p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);el.textContent=Math.round(n*e);if(p<1)requestAnimationFrame(step)};
 requestAnimationFrame(step)}
if('IntersectionObserver' in window&&!RM){const co=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){count(e.target);co.unobserve(e.target)}}),{threshold:.6});
 nums.forEach(el=>{el.textContent='0';co.observe(el)})}

/* racconto delle quattro fasi: la foto e il testo cambiano con lo scorrimento */
const story=$('.story');
const lit=$('[data-lit]'),litW=lit?$$('span',lit):[];
const hs=$('.hs'),hsp=$('.hsp');
let raf=0;
function frame(){raf=0;const vh=innerHeight;
 if(story){const r=story.getBoundingClientRect(),tot=r.height-vh,p=Math.min(1,Math.max(0,-r.top/Math.max(1,tot))),n=+getComputedStyle(story).getPropertyValue('--n')||4;
  const i=Math.min(n-1,Math.floor(p*n*.999));
  if(story.dataset.i!==String(i)){story.dataset.i=i;$$('[data-i]',story).forEach(el=>el.classList.toggle('on',+el.dataset.i===i))}
  $('.stbar',story).style.setProperty('--sp',p.toFixed(4))}
 if(lit){const r=lit.getBoundingClientRect(),p=RM?1:Math.min(1,Math.max(0,(vh*.85-r.top)/(r.height+vh*.35)));const k=Math.round(p*litW.length);
  litW.forEach((w,j)=>w.classList.toggle('on',j<k))}}
const req=()=>{if(!raf)raf=requestAnimationFrame(frame)};
addEventListener('scroll',req,{passive:true});addEventListener('resize',req);frame();
if(hs&&hsp)hs.addEventListener('scroll',()=>{const m=hs.scrollWidth-hs.clientWidth;hsp.style.setProperty('--hp',m>0?(hs.scrollLeft/m).toFixed(4):0)},{passive:true});

/* mappa: la città sotto il mouse si illumina anche nell'elenco, e viceversa */
$$('.mapw').forEach(w=>{const map=$('.map',w);if(!map)return;
 const hl=(c,on)=>{$$('[data-city="'+c+'"]',w).forEach(el=>el.classList.toggle('hl',on))};
 w.addEventListener('mouseover',e=>{const t=e.target.closest('[data-city]');if(t)hl(t.dataset.city,true)});
 w.addEventListener('mouseout',e=>{const t=e.target.closest('[data-city]');if(t)hl(t.dataset.city,false)})});

/* moduli: un solo passo, convalida in pagina; non inviano dati, mostrano solo la conferma */
const label=f=>{const l=f.id&&$('label[for="'+f.id+'"]');return l?l.childNodes[0].textContent.trim():f.name};
function msg(f){const v=f.value.trim();
 if(f.type==='checkbox')return f.checked?'':'Per inviare serve il consenso al trattamento dei dati.';
 if(f.required&&!v)return f.tagName==='SELECT'?'Scegliete un\'opzione per «'+label(f)+'».':'Compilate il campo «'+label(f)+'».';
 if(v&&f.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))return 'Inserite un indirizzo email valido, ad esempio nome@azienda.it.';
 if(v&&f.type==='tel'&&(v.replace(/\D/g,'').length<6||/[^\d\s+().\/-]/.test(v)))return 'Inserite un numero di telefono valido, ad esempio 0574 123456.';
 return ''}
function show(f,m){const e=$('#'+f.id+'-e');if(!e)return;
 const d=(f.getAttribute('aria-describedby')||'').split(' ').filter(x=>x&&x!==e.id);
 if(m){e.textContent=m;e.hidden=false;f.setAttribute('aria-invalid','true');d.push(e.id)}else{e.textContent='';e.hidden=true;f.removeAttribute('aria-invalid')}
 if(d.length)f.setAttribute('aria-describedby',d.join(' '));else f.removeAttribute('aria-describedby')}
$$('form.form').forEach(fm=>{
 const fields=$$('input,select,textarea',fm);let tried=false;
 fields.forEach(f=>{const ev=f.type==='checkbox'||f.tagName==='SELECT'?'change':'blur';
  f.addEventListener(ev,()=>{if(tried||f.value.trim())show(f,msg(f))});
  f.addEventListener('input',()=>{if(f.getAttribute('aria-invalid')==='true')show(f,msg(f))})});
 fm.addEventListener('submit',e=>{e.preventDefault();tried=true;
  const bad=fields.map(f=>{const m=msg(f);show(f,m);return m?[f,m]:null}).filter(Boolean);
  const sum=$('.esum',fm);
  if(bad.length){sum.innerHTML='<h4>'+(bad.length===1?'C\'è un campo da correggere':'Ci sono '+bad.length+' campi da correggere')+'</h4><ul>'+
   bad.map(([f,m])=>'<li><a href="#'+f.id+'">'+m+'</a></li>').join('')+'</ul>';sum.hidden=false;sum.focus();
   $$('a',sum).forEach(a=>a.addEventListener('click',ev=>{ev.preventDefault();const t=document.getElementById(a.getAttribute('href').slice(1));if(t){t.focus();t.scrollIntoView({block:'center',behavior:RM?'auto':'smooth'})}}));return}
  sum.hidden=true;
  fm.classList.add('done');fm.removeAttribute('novalidate');
  fm.innerHTML='<div class="okm" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 12.5 4 4L18 8.5"/></svg></div><h3 tabindex="-1">'+fm.dataset.okTitle+'</h3><p>'+fm.dataset.okText+'</p><p role="status" class="sr">'+fm.dataset.okTitle+'</p>';
  const h=$('h3',fm);h.focus({preventScroll:true});fm.scrollIntoView({block:'center',behavior:RM?'auto':'smooth'})});
});
/* argomento già scelto dai link (?argomento=corsi) */
const arg=new URLSearchParams(location.search).get('argomento'),sel=$('#ct-argomento');
if(arg&&sel){const o=[...sel.options].find(o=>o.text.toLowerCase().includes(arg.toLowerCase()));if(o)sel.value=o.value||o.text}
})();
