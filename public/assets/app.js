(()=>{
  let lang='ru';try{lang=localStorage.getItem('nomad-language')==='en'?'en':'ru'}catch{}
  const menu=document.querySelector('.menu'),nav=document.querySelector('.nav');
  function applyLanguage(){
    document.documentElement.lang=lang;
    document.querySelectorAll('[data-ru]').forEach(el=>el.textContent=el.dataset[lang]);
    document.querySelectorAll('[data-label-ru]').forEach(el=>el.setAttribute('aria-label',el.dataset[lang==='ru'?'labelRu':'labelEn']));
    const toggle=document.querySelector('.language');toggle.setAttribute('aria-label',lang==='ru'?'Switch to English':'Переключить на русский');
    document.querySelector('.ru').classList.toggle('active',lang==='ru');document.querySelector('.en').classList.toggle('active',lang==='en');
  }
  applyLanguage();document.querySelector('.language').addEventListener('click',()=>{lang=lang==='ru'?'en':'ru';try{localStorage.setItem('nomad-language',lang)}catch{}applyLanguage()});
  function close(){menu.setAttribute('aria-expanded','false');nav.classList.remove('open')}
  menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)});
  nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',close));document.addEventListener('keydown',e=>{if(e.key==='Escape'){close();menu.focus()}});
  document.addEventListener('click',e=>{if(!nav.contains(e.target)&&!menu.contains(e.target))close()});
  const mq=matchMedia('(prefers-reduced-motion: reduce)');
  if('IntersectionObserver' in window&&!mq.matches){const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('visible');observer.unobserve(entry.target)}}),{threshold:.08});document.querySelectorAll('.reveal').forEach(el=>{el.classList.add('will-reveal');observer.observe(el)})}
  const scene=document.querySelector('.hero-scene');if(scene&&matchMedia('(pointer:fine)').matches&&!mq.matches){let frame;scene.addEventListener('pointermove',e=>{cancelAnimationFrame(frame);frame=requestAnimationFrame(()=>{const b=scene.getBoundingClientRect();scene.style.setProperty('--mx',`${(e.clientX-b.x-b.width/2)/35}px`);scene.style.setProperty('--my',`${(e.clientY-b.y-b.height/2)/35}px`)})});scene.addEventListener('pointerleave',()=>{scene.style.setProperty('--mx','0px');scene.style.setProperty('--my','0px')})}
})();
