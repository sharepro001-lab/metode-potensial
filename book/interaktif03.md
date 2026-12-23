# Simulasi interaktif teori potensial

Halaman ini memuat versi interaktif bagian A Pertemuan 3 (teori medan potensial). Geser penggeser massa dan kedalaman untuk melihat bagaimana ekuipotensial, garis medan, dan kurva g_z berubah, lalu coba simulasi superposisi dan kuis di bagian bawah. Persamaannya sama dengan persamaan (3.1)–(3.7) pada bab Pertemuan 3 dan persamaan (7.1)–(7.2) pada bab Pertemuan 7.

<a href="interaktif/teori_potensial.html" target="_blank">Buka simulasi di layar penuh</a>

```{raw} html
<iframe id="sim01" src="interaktif/teori_potensial.html" title="Simulasi interaktif teori potensial"
  style="width:100%;height:1600px;border:1px solid #d0d7de;border-radius:8px;margin-top:1rem"></iframe>
<script>
(function(){
  var f=document.getElementById('sim01');
  function fit(){try{var d=f.contentDocument;if(d&&d.body){f.style.height=(d.documentElement.scrollHeight+20)+'px';}}catch(e){}}
  f.addEventListener('load',function(){fit();setTimeout(fit,800);setTimeout(fit,2500);
    try{new ResizeObserver(fit).observe(f.contentDocument.body);}catch(e){}});
})();
</script>
```
