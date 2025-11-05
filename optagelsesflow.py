from flask import Flask, render_template_string

app = Flask(__name__)

html_content = r'''<!DOCTYPE html>
<html lang="da">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Pladsregnskab, Optagelsesstatus og Manuel statusændring</title>

  <style>
    :root{
      --blue:#0078D7;
      --blue-dark:#005A9E;
      --bg:#ffffff;
      --card:#ffffff;
      --muted:#6b7280;
      --border:#d0d5dd;
      --header:#0f172a;
      --thead:#e8eef5;
      --success:#198754;
    }

    *{box-sizing:border-box}

    body{
      margin:0;
      background:var(--bg);
      font-family:system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;
      color:#111827;
    }

    header{
      background:var(--card);
      border-bottom:1px solid var(--border);
    }

    .container{
      max-width:1100px;
      margin:0 auto;
      padding:1.25rem 1rem;
    }

    .title{
      font-size:1.5rem;
      font-weight:700;
      color:var(--header);
    }

    main{padding:1.25rem 1rem}
    .content{display:none}
    .content.active{display:block}

    /* Sektioner er nu klare, uden kort-skygge */
    .card{
      background:var(--card);
      border:1px solid var(--border);
      border-radius:0;
      padding:0;
    }

    .card > h2, .card > .subtitle{
      padding:.9rem 1rem;
      border-bottom:1px solid var(--border);
      margin:0;
    }

    /* Tabs nu *inde i rammen* */
    .tabs-inline{
      display:flex;
      gap:.5rem;
      padding:.6rem 1rem;
      border-bottom:1px solid var(--border);
      background:#fff;
    }

    .tab{
      padding:.45rem .8rem;
      background:#e9eef5;
      color:#6d7480;
      border:1px solid #cfd6df;
      border-radius:4px;
      cursor:not-allowed;
      user-select:none;
    }

    .tab.enabled{
      background:var(--blue);
      color:#fff;
      cursor:pointer;
      border-color:var(--blue-dark);
    }

    .tab.active-view{
      box-shadow:inset 0 -3px 0 var(--blue-dark);
    }

    /* Tabel med skarpe kanter */
    table{
      width:100%;
      border-collapse:collapse;
      font-size:.95rem;
      margin:0;
    }

    th,td{
      padding:.55rem .6rem;
      border:1px solid var(--border);
      text-align:left;
      vertical-align:middle;
    }

    th{
      background:var(--thead);
      font-weight:600;
      color:#0f172a;
    }

    td:first-child, th:first-child{
      width:38px;
      text-align:center;
    }

    input[type='checkbox']{transform:scale(1.1);cursor:pointer}
    select{padding:.35rem .5rem;border:1px solid var(--border);border-radius:6px;background:#fff}

    .note{
      color:var(--muted);
      font-size:.9rem;
      padding:.6rem 1rem .9rem 1rem;
    }

    .toast{
      position:fixed;right:18px;bottom:18px;background:var(--success);color:#fff;
      padding:.7rem .9rem;border-radius:10px;display:none;
      box-shadow:0 8px 24px rgba(0,0,0,.15);font-size:.95rem
    }
  </style>
</head>
<body>

<header>
  <div class="container">
    <div class="title">Pladsregnskab, Optagelsesstatus og Manuel statusændring</div>
  </div>
</header>

<main>
  <div class="container">

    <!-- Pladsregnskab -->
    <section id="pladsregnskab" class="card content active">
      <h2>Pladsregnskab</h2>



<div class="tabs-inline">

        <div id="tab-pladsregnskab" class="tab enabled active-view" onclick="switchTab('pladsregnskab')">Pladsregnskab</div>
        <div id="tab-optagelsesstatus" class="tab" onclick="switchTab('optagelsesstatus')">Optagelsesstatus</div>
        <div id="tab-manuel" class="tab" onclick="switchTab('manuel')">Manuel statusændring</div>
      </div>
<!-- NYT: KOT-dropdown + checkbox -->
<div style="padding:1rem; display:flex; align-items:center; gap:1rem;">
  <div>
    <label for="kotFilter"><b>KOT-nummer</b></label><br>
    <select id="kotFilter">
      <option value="">Vælg...</option>
      <option value="52123">52123</option>
      <option value="76544">76544</option>
    </select>
  </div>

  <label style="display:flex; align-items:center; gap:.4rem; font-size:.95rem; margin-top:1.3rem;">
    <input type="checkbox" id="filterLedigeAfviste" checked>
    Vis kun udbud med både ledige pladser og afviste ansøgere
  </label>
</div>
      <table>
        <thead>
          <tr>
            <th></th>
            <th>KOT-nummer</th>
            <th>Uddannelse</th>
            <th>Gruppenummer</th>
            <th>Antal pladser</th>
            <th>Optagne pladser</th>
            <th>Ledige pladser</th>
            <th>Afviste ansøgere</th>
          </tr>
        </thead>
        <tbody id="pladsregnskab-body"></tbody>
      </table>
      <div class="note">Vælg ét udbud for at aktivere <b>Optagelsesstatus</b>.</div>
    </section>

    <!-- Optagelsesstatus -->
    <section id="optagelsesstatus" class="card content">
      <h2>Optagelsesstatus</h2>

      <div class="tabs-inline">
        <div id="tab-pladsregnskab" class="tab enabled" onclick="switchTab('pladsregnskab')">Pladsregnskab</div>
        <div id="tab-optagelsesstatus" class="tab enabled active-view" onclick="switchTab('optagelsesstatus')">Optagelsesstatus</div>
        <div id="tab-manuel" class="tab" onclick="switchTab('manuel')">Manuel statusændring</div>
      </div>

      <p id="optagelsesstatus-sub" class="subtitle">Vælg et udbud i Pladsregnskab for at se rangeringsliste.</p>

      <table>
        <thead>
          <tr>
            <th></th>
            <th>Lodtrækningsnr.</th>
            <th>CPR-nummer</th>
            <th>Optagelsesstatus</th>
            <th>Karaktergennemsnit</th>
          </tr>
        </thead>
        <tbody id="optagelsesstatus-body"></tbody>
      </table>
      <div class="note">Vælg én ansøger for at aktivere <b>Manuel statusændring</b>.</div>
    </section>

    <!-- Manuel -->
    <section id="manuel" class="card content">
      <h2>Manuel statusændring</h2>

      <div class="tabs-inline">
        <div id="tab-pladsregnskab" class="tab enabled" onclick="switchTab('pladsregnskab')">Pladsregnskab</div>
        <div id="tab-optagelsesstatus" class="tab enabled" onclick="switchTab('optagelsesstatus')">Optagelsesstatus</div>
        <div id="tab-manuel" class="tab enabled active-view" onclick="switchTab('manuel')">Manuel statusændring</div>
      </div>

      <p id="manuel-sub" class="subtitle">Vælg først en ansøger i Optagelsesstatus.</p>

      <table>
        <thead>
          <tr>
            <th>KOT-nummer</th>
            <th>Gruppenummer</th>
            <th>Optagelsestatus</th>
            <th>Ret optagelsesstatus</th>
          </tr>
        </thead>
        <tbody id="manuel-body"></tbody>
      </table>
      <div class="note">Ændringer vises med det samme og bevares, indtil du selv fjerner flueben.</div>
    </section>

  </div>
</main>

<div id="toast" class="toast">Status ændret</div>

<script>
  /* -------- DATA -------- */
  const data = {
    udbud:{
      "52123":{navn:"Datamatiker",gruppe:"10",kapacitet:25,optagne:24,ledige:1,afviste:3,
        rangeringsliste:[
          {rang:1,cpr:"010101-1234",status:"Optaget",karakter:"10,4"},
          {rang:2,cpr:"020202-5678",status:"Afvist",karakter:"10,3"},
          {rang:3,cpr:"030303-1111",status:"Afvist",karakter:"9,9"}
        ]
      },
      "76544":{navn:"Finansøkonom",gruppe:"20",kapacitet:30,optagne:27,ledige:3,afviste:4,
        rangeringsliste:[
          {rang:1,cpr:"050505-2222",status:"Optaget",karakter:"10,6"},
          {rang:2,cpr:"060606-3333",status:"Standby",karakter:"10,5"},
          {rang:3,cpr:"070707-4444",status:"Afvist",karakter:"10,2"}
        ]
      }
    },
ansogerStatus:{
    "010101-1234":[
      {udbud:"52123",gruppe:"10",status:"Optaget"},
      {udbud:"54111",gruppe:"20",status:"Afvist"},
      {udbud:"59001",gruppe:"30",status:"Afvist"}
    ],

    "020202-5678":[
      {udbud:"52123",gruppe:"10",status:"Afvist"},
      {udbud:"54111",gruppe:"20",status:"Afvist"},
      {udbud:"59001",gruppe:"30",status:"Standby"}
    ],

    "030303-1111":[
      {udbud:"52123",gruppe:"10",status:"Afvist"}
    ],

    "060606-3333":[
      {udbud:"76544",gruppe:"20",status:"Standby"},
      {udbud:"54111",gruppe:"20",status:"Afvist"},
      {udbud:"59001",gruppe:"30",status:"Afvist"}
    ]
  }
};

  let valgtUdbud=null;
  let valgtCPR=null;
  let filterKot = "";


  /* -------- FUNKTIONER -------- */

  function showToast(msg){
    const t=document.getElementById('toast');
    t.textContent=msg;
    t.style.display='block';
    setTimeout(()=>t.style.display='none',2000);
  }

  /* Opdater ALLE forekomster af faner */
  function setTabEnabled(id, enabled){
    document.querySelectorAll(`#${id}`).forEach(el=>{
      el.classList.toggle('enabled', !!enabled);
    });
  }

  function switchTab(tabName){
    const tabs=document.querySelectorAll(`#tab-${tabName}`);
    if(!tabs[0].classList.contains('enabled')) return;

    document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active-view'));
    tabs.forEach(t=>t.classList.add('active-view'));

    document.querySelectorAll('.content').forEach(c=>c.classList.remove('active'));
    document.getElementById(tabName).classList.add('active');
  }

function renderPladsregnskab(){
  const tbody=document.getElementById('pladsregnskab-body');
  tbody.innerHTML='';

  Object.entries(data.udbud).forEach(([id,u]) => {

    // FILTER: vis kun det valgte KOT-nummer, hvis dropdown ikke står på "Vælg..."
    if(filterKot && id !== filterKot) return;

    const checked = (valgtUdbud === id) ? 'checked' : '';

    tbody.insertAdjacentHTML('beforeend',`
      <tr>
        <td><input type="checkbox" name="udbud" value="${id}" ${checked} onchange="onSelectUdbud(this)"></td>
        <td>${id}</td>
        <td>${u.navn}</td>
        <td>${u.gruppe}</td>
        <td>${u.kapacitet}</td>
        <td>${u.optagne}</td>
        <td><b>${u.ledige}</b></td>
        <td>${u.afviste}</td>
      </tr>
    `);
  });
}


  function onSelectUdbud(cb){
    document.querySelectorAll("input[name='udbud']").forEach(x=>{if(x!==cb)x.checked=false;});
    if(cb.checked){
      valgtUdbud=cb.value;
      setTabEnabled('tab-optagelsesstatus',true);
      renderOptagelsesstatus();
    } else {
      valgtUdbud=null;valgtCPR=null;
      setTabEnabled('tab-optagelsesstatus',false);
      setTabEnabled('tab-manuel',false);
      document.getElementById('optagelsesstatus-sub').textContent='Vælg et udbud i Pladsregnskab for at se rangeringsliste.';
      document.getElementById('optagelsesstatus-body').innerHTML='';
      document.getElementById('manuel-sub').textContent='Vælg først en ansøger i Optagelsesstatus.';
      document.getElementById('manuel-body').innerHTML='';
      document.querySelectorAll("input[name='ansoeger']").forEach(x=>x.checked=false);
    }
  }

  function renderOptagelsesstatus(){
    const sub=document.getElementById('optagelsesstatus-sub');
    const body=document.getElementById('optagelsesstatus-body');
    if(!valgtUdbud||!data.udbud[valgtUdbud]){
      sub.textContent='Vælg et udbud i Pladsregnskab for at se rangeringsliste.';
      body.innerHTML='';
      return;
    }
    const u=data.udbud[valgtUdbud];
sub.textContent = `KOT-nummer: ${valgtUdbud}\nGruppe: ${u.gruppe}`;
sub.style.whiteSpace = "pre-line";

    body.innerHTML='';
    u.rangeringsliste.forEach(row=>{
      const checked=valgtCPR===row.cpr?'checked':'';
      body.insertAdjacentHTML('beforeend',`
        <tr>
          <td><input type="checkbox" name="ansoeger" value="${row.cpr}" ${checked} onchange="onSelectAnsoeger(this)"></td>
          <td>${row.rang}</td>
          <td>${row.cpr}</td>
          <td>${row.status}</td>
          <td>${row.karakter}</td>
        </tr>
      `);
    });
  }

  function onSelectAnsoeger(cb){
    document.querySelectorAll("input[name='ansoeger']").forEach(x=>{if(x!==cb)x.checked=false;});
    if(cb.checked){
      valgtCPR=cb.value;
      setTabEnabled('tab-manuel',true);
      renderManuel();
    } else {
      valgtCPR=null;
      setTabEnabled('tab-manuel',false);
      document.getElementById('manuel-sub').textContent='Vælg først en ansøger i Optagelsesstatus.';
      document.getElementById('manuel-body').innerHTML='';
    }
  }

  function renderManuel(){
    const sub=document.getElementById('manuel-sub');
    const body=document.getElementById('manuel-body');
    if(!valgtCPR||!data.ansogerStatus[valgtCPR]){
      sub.textContent='Vælg først en ansøger i Optagelsesstatus.';
      body.innerHTML='';
      return;
    }
    sub.textContent=`CPR-nummer: ${valgtCPR}`;
    body.innerHTML='';
    data.ansogerStatus[valgtCPR].forEach((r,idx)=>{
      const selectId=`status-select-${idx}`;
      body.insertAdjacentHTML('beforeend',`
        <tr>
          <td>${r.udbud}</td>
          <td>${r.gruppe}</td>
          <td id="status-cell-${idx}">${r.status}</td>
          <td>
            <select id="${selectId}" onchange="onChangeStatus('${valgtCPR}',${idx},this.value)">
              ${renderOptions(r.status)}
            </select>
          </td>
        </tr>
      `);
    });
  }

  function renderOptions(current){
    const opts=["Optaget","Clearet","Afvist"];
    return opts.map(o=>`<option value="${o}" ${o===current?'selected':''}>${o}</option>`).join('');
  }

  function onChangeStatus(cpr,idx,newVal){
    const rows=data.ansogerStatus[cpr]||[];
    if(rows[idx]) rows[idx].status=newVal;
    const cell=document.getElementById(`status-cell-${idx}`);
    if(cell) cell.textContent=newVal;
    showToast(`Status ændret til ${newVal} – ændring logget`);
  }

  /* Init */
  (function init(){
    renderPladsregnskab();
    setTabEnabled('tab-optagelsesstatus',!!valgtUdbud);
    setTabEnabled('tab-manuel',!!valgtCPR);
  document.getElementById("kotFilter").addEventListener("change", function(){
  filterKot = this.value;
  renderPladsregnskab();
});
  })();
  
</script>

</body>
</html>
'''

@app.route("/")
def index():
    return render_template_string(html_content)

if __name__ == "__main__":
    app.run(debug=True)
