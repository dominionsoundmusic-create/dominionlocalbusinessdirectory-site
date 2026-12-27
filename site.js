/* EN / ES switch. Google Translate loads only when Spanish is chosen. */
(function(){
  var host=location.hostname;
  function setCookie(v){
    var exp=v?"":"; expires=Thu, 01 Jan 1970 00:00:00 GMT";
    document.cookie="googtrans="+v+"; path=/"+exp;
    if(host.indexOf(".")>-1){
      var root=host.split(".").slice(-2).join(".");
      document.cookie="googtrans="+v+"; path=/; domain=."+root+exp;
      document.cookie="googtrans="+v+"; path=/; domain="+host+exp;
    }
  }
  var lang=/googtrans=\/en\/es/.test(document.cookie)?"es":"en";
  document.querySelectorAll(".lang button").forEach(function(b){
    b.setAttribute("aria-pressed",b.dataset.lang===lang?"true":"false");
    b.addEventListener("click",function(){
      if(b.dataset.lang===lang)return;
      setCookie("");
      if(b.dataset.lang==="es")setCookie("/en/es");
      location.reload();
    });
  });
  if(lang==="es"){
    document.documentElement.lang="es";
    window.googleTranslateElementInit=function(){
      new google.translate.TranslateElement({pageLanguage:"en",includedLanguages:"es",autoDisplay:false},"google_translate_element");
    };
    var s=document.createElement("script");
    s.src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit";
    s.async=true;document.body.appendChild(s);
  }
})();

(function(){
  var $=function(i){return document.getElementById(i)},m=document.querySelector(".menu"),nav=$("nav");
  m.addEventListener("click",function(){m.setAttribute("aria-expanded",nav.classList.toggle("open"))});
  nav.addEventListener("click",function(){nav.classList.remove("open");m.setAttribute("aria-expanded","false")});
  /* search */
  var f=$("search");
  if(f){
    f.hidden=false;var cards=[].slice.call(document.querySelectorAll("#listings .card"));
    var all=false;var run=function(){
      var w=$("q").value.toLowerCase().split(/\s+/).filter(Boolean),c=$("c").value,t=$("t").value,n=0;
      cards.forEach(function(x){
        var s=(x.textContent+" "+x.dataset.c).toLowerCase();
        var ok=(!c||x.dataset.c===c)&&(!t||x.dataset.t===t)&&w.every(function(k){return s.indexOf(k)>-1||(k.length>3&&s.indexOf(k.replace(/s$/,""))>-1)});
        x.hidden=!ok;if(ok)n++;
      });
      var q=w.length||c||t;if(!q&&!all){cards.forEach(function(x,i){x.hidden=i>11})}$("morep").hidden=!!(q||all);$("count").textContent=(!q&&!all?"Showing 12 of ":"")+n+(n===1?" business":" businesses");$("none").hidden=n>0;
    };
    $("more").addEventListener("click",function(){all=true;run()});run();f.addEventListener("input",run);f.addEventListener("change",run);f.addEventListener("submit",function(e){e.preventDefault();run()});
  }
  /* "Is this yours?" links fill in the business name */
  var b=$("business"),v=new URLSearchParams(location.search).get("business");
  if(b&&v){b.value=v.slice(0,80).replace(/[^a-z0-9-]/gi,"").split("-").map(function(s){return s.charAt(0).toUpperCase()+s.slice(1)}).join(" ");$("request").selectedIndex=1;$("form").scrollIntoView();}
  /* Listen to this page: the browser's own voice, nothing downloaded */
  var S=window.speechSynthesis,l=$("listen"),on=false;
  if(S&&l){
    l.parentNode.hidden=false;
    var stop=function(){on=false;S.cancel();l.textContent="Listen to this page"};
    l.addEventListener("click",function(){
      if(on)return stop();
      var q=[].slice.call(document.querySelectorAll("main h1,main h2,main h3,main p,main li,main dt,main dd,main summary")).filter(function(x){return x.offsetParent&&!x.closest("form")}).map(function(x){return x.textContent.trim()}).filter(Boolean);
      on=true;l.textContent="Stop reading";S.cancel();
      (function next(){if(!on)return;if(!q.length)return stop();var u=new SpeechSynthesisUtterance(q.shift());u.lang=document.documentElement.lang==="es"?"es-US":"en-US";u.onend=next;u.onerror=stop;S.speak(u)})();
    });
    addEventListener("pagehide",function(){S.cancel()});
  }
})();
