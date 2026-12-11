/* Logi83: livello di movimento «premium».
   Carica GSAP, ScrollTrigger e Lenis (in assets/vendor) solo dopo il caricamento della pagina,
   e mai con prefers-reduced-motion. Senza questo file il sito resta completo e usabile. */
(()=>{
if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
const load=src=>new Promise((ok,ko)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=ko;document.head.append(s)});
const start=()=>Promise.all([load('/assets/vendor/gsap.min.js'),load('/assets/vendor/lenis.min.js')])
 .then(()=>load('/assets/vendor/ScrollTrigger.min.js')).then(run).catch(()=>{});
/* parte alla prima interazione (o dopo 6 secondi): il primo caricamento resta leggero */
let go=false;const EV=['scroll','pointerdown','pointermove','keydown','touchstart','wheel'];
const kick=()=>{if(go)return;go=true;EV.forEach(e=>removeEventListener(e,kick));start()};
const arm=()=>{EV.forEach(e=>addEventListener(e,kick,{passive:true,once:true}));setTimeout(kick,6000)};
if(document.readyState==='complete')arm();else addEventListener('load',arm);

function run(){
 const {gsap,ScrollTrigger,Lenis}=window;if(!gsap||!ScrollTrigger)return;
 gsap.registerPlugin(ScrollTrigger);document.documentElement.classList.add('gs');
 /* scorrimento fluido */
 if(Lenis){const lenis=new Lenis({lerp:.12,anchors:{offset:-80}});window.L83_LENIS=lenis;
  lenis.on('scroll',ScrollTrigger.update);gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0);
  const lock=new MutationObserver(()=>document.documentElement.classList.contains('lock')?lenis.stop():lenis.start());
  lock.observe(document.documentElement,{attributes:true,attributeFilter:['class']})}
 /* parallasse delle foto di testata e dell'invito finale */
 document.querySelectorAll('[data-par]').forEach(el=>{
  const sec=el.parentElement;
  gsap.to(el,{yPercent:el.classList.contains('ctai')?16:14,ease:'none',scrollTrigger:{trigger:sec,start:sec.classList.contains('ctaf')?'top bottom':'top top',end:'bottom top',scrub:true}})});
 /* testo della home che sfuma mentre si scende */
 const hw=document.querySelector('.hero .hw');
 if(hw)gsap.to(hw,{yPercent:-12,opacity:.15,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
 /* servizi in orizzontale: la sezione si ferma e le card scorrono (solo su schermi larghi) */
 const sec=document.querySelector('.hsec'),track=sec&&sec.querySelector('.hst'),hs=sec&&sec.querySelector('.hs'),bar=sec&&sec.querySelector('.hsp');
 if(sec){const mm=gsap.matchMedia();
  mm.add('(min-width: 1000px)',()=>{
   sec.classList.add('pinned');hs.scrollLeft=0;
   const dist=()=>Math.max(0,track.scrollWidth-hs.clientWidth+parseFloat(getComputedStyle(hs).paddingLeft));
   const tw=gsap.to(track,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:sec,start:'top top',end:()=>'+='+dist(),pin:sec.querySelector('.hpin'),scrub:.7,invalidateOnRefresh:true,
    onUpdate:s=>{if(bar)bar.style.setProperty('--hp',s.progress.toFixed(4))}}});
   return ()=>{sec.classList.remove('pinned');tw.scrollTrigger&&tw.scrollTrigger.kill();gsap.set(track,{clearProps:'transform'})}});
 }
 /* nastro di parole: accelera e cambia verso con la velocità di scorrimento */
 const mq=document.querySelector('.mqt');
 if(mq&&mq.getAnimations){const a=mq.getAnimations()[0];let v=1;
  ScrollTrigger.create({trigger:'.mq',start:'top bottom',end:'bottom top',onUpdate:s=>{v=gsap.utils.clamp(-6,6,s.getVelocity()/250)}});
  gsap.ticker.add(()=>{if(!a)return;v+=((v<0?-1:1)-v)*.06;a.playbackRate=v})}
 /* numeri e indici: barre del caso cliente che crescono con lo scorrimento */
 document.querySelectorAll('.case .idx i').forEach(i=>gsap.fromTo(i,{scaleX:0},{scaleX:1,ease:'none',scrollTrigger:{trigger:i,start:'top 90%',end:'top 55%',scrub:true}}));
 /* le foto delle sezioni a due colonne scorrono un po' più lente */
 document.querySelectorAll('.srow figure img,.ph2 img').forEach(img=>gsap.fromTo(img,{yPercent:-6,scale:1.12},{yPercent:6,scale:1.12,ease:'none',scrollTrigger:{trigger:img.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
 addEventListener('load',()=>ScrollTrigger.refresh());
 if(document.fonts)document.fonts.ready.then(()=>ScrollTrigger.refresh());
}
})();
