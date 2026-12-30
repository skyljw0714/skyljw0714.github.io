const menu=document.querySelector('.member-nav');
document.addEventListener('click',e=>{if(!menu.contains(e.target)||e.target.closest('a'))menu.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.open){menu.open=false;menu.querySelector('summary').focus()}});
document.addEventListener('focusin',e=>{if(!menu.contains(e.target))menu.open=false});
window.addEventListener('pageshow',e=>{if(e.persisted)menu.open=false});
