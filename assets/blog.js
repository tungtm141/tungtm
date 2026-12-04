/* Blog — dùng chung cho /blog, mọi bài viết và mục chủ đề trên trang chủ.
   Danh sách bài lấy từ /blog/posts.json (nguồn duy nhất). */
(function(){
  var root=document.documentElement;

  function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
  function pick(o,l){ if(!o) return ""; if(typeof o==="string") return o; return o[l]||o.vi||o.en||""; }

  /* Ngôn ngữ: mặc định VI, không lưu lựa chọn (giống các trang khác) */
  function setLang(l){
    root.setAttribute("data-lang",l); root.setAttribute("lang",l);
    document.querySelectorAll(".lang button").forEach(function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-set")===l));});
    var t=root.getAttribute("data-title-"+l); if(t) document.title=t;
    render();
    if(refreshReading) refreshReading();
  }
  document.querySelectorAll(".lang button").forEach(function(b){
    b.addEventListener("click",function(){setLang(b.getAttribute("data-set"));});
  });

  /* Chủ đề (6 trụ cột) — thứ tự hiển thị cố định, khớp trường "topic" trong posts.json */
  var TOPICS=[
    {k:"A",id:"contact-center",vi:"Contact Center & vòng đời",en:"Contact Center & lifecycle",
     dvi:"Vòng đời hỗ trợ, nâng cấp, hạ tầng và rollback cho tổng đài.",den:"Support lifecycle, upgrades, infrastructure and rollback for contact centers."},
    {k:"B",id:"crm-omnichannel",vi:"CRM & Omnichannel",en:"CRM & Omnichannel",
     dvi:"Hồ sơ khách hàng, lịch sử tương tác, ticket và tích hợp với tổng đài.",den:"Customer records, interaction history, tickets and contact center integration."},
    {k:"C",id:"ai-cham-soc-khach-hang",vi:"AI trong chăm sóc khách hàng",en:"AI in customer care",
     dvi:"Voicebot, agent assist, chấm điểm cuộc gọi và tự động hóa quy trình.",den:"Voicebots, agent assist, AI call scoring and process automation."},
    {k:"D",id:"wfm-qm",vi:"WFM & QM",en:"WFM & QM",
     dvi:"Dự báo, xếp lịch, chỉ số vận hành và đánh giá chất lượng cuộc gọi.",den:"Forecasting, scheduling, operational metrics and call quality evaluation."},
    {k:"E",id:"campaign-autodialer",vi:"Campaign & Autodialer",en:"Campaign & Autodialer",
     dvi:"Chiến dịch gọi ra, chế độ quay số, dữ liệu đầu vào và kết nối CRM.",den:"Outbound campaigns, dialing modes, input data and CRM connection."},
    {k:"F",id:"tich-hop-lua-chon-giai-phap",vi:"Tích hợp & lựa chọn giải pháp",en:"Integration & solution selection",
     dvi:"RFP, TCO, nghiệm thu, kiểm thử tích hợp và chuyển đổi số CSKH trong BFSI.",den:"RFP, TCO, acceptance, integration testing and CX transformation in BFSI."}
  ];

  var posts=null;
  function byTopic(k){
    return posts.filter(function(p){return p.topic===k;}).sort(function(a,b){return (a.n||0)-(b.n||0);});
  }
  function link(p,l){
    return '<a href="/blog/'+encodeURIComponent(p.slug)+'/">'+esc(pick(p.title,l))+'</a>';
  }
  /* Trang chủ: lưới 6 chủ đề, mỗi thẻ có vài bài đầu và link sang /blog/#chủ-đề */
  function topicCard(t,l,items){
    var n=items.length, name=l==="en"?t.en:t.vi, desc=l==="en"?t.den:t.dvi;
    var lis=items.slice(0,3).map(function(p){return '<li>'+link(p,l)+'</li>';}).join("");
    return '<li class="topic-card"><h3>'+esc(name)+'</h3>'+
      '<p class="topic-desc">'+esc(desc)+'</p>'+
      '<ul class="topic-links">'+lis+'</ul>'+
      '<a class="more" href="/blog/#'+t.id+'">'+(l==="en"?"See all "+n+" posts →":"Xem cả "+n+" bài →")+'</a></li>';
  }
  /* Trang /blog/: thanh chủ đề + danh sách bài theo từng chủ đề */
  function topicSection(t,l,items){
    var name=l==="en"?t.en:t.vi, desc=l==="en"?t.den:t.dvi;
    var rows=items.map(function(p){
      var sum=pick(p.summary,l), onlyVi=(l==="en" && !(p.title&&p.title.en));
      return '<li><a class="post-card" href="/blog/'+encodeURIComponent(p.slug)+'/">'+
        '<span class="meta"><span class="tag">'+esc(name)+'</span>'+
        (p.minutes?'<span>'+esc(p.minutes)+(l==="en"?" min read":" phút đọc")+'</span>':"")+
        (onlyVi?'<span>Vietnamese only</span>':"")+'</span>'+
        '<h3>'+esc(pick(p.title,l))+'</h3>'+(sum?'<p>'+esc(sum)+'</p>':"")+
        '<span class="more">'+(l==="en"?"Read more":"Đọc tiếp")+'</span></a></li>';
    }).join("");
    return '<section class="topic-block" id="'+t.id+'" tabindex="-1" data-topic="'+t.k+'"><div class="topic-head"><h2>'+esc(name)+' <span class="count">'+items.length+'</span></h2><p>'+esc(desc)+'</p></div>'+
      '<ul class="post-list">'+rows+'</ul></section>';
  }
  function markTopic(){
    document.querySelectorAll(".topic-nav a").forEach(function(a){
      if(a.hash===location.hash) a.setAttribute("aria-current","location");
      else a.removeAttribute("aria-current");
    });
  }
  function render(){
    if(!posts) return;
    var l=root.getAttribute("data-lang")||"vi";
    document.querySelectorAll("[data-topic-grid]").forEach(function(el){
      el.innerHTML=TOPICS.map(function(t){var it=byTopic(t.k);return it.length?topicCard(t,l,it):"";}).join("");
    });
    document.querySelectorAll("[data-topic-list]").forEach(function(el){
      var nav='<nav class="topic-nav" aria-label="'+(l==="en"?"Topics":"Chủ đề")+'">'+TOPICS.map(function(t){
        var n=byTopic(t.k).length;
        return n?'<a href="#'+t.id+'" data-topic="'+t.k+'"><span>'+esc(l==="en"?t.en:t.vi)+'</span><span class="count">'+n+'</span></a>':"";
      }).join("")+'</nav>';
      el.innerHTML=nav+TOPICS.map(function(t){var it=byTopic(t.k);return it.length?topicSection(t,l,it):"";}).join("");
      if(location.hash&&!el.hasAttribute("data-scrolled")){
        el.setAttribute("data-scrolled","");
        var target=TOPICS.find(function(t){return "#"+t.id===location.hash;});
        if(target){
          var section=document.getElementById(target.id);
          if(section) section.scrollIntoView();
        }
      }
      markTopic();
    });
    var has=posts.length>0;
    document.querySelectorAll("[data-if-posts]").forEach(function(el){el.hidden=!has;});
    document.querySelectorAll("[data-if-no-posts]").forEach(function(el){el.hidden=has;});
  }
  if(document.querySelector("[data-topic-list]")) window.addEventListener("hashchange",markTopic);

  function initReading(){
    var article=document.querySelector("main article.prose");
    if(!article) return;

    var headings=Array.from(article.querySelectorAll("h2,h3"));
    headings.forEach(function(heading){
      if(heading.id) return;
      var slug=heading.textContent.toLowerCase().normalize("NFD")
        .replace(/[\u0300-\u036f]/g,"").replace(/đ/g,"d")
        .replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"");
      var base="muc-"+(slug||"section"), id=base, suffix=2;
      while(document.getElementById(id)) id=base+"-"+suffix++;
      heading.id=id;
    });

    var progress=document.createElement("div");
    progress.className="reading-progress";
    progress.setAttribute("aria-hidden","true");
    document.body.prepend(progress);

    var wide=window.matchMedia("(min-width: 65rem)");
    var toc=document.createElement("details");
    toc.className="toc";
    toc.innerHTML='<summary><span data-l="vi">Mục lục</span><span data-l="en">Contents</span></summary><ul></ul>';
    var list=toc.querySelector("ul");
    var layout=document.createElement("div");
    layout.className="reading-layout";
    article.before(layout);
    layout.append(toc,article);

    var entries=[], active, frame=0;
    function update(){
      frame=0;
      var scroll=window.scrollY;
      var bottom=article.getBoundingClientRect().bottom+scroll;
      var distance=Math.max(1,bottom-window.innerHeight);
      progress.style.setProperty("--read",Math.min(1,Math.max(0,scroll/distance)));

      if(toc.hidden||!toc.open) return;
      var header=document.querySelector("header.top");
      var edge=(header?header.getBoundingClientRect().bottom:0)+24;
      var current;
      for(var entry of entries){
        if(entry.heading.getBoundingClientRect().top>edge) break;
        current=entry.link;
      }
      if(current===active) return;
      if(active) active.removeAttribute("aria-current");
      if(current) current.setAttribute("aria-current","location");
      active=current;
    }
    function schedule(){
      if(!frame) frame=requestAnimationFrame(update);
    }
    function refresh(){
      var visible=headings.filter(function(heading){return heading.getClientRects().length>0;});
      toc.hidden=visible.length<3;
      list.replaceChildren();
      active=null;
      entries=toc.hidden?[]:visible.map(function(heading){
        var item=document.createElement("li");
        if(heading.tagName==="H3") item.className="toc-sub";
        var link=document.createElement("a");
        link.href="#"+encodeURIComponent(heading.id);
        link.textContent=heading.innerText;
        link.lang=heading.closest("[lang]").lang;
        link.addEventListener("click",function(event){
          if(event.metaKey||event.ctrlKey||event.shiftKey||event.altKey) return;
          if(!wide.matches) toc.open=false;
          if(!heading.hasAttribute("tabindex")) heading.tabIndex=-1;
          heading.focus({preventScroll:true});
        });
        item.append(link);
        list.append(item);
        return {heading:heading,link:link};
      });
      schedule();
    }
    function syncToc(){toc.open=wide.matches;}
    syncToc();
    refresh();
    var linkedHeading=headings.find(function(heading){return "#"+encodeURIComponent(heading.id)===location.hash;});
    if(linkedHeading) requestAnimationFrame(function(){linkedHeading.scrollIntoView();});
    wide.addEventListener("change",syncToc);
    toc.addEventListener("toggle",schedule);
    window.addEventListener("scroll",schedule,{passive:true});
    window.addEventListener("resize",schedule);
    new ResizeObserver(schedule).observe(article);
    return refresh;
  }
  var refreshReading=initReading();

  if(document.querySelector("[data-topic-grid],[data-topic-list],[data-if-posts],[data-if-no-posts]")){
    fetch("/blog/posts.json",{cache:"no-cache"}).then(function(r){return r.json();}).then(function(d){
      posts=(Array.isArray(d)?d:[]).filter(function(p){return p&&p.slug&&!p.draft;}); 
      render();
    }).catch(function(){ posts=[]; render(); });
  }
})();

