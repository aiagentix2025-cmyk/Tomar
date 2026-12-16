document.addEventListener('DOMContentLoaded', function () {
  var b = document.querySelector('.burger'), n = document.querySelector('nav.main');
  if (b) b.addEventListener('click', function () { n.classList.toggle('open'); });
  document.querySelectorAll('nav.main a').forEach(function (a) {
    a.addEventListener('click', function () { n.classList.remove('open'); });
  });
  // Logo: local file first, then the live site's copy, then text fallback
  document.querySelectorAll('img[data-remote]').forEach(function (img) {
    var tried = false;
    img.addEventListener('error', function () {
      if (!tried) { tried = true; img.src = img.getAttribute('data-remote'); return; }
      img.style.display = 'none';
      var f = img.nextElementSibling; if (f) f.style.display = 'flex';
    });
  });
  document.querySelectorAll('.year').forEach(function (y) { y.textContent = new Date().getFullYear(); });
});
