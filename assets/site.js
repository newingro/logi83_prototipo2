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

/* Google Ads: da dove arriva la visita (gclid, utm_*, kw) va con l'evento del modulo. Resta per tutta la visita
   (sessionStorage, solo questa scheda) solo con il consenso Marketing; senza, vale solo sulla pagina di arrivo. */
const mkt=()=>!!(window.L83_C&&window.L83_C.m);
const AT=(()=>{let a={};try{if(mkt())a=JSON.parse(sessionStorage.getItem('l83-at')||'{}')}catch(e){}
 const q=new URLSearchParams(location.search),n={};['gclid','gbraid','wbraid','utm_source','utm_medium','utm_campaign','utm_term','utm_content','kw'].forEach(k=>{let v=q.get(k);if(v&&k==='kw')v=v.toLowerCase().replace(/[^a-z0-9-]/g,'');if(v)n[k]=v.slice(0,200)});
 if(Object.keys(n).length)a=Object.assign(n,{landing:location.pathname});return a})();
const keepAT=()=>{try{if(mkt()&&Object.keys(AT).length)sessionStorage.setItem('l83-at',JSON.stringify(AT));else if(!mkt())sessionStorage.removeItem('l83-at')}catch(e){}};
keepAT();document.addEventListener('l83:consent',keepAT);
window.L83_AT=AT;
/* conversioni Google Ads: inserire 'AW-XXXXXXXXX/etichetta' quando l'account le avrà; vuoto = solo eventi in dataLayer */
window.L83_ADS=window.L83_ADS||{lead:'',corso:'',call:''};
const push=o=>{window.dataLayer=window.dataLayer||[];dataLayer.push(Object.assign(o,AT))};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="tel:"]');if(!a)return;
 push({event:'click_to_call',pagina:location.pathname});
 if(L83_ADS.call&&window.gtag)gtag('event','conversion',{send_to:L83_ADS.call})});

/* moduli: un solo passo, convalida in pagina; non inviano dati, mostrano solo la conferma */
const label=f=>{const l=f.id&&$('label[for="'+f.id+'"]');return l?l.childNodes[0].textContent.trim():f.name};
const gval=g=>$$('input:checked',g).map(i=>i.value);
function msg(f){
 if(f.matches('fieldset[data-group]')){const leg=$('legend',f).childNodes[0].textContent.trim();
  return f.dataset.req&&!gval(f).length?(($('input',f)||{}).type==='radio'?'Scegliete una risposta per «':'Scegliete almeno una voce per «')+leg+'».':''}
 const v=f.value.trim();
 if(f.type==='checkbox')return f.checked?'':'Per inviare serve il consenso al trattamento dei dati.';
 if(f.required&&!v)return f.tagName==='SELECT'?'Scegliete un\'opzione per «'+label(f)+'».':'Compilate il campo «'+label(f)+'».';
 if(v&&f.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))return 'Inserite un indirizzo email valido, ad esempio nome@azienda.it.';
 if(v&&f.type==='tel'&&(v.replace(/\D/g,'').length<6||/[^\d\s+().\/-]/.test(v)))return 'Inserite un numero di telefono valido, ad esempio 0574 123456.';
 return ''}
function show(f,m){const e=$('#'+f.id+'-e');if(!e)return;const grp=f.matches('fieldset');
 const d=(f.getAttribute('aria-describedby')||'').split(' ').filter(x=>x&&x!==e.id);
 if(m){e.textContent=m;e.hidden=false;f.setAttribute(grp?'data-invalid':'aria-invalid','true');d.push(e.id)}else{e.textContent='';e.hidden=true;f.removeAttribute(grp?'data-invalid':'aria-invalid')}
 if(grp)return;
 if(d.length)f.setAttribute('aria-describedby',d.join(' '));else f.removeAttribute('aria-describedby')}
/* preset delle landing (data-preset del modulo e varianti ?kw= predefinite): solo valori già presenti tra le opzioni */
function preset(fm){let P={};try{P=JSON.parse(fm.dataset.preset||'{}')}catch(e){}if(window.LP_PRESET)Object.assign(P,window.LP_PRESET);
 Object.entries(P).forEach(([k,v])=>{const sel=fm.querySelector('select[name="'+k+'"]');
  if(sel){const o=[...sel.options].find(o=>o.text===v);if(o)sel.value=o.value||o.text;return}
  const L=Array.isArray(v)?v:[v];$$('input[name="'+k+'"]',fm).forEach(i=>{if(L.includes(i.value))i.checked=true})})}