// Use the real image link when script or modal support is unavailable.
(() => {
  const links = [...document.querySelectorAll('.prose .unify-shot > a')];
  if (!links.length || typeof HTMLDialogElement === 'undefined' ||
      !HTMLDialogElement.prototype.showModal) return;

  const root = document.documentElement;
  const dialog = document.createElement('dialog');
  dialog.className = 'shot-dialog';
  dialog.setAttribute('aria-describedby', 'shot-caption');
  dialog.innerHTML = `
    <div class="shot-toolbar">
      <span class="shot-position" aria-hidden="true"></span>
      <button type="button" autofocus><span aria-hidden="true">×</span></button>
    </div>
    <div class="shot-stage">
      <img loading="lazy" decoding="async" alt="">
    </div>
    <div class="shot-footer">
      <button type="button"><span aria-hidden="true">‹</span></button>
      <p id="shot-caption" aria-live="polite" aria-atomic="true"></p>
      <button type="button"><span aria-hidden="true">›</span></button>
    </div>`;
  document.body.append(dialog);

  const [close, previous, next] = dialog.querySelectorAll('button');
  const image = dialog.querySelector('img');
  const position = dialog.querySelector('.shot-position');
  const caption = dialog.querySelector('#shot-caption');
  let opener, index = 0;
  function show(step = 0) {
    index = (index + step + links.length) % links.length;
    const link = links[index];
    const thumbnail = link.querySelector('img');
    image.alt = thumbnail.alt;
    image.width = thumbnail.width;
    image.height = thumbnail.height;
    image.src = link.href;
    position.textContent = `${index + 1} / ${links.length}`;
    caption.replaceChildren(...[...link.nextElementSibling.children].map(node => node.cloneNode(true)));
  }
  function localize() {
    const en = root.dataset.lang === 'en';
    dialog.setAttribute('aria-label', en ? 'Image gallery' : 'Thư viện ảnh');
    close.setAttribute('aria-label', en ? 'Close image' : 'Đóng ảnh');
    previous.setAttribute('aria-label', en ? 'Previous image' : 'Ảnh trước');
    next.setAttribute('aria-label', en ? 'Next image' : 'Ảnh sau');
    links.forEach(link => {
      const thumbnail = link.querySelector('img');
      thumbnail.alt = en ? thumbnail.dataset.altEn : thumbnail.dataset.altVi;
      link.closest('figure').lang = en ? 'en' : 'vi';
    });
    if (dialog.open) show();
  }
  new MutationObserver(localize).observe(root, {attributes: true, attributeFilter: ['data-lang']});
  localize();

  links.forEach((link, i) => {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.defaultPrevented || event.button !== 0 ||
          event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      index = i;
      show();
      dialog.showModal();
    });
  });
  close.addEventListener('click', () => dialog.close());
  previous.addEventListener('click', () => show(-1));
  next.addEventListener('click', () => show(1));
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => {
    if (!dialog.open) opener?.focus({preventScroll: true});
  });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      show(event.key === 'ArrowLeft' ? -1 : 1);
    }
    if (event.key !== 'Tab') return;
    const end = event.shiftKey ? close : next;
    if (document.activeElement === end) {
      event.preventDefault();
      (event.shiftKey ? next : close).focus();
    }
  });
})();
