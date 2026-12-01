(function(){
var nv=document.getElementById('nv'),bg=document.getElementById('bg');
function set(o){nv.classList.toggle('o',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''}
bg.addEventListener('click',function(){set(!nv.classList.contains('o'))});
nv.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
window.addEventListener('resize',function(){if(innerWidth>1060)set(false)});
var d=document.getElementById('lb'),im=d.querySelector('img'),cp=d.querySelector('p');
document.getElementById('gl').addEventListener('click',function(e){var b=e.target.closest('.g');if(!b)return;im.src=b.dataset.src;im.alt=b.dataset.cap;cp.textContent=b.dataset.cap;d.showModal()});
d.addEventListener('click',function(e){if(e.target===d||e.target.closest('.x'))d.close()});
document.getElementById('yr').textContent=new Date().getFullYear();

document.documentElement.classList.add('js');
var sel='.sh,.sv,.pc,.pn,.ml li,.tp,.g,.wg figure,.cg>*';
document.querySelectorAll(sel).forEach(function(el){el.classList.add('rv');var i=[].indexOf.call(el.parentNode.children,el);el.style.transitionDelay=Math.min(i,5)*70+'ms'});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var t=e.target;t.classList.add('in');io.unobserve(t);setTimeout(function(){t.classList.remove('rv','in');t.style.transitionDelay=''},1400)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});document.querySelectorAll('.rv').forEach(function(el){io.observe(el)})}else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}
var hd=document.querySelector('.hd');function pr(){var h=document.documentElement.scrollHeight-innerHeight;hd.style.setProperty('--p',(h>0?scrollY/h*100:0)+'%')}var ids=['top','services','prices','works','about','contacts'],lk={};document.querySelectorAll('.nv ul a').forEach(function(a){lk[a.getAttribute('href').slice(1)]=a});
function spy(){var cur='top',y=innerHeight*.35;ids.forEach(function(i){var e=document.getElementById(i);if(e&&e.getBoundingClientRect().top<=y)cur=i});if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)cur='contacts';for(var k in lk)lk[k].classList.toggle('on',k===cur)}
addEventListener('scroll',function(){pr();spy()},{passive:true});pr();spy();
})();
