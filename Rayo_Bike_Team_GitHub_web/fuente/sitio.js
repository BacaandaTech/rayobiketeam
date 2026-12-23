{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const form=$('form'),estado=$('#estado'),menu=$('#menu');

$('.skip').onclick=e=>{e.preventDefault();const m=$('#contenido');m.tabIndex=-1;m.focus()};
$('#abrir').onclick=()=>menu.showModal();$('#cerrar').onclick=()=>menu.close();
menu.onclick=e=>{if(e.target.closest('a'))menu.close()};

/* Carruseles */
function carrusel(car,prev,next){
  const go=n=>{
    const w=car.firstElementChild.offsetWidth;if(!w)return;
    const max=car.scrollWidth-car.clientWidth,x=car.scrollLeft;
    const to=n>0&&x>=max-4?0:n<0&&x<=4?max:x+n*w;
    car.scrollTo({left:to,behavior:calm?'auto':'smooth'});
  };
  prev.onclick=()=>go(-1);next.onclick=()=>go(1);
  car.onkeydown=e=>{const n={ArrowLeft:-1,ArrowRight:1}[e.key];if(n){e.preventDefault();go(n)}};
  return go;
}
if($('#car'))carrusel($('#car'),$('#prev'),$('#next'));

/* El del plan avanza solo cada 5 segundos; espera si alguien lo está usando */
if($('#gal')){
const gal=$('#gal'),pausa=$('#planPausa'),avanza=carrusel($('#carPlan'),$('#planPrev'),$('#planNext'));
let activo=!calm,visible=false,encima=false,ultimo=Date.now();
const pinta=()=>{
  pausa.setAttribute('aria-label',activo?'Pausar el cambio automático':'Reanudar el cambio automático');
  pausa.querySelector('path').setAttribute('d',activo?'M9 5v16M17 5v16':'M8 4l13 9-13 9z');
};
pausa.onclick=()=>{activo=!activo;ultimo=Date.now();pinta()};pinta();
gal.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')encima=true});
gal.addEventListener('pointerleave',()=>{encima=false;ultimo=Date.now()});
for(const t of['pointerdown','touchmove','wheel','keydown'])gal.addEventListener(t,()=>ultimo=Date.now(),{passive:true});
const ojo=new IntersectionObserver(l=>{visible=l[0].isIntersecting;ultimo=Date.now()},{threshold:.3});ojo.observe(gal);
setInterval(()=>{
  if(activo&&visible&&!encima&&!document.hidden&&!gal.querySelector(':focus-visible')&&Date.now()-ultimo>=5000){ultimo=Date.now();avanza(1)}
},250);
}

/* Formulario */
if(form){
form.noValidate=true;
const help={nombre:'Escribe tu nombre.',correo:'Escribe un correo válido, por ejemplo nombre@correo.com.',disciplina:'Elige una disciplina.',experiencia:'Elige tu experiencia.',objetivo:'Cuéntanos brevemente qué quieres lograr.',acepto:'Necesitamos tu autorización para contactarte.'};
function check(el){
  const id='e-'+el.id,box=el.closest('div'),bad=!el.checkValidity()||(el.required&&el.type!=='checkbox'&&!el.value.trim());
  $('#'+id)?.remove();el.toggleAttribute('aria-describedby',false);
  if(bad){const p=document.createElement('p');p.id=id;p.className='err';p.textContent=help[el.id];box.append(p);el.setAttribute('aria-describedby',id)}
  el.setAttribute('aria-invalid',bad);return !bad;
}
const req=Object.keys(help).map(i=>document.getElementById(i));
req.forEach(el=>el.addEventListener('input',()=>{if(el.hasAttribute('aria-invalid'))check(el)}));
form.addEventListener('submit',async e=>{
  e.preventDefault();estado.textContent='';
  const bad=req.filter(el=>!check(el));if(bad.length){bad[0].focus();return}
  const b=form.querySelector('button');b.disabled=true;
  try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form))});if(!r.ok)throw 0;form.reset();location.href='/gracias/'}
  catch{estado.textContent='No se pudo enviar. Revisa tu conexión e inténtalo de nuevo, o escríbenos por WhatsApp.'}
  b.disabled=false;
});
}
}
