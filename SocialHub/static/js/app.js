document.querySelectorAll('.message').forEach(m=>setTimeout(()=>m.classList.add('hide'),3500));
document.querySelectorAll('img').forEach(img=>img.addEventListener('error',()=>img.style.display='none'));
