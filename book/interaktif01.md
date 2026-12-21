# Simulasi interaktif Pertemuan 1

Halaman ini memuat versi interaktif materi Pertemuan 1. Geser penggeser massa dan kedalaman untuk melihat bagaimana ekuipotensial, garis medan, dan kurva g_z berubah, lalu coba simulasi superposisi dan kuis di bagian bawah. Persamaannya sama dengan persamaan (1.1)–(1.9) pada bab modul.

<a href="interaktif/pertemuan01.html" target="_blank">Buka simulasi di layar penuh</a>

```{raw} html
<iframe id="sim01" src="interaktif/pertemuan01.html" title="Simulasi interaktif Pertemuan 1"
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
