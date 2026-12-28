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
    var ty=new URLSearchParams(location.search).get("type");if(ty)[].forEach.call($("c").options,function(o){if(o.value===ty||o.text===ty)o.selected=true});
    $("more").addEventListener("click",function(){all=true;run()});run();f.addEventListener("input",run);f.addEventListener("change",run);f.addEventListener("submit",function(e){e.preventDefault();run()});
  }
  /* "Is this yours?" links fill in the business name */
  var b=$("business"),v=new URLSearchParams(location.search).get("business");
  if(b&&v){b.value=/[^a-z0-9-]/.test(v)?v.slice(0,80):v.slice(0,80).replace(/[^a-z0-9-]/gi,"").split("-").map(function(s){return s.charAt(0).toUpperCase()+s.slice(1)}).join(" ");$("request").selectedIndex=1;$("form").scrollIntoView();}
  if(b&&/ask=featured/.test(location.search)){$("request").selectedIndex=3;$("form").scrollIntoView();}
  /* Pictures on the sign-up form: check size and permission before sending */
  var fe=$("ferr");
  if(fe){var F=fe.closest("form");F.addEventListener("submit",function(ev){
    var fs=[].slice.call(F.querySelectorAll("input[type=file]")).map(function(x){return x.files[0]}).filter(Boolean),z=fs.reduce(function(t,x){return t+x.size},0),m="";
    if(z>7e6)m="Those pictures are too big to send together. Please pick smaller ones, under 7 MB in all.";
    else if(fs.length&&!F.elements["photo-permission"].checked)m="Please tick the box that says we may show your pictures.";
    fe.textContent=m;fe.hidden=!m;if(m){ev.preventDefault();fe.scrollIntoView({block:"center"})}
  })}
  /* Featured page form: up to ten photos, made smaller in the browser so they fit in one send */
  var ft=$("feat");
  if(ft&&window.fetch&&HTMLCanvasElement.prototype.toBlob){
    var pics=[],pk=$("fpics"),pv=$("fprev"),pe=$("perr"),bt=$("fsend"),busy=0;
    $("pick").hidden=false;$("plain").hidden=true;$("plain").querySelectorAll("input").forEach(function(x){x.disabled=true});
    var say=function(m){pe.textContent=m;pe.hidden=!m;if(m)pe.scrollIntoView({block:"center"})};
    var shrink=function(file,max,limit,png){return new Promise(function(ok,no){
      var u=URL.createObjectURL(file),i=new Image();
      i.onerror=function(){URL.revokeObjectURL(u);no()};
      i.onload=function(){
        var go=function(m,q){var k=Math.min(1,m/Math.max(i.naturalWidth,i.naturalHeight)),c=document.createElement("canvas");c.width=Math.max(1,Math.round(i.naturalWidth*k));c.height=Math.max(1,Math.round(i.naturalHeight*k));var x=c.getContext("2d");if(!png){x.fillStyle="#fff";x.fillRect(0,0,c.width,c.height)}x.drawImage(i,0,0,c.width,c.height);
          c.toBlob(function(b){if(!b)return no();if(b.size>limit&&m>500)return go(m*.8,Math.max(.6,q-.07));URL.revokeObjectURL(u);ok(b)},png?"image/png":"image/jpeg",q)};
        go(max,.84)};
      i.src=u})};
    var draw=function(){
      pv.querySelectorAll("img").forEach(function(x){URL.revokeObjectURL(x.src)});pv.textContent="";
      pics.forEach(function(b,n){var li=document.createElement("li"),im=new Image(),rm=document.createElement("button");im.src=URL.createObjectURL(b);im.alt="Photo "+(n+1);rm.type="button";rm.textContent="Take out";rm.setAttribute("aria-label","Take out photo "+(n+1));rm.onclick=function(){pics.splice(n,1);draw()};li.append(im,rm);pv.append(li)});
      $("fcount").textContent=pics.length?pics.length+" of 10 photos ready":""};
    pk.addEventListener("change",function(){
      var fs=[].slice.call(pk.files),bad=0,over=0;pk.value="";if(!fs.length)return;busy++;$("fcount").textContent="Getting your photos ready...";say("");
      fs.reduce(function(p,file){return p.then(function(){if(pics.length>=10){over++;return}return shrink(file,1600,600000).then(function(b){pics.push(b)},function(){bad++})})},Promise.resolve()).then(function(){
        busy--;draw();var m="";if(bad)m=bad+(bad>1?" pictures could not be opened here. Try saving them as JPG first.":" picture could not be opened here. Try saving it as a JPG first.");if(over)m+=(m?" ":"")+"Ten photos is the most, so "+over+(over>1?" were":" was")+" left out.";say(m)})});
    ft.addEventListener("submit",function(ev){
      ev.preventDefault();if(busy){say("Your photos are still getting ready. Try again in a moment.");return}
      say("");bt.disabled=true;bt.textContent="Sending...";
      var d=new FormData(ft),lg=$("flogo").files[0];d.delete("logo");
      var stop=function(m){bt.disabled=false;bt.textContent="Send it in";say(m)};
      (lg?(lg.size<500000?Promise.resolve(lg):shrink(lg,900,600000,/png|webp|gif|svg/.test(lg.type))):Promise.resolve(null)).then(function(l){
        if(l)d.append("logo",l,lg.size<500000?lg.name:"logo."+(l.type==="image/png"?"png":"jpg"));
        pics.forEach(function(b,n){d.append("photo-"+(n+1),b,"photo-"+(n+1)+".jpg")});
        return fetch("/thanks/",{method:"POST",body:d}).then(function(r){if(!r.ok)throw 0;location.href="/thanks/"},function(){throw 0}).catch(function(){stop("That did not go through. Check your internet and press the button again. Your photos are still here.")})
      },function(){stop("Your logo could not be opened. Try saving it as a JPG or PNG first.")})})
  }
  /* Featured pages: photos, video, sharing */
  var D=$("big");
  if(D){
    document.querySelectorAll("[data-full]").forEach(function(x){x.addEventListener("click",function(){var i=D.querySelector("img");i.src=x.dataset.full;i.alt=x.querySelector("img").alt;D.showModal()})});
    $("bigx").addEventListener("click",function(){D.close()});D.addEventListener("click",function(ev){if(ev.target===D)D.close()});
    document.querySelectorAll("[data-yt]").forEach(function(x){x.addEventListener("click",function(){var i=document.createElement("iframe");i.src="https://www.youtube-nocookie.com/embed/"+x.dataset.yt+"?autoplay=1&rel=0";i.allow="autoplay; encrypted-media; fullscreen";i.title="Video";x.replaceWith(i)})});
    $("share").addEventListener("click",function(){var u=location.origin+location.pathname;if(navigator.share)navigator.share({title:document.title,url:u}).catch(function(){});else navigator.clipboard.writeText(u).then(function(){$("shared").textContent="Link copied"})});
  }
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