$$('form.form').forEach(fm=>{
 if(fm.dataset.lp)preset(fm);
 const fields=[...$$('input:not(fieldset input),select,textarea',fm),...$$('fieldset[data-group]',fm)];let tried=false;
 fields.forEach(f=>{const grp=f.matches('fieldset'),ev=grp||f.type==='checkbox'||f.tagName==='SELECT'?'change':'blur';
  f.addEventListener(ev,()=>{if(tried||grp||f.value.trim())show(f,msg(f))});
  if(!grp)f.addEventListener('input',()=>{if(f.getAttribute('aria-invalid')==='true')show(f,msg(f))})});
 fm.addEventListener('submit',e=>{e.preventDefault();tried=true;
  const bad=fields.map(f=>{const m=msg(f);show(f,m);return m?[f,m]:null}).filter(Boolean);
  const sum=$('.esum',fm);
  if(bad.length){sum.innerHTML='<h4>'+(bad.length===1?'C\'è un campo da correggere':'Ci sono '+bad.length+' campi da correggere')+'</h4><ul>'+
   bad.map(([f,m])=>'<li><a href="#'+f.id+'"></a></li>').join('')+'</ul>';$$('a',sum).forEach((a,i)=>a.textContent=bad[i][1]);sum.hidden=false;sum.focus();
   $$('a',sum).forEach(a=>a.addEventListener('click',ev=>{ev.preventDefault();let t=document.getElementById(a.getAttribute('href').slice(1));if(t&&t.matches('fieldset'))t=$('input',t);if(t){t.focus();t.scrollIntoView({block:'center',behavior:RM?'auto':'smooth'})}}));return}
  sum.hidden=true;
  /* landing: evento di conversione con i dati utili alla campagna (mai nome, email o telefono) */
  if(fm.dataset.lp){const ev=fm.dataset.event,o={event:ev,pagina:fm.dataset.lp,modulo:fm.dataset.kind};
   ['settore','area','pallet','posti','obiettivo','piattaforma','ordini','persone','sede','mansione'].forEach(k=>{const el=fm.querySelector('[name="'+k+'"]');if(el&&el.value)o[k]=el.value});
   ['sistemi','servizi','corsi'].forEach(k=>{const g=fm.querySelector('fieldset[data-group="'+k+'"]');if(g&&gval(g).length)o[k]=gval(g).join(', ')});
   const chi=fm.querySelector('fieldset[data-group="chi"]');if(chi){const v=gval(chi)[0]||'';o.chi=/azienda/i.test(v)?'azienda':/lavoratore/i.test(v)?'lavoratore':'cerca_lavoro'}
   push(o);const cv=L83_ADS[{generate_lead:'lead',richiesta_corso:'corso'}[ev]];if(cv&&window.gtag)gtag('event','conversion',{send_to:cv})}
  fm.classList.add('done');fm.removeAttribute('novalidate');
  fm.innerHTML='<div class="okm" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 12.5 4 4L18 8.5"/></svg></div><h3 tabindex="-1"></h3><p></p><p role="status" class="sr"></p>';
  $('h3',fm).textContent=fm.dataset.okTitle;$('p',fm).textContent=fm.dataset.okText;$('p.sr',fm).textContent=fm.dataset.okTitle;
  const h=$('h3',fm);h.focus({preventScroll:true});fm.scrollIntoView({block:'center',behavior:RM?'auto':'smooth'})});
});
/* landing su telefono: barra fissa «Chiama / modulo», nascosta quando il modulo è già sullo schermo */
const lpbar=$('#lpbar'),lpf=$('#lpf');
if(lpbar&&lpf&&'IntersectionObserver' in window){let seen=false,past=false;
 const upd=()=>lpbar.classList.toggle('on',past&&!seen);
 new IntersectionObserver(es=>{seen=es[0].isIntersecting;upd()},{threshold:.15}).observe(lpf);
 addEventListener('scroll',()=>{const p=scrollY>innerHeight*.5;if(p!==past){past=p;upd()}},{passive:true})}
/* argomento già scelto dai link (?argomento=corsi) */
const arg=new URLSearchParams(location.search).get('argomento'),sel=$('#ct-argomento');
if(arg&&sel){const o=[...sel.options].find(o=>o.text.toLowerCase().includes(arg.toLowerCase()));if(o)sel.value=o.value||o.text}
})();
