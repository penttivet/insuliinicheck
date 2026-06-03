<!DOCTYPE html>
<html lang="fi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>InsuliiniCheck — Mittaa insuliinisi kotona</title>
<meta name="description" content="Insuliiniresistenssi on diabeteksen esiaste. Mittaa insuliinisi kotona ennen kuin on liian myöhäistä.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,300;0,400;0,600;0,700;1,300&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<style>
:root {
  --cream: #faf7f2;
  --warm: #f5ede0;
  --brown: #3d2b1f;
  --brown2: #6b4c3b;
  --accent: #c4622d;
  --accent2: #e8a87c;
  --green: #2d6a4f;
  --green2: #52b788;
  --red: #c1121f;
  --text: #2a1f1a;
  --text2: #7a6055;
  --border: rgba(61,43,31,0.1);
}

* { margin:0; padding:0; box-sizing:border-box; }

html { scroll-behavior: smooth; }

body {
  font-family: 'DM Sans', sans-serif;
  background: var(--cream);
  color: var(--text);
  overflow-x: hidden;
}

/* ── HERO ── */
.hero {
  min-height: 100vh;
  background: var(--brown);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 24px;
  position: relative;
  overflow: hidden;
}

.hero::before {
  content: '';
  position: absolute;
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, rgba(196,98,45,0.3) 0%, transparent 70%);
  top: -100px;
  right: -100px;
  pointer-events: none;
}

.hero::after {
  content: '';
  position: absolute;
  width: 400px;
  height: 400px;
  background: radial-gradient(circle, rgba(82,183,136,0.2) 0%, transparent 70%);
  bottom: -50px;
  left: -50px;
  pointer-events: none;
}

.nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  padding: 16px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(61,43,31,0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255,255,255,0.08);
}

.nav-logo {
  font-family: 'Fraunces', serif;
  font-size: 20px;
  color: var(--accent2);
  font-weight: 600;
}

.nav-cta {
  background: var(--accent);
  color: white;
  padding: 8px 18px;
  border-radius: 100px;
  font-size: 13px;
  font-weight: 500;
  text-decoration: none;
  transition: all 0.2s;
}

.nav-cta:hover { background: #d4732d; transform: translateY(-1px); }

.hero-content {
  max-width: 680px;
  text-align: center;
  position: relative;
  z-index: 1;
  animation: fadeUp 0.8s ease forwards;
}

@keyframes fadeUp {
  from { opacity:0; transform:translateY(30px); }
  to { opacity:1; transform:translateY(0); }
}

.hero-badge {
  display: inline-block;
  background: rgba(196,98,45,0.2);
  border: 1px solid rgba(196,98,45,0.4);
  color: var(--accent2);
  padding: 6px 16px;
  border-radius: 100px;
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 1.5px;
  text-transform: uppercase;
  margin-bottom: 24px;
}

.hero h1 {
  font-family: 'Fraunces', serif;
  font-size: clamp(36px, 7vw, 64px);
  line-height: 1.1;
  color: white;
  margin-bottom: 20px;
  font-weight: 600;
}

.hero h1 em {
  font-style: italic;
  color: var(--accent2);
}

.hero p {
  font-size: 18px;
  color: rgba(255,255,255,0.7);
  line-height: 1.7;
  margin-bottom: 40px;
  font-weight: 300;
}

.hero-buttons {
  display: flex;
  gap: 12px;
  justify-content: center;
  flex-wrap: wrap;
}

.btn-primary {
  background: var(--accent);
  color: white;
  padding: 16px 32px;
  border-radius: 100px;
  font-size: 15px;
  font-weight: 500;
  text-decoration: none;
  transition: all 0.2s;
  box-shadow: 0 8px 32px rgba(196,98,45,0.4);
}

.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 12px 40px rgba(196,98,45,0.5); }

.btn-secondary {
  background: rgba(255,255,255,0.1);
  color: white;
  padding: 16px 32px;
  border-radius: 100px;
  font-size: 15px;
  font-weight: 500;
  text-decoration: none;
  border: 1px solid rgba(255,255,255,0.2);
  transition: all 0.2s;
}

.btn-secondary:hover { background: rgba(255,255,255,0.15); }

.hero-stats {
  display: flex;
  gap: 40px;
  justify-content: center;
  margin-top: 60px;
  flex-wrap: wrap;
}

.stat {
  text-align: center;
  animation: fadeUp 0.8s ease forwards;
}

.stat-num {
  font-family: 'Fraunces', serif;
  font-size: 36px;
  color: var(--accent2);
  font-weight: 700;
}

.stat-label {
  font-size: 12px;
  color: rgba(255,255,255,0.5);
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-top: 4px;
}

/* ── SECTIONS ── */
section {
  padding: 80px 24px;
  max-width: 900px;
  margin: 0 auto;
}

.section-label {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--accent);
  margin-bottom: 12px;
}

.section-title {
  font-family: 'Fraunces', serif;
  font-size: clamp(28px, 5vw, 44px);
  line-height: 1.2;
  color: var(--brown);
  margin-bottom: 20px;
  font-weight: 600;
}

.section-title em {
  font-style: italic;
  color: var(--accent);
}

.section-text {
  font-size: 17px;
  line-height: 1.8;
  color: var(--text2);
  max-width: 640px;
}

/* ── PROBLEM ── */
.problem-section {
  background: var(--warm);
  padding: 80px 24px;
}

.problem-inner {
  max-width: 900px;
  margin: 0 auto;
}

.problem-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
  margin-top: 40px;
}

.problem-card {
  background: white;
  border-radius: 20px;
  padding: 28px;
  border: 1px solid var(--border);
  transition: transform 0.2s;
}

.problem-card:hover { transform: translateY(-4px); }

.problem-icon { font-size: 32px; margin-bottom: 16px; }

.problem-card h3 {
  font-family: 'Fraunces', serif;
  font-size: 20px;
  color: var(--brown);
  margin-bottom: 10px;
  font-weight: 600;
}

.problem-card p {
  font-size: 14px;
  line-height: 1.7;
  color: var(--text2);
}

/* ── WARNING BOX ── */
.warning-box {
  background: rgba(193,18,31,0.06);
  border: 1px solid rgba(193,18,31,0.2);
  border-radius: 16px;
  padding: 24px 28px;
  margin: 40px 0;
  display: flex;
  gap: 16px;
  align-items: flex-start;
}

.warning-icon { font-size: 28px; flex-shrink: 0; }

.warning-text h4 {
  font-family: 'Fraunces', serif;
  font-size: 18px;
  color: var(--red);
  margin-bottom: 8px;
}

.warning-text p {
  font-size: 14px;
  line-height: 1.7;
  color: var(--text2);
}

/* ── COMPARISON ── */
.comparison {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-top: 40px;
}

.comp-card {
  border-radius: 20px;
  padding: 28px;
}

.comp-bad {
  background: rgba(193,18,31,0.05);
  border: 1px solid rgba(193,18,31,0.15);
}

.comp-good {
  background: rgba(45,106,79,0.05);
  border: 1px solid rgba(45,106,79,0.2);
}

.comp-label {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  margin-bottom: 16px;
}

.comp-bad .comp-label { color: var(--red); }
.comp-good .comp-label { color: var(--green); }

.comp-card h3 {
  font-family: 'Fraunces', serif;
  font-size: 22px;
  margin-bottom: 12px;
}

.comp-bad h3 { color: var(--red); }
.comp-good h3 { color: var(--green); }

.comp-list { list-style: none; }

.comp-list li {
  font-size: 14px;
  line-height: 1.6;
  color: var(--text2);
  padding: 6px 0;
  border-bottom: 1px solid var(--border);
  display: flex;
  gap: 8px;
}

.comp-list li:last-child { border-bottom: none; }

/* ── SOLUTIONS ── */
.solutions-section { background: var(--cream); }

.solution-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
  margin-top: 40px;
}

.solution-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  border: 1px solid var(--border);
  text-align: center;
  transition: all 0.2s;
}

.solution-card:hover {
  border-color: var(--green2);
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(45,106,79,0.1);
}

.solution-emoji { font-size: 36px; margin-bottom: 12px; }

.solution-card h3 {
  font-family: 'Fraunces', serif;
  font-size: 16px;
  color: var(--brown);
  margin-bottom: 8px;
  font-weight: 600;
}

.solution-card p {
  font-size: 13px;
  line-height: 1.6;
  color: var(--text2);
}

/* ── PRODUCT ── */
.product-section {
  background: var(--brown);
  padding: 80px 24px;
}

.product-inner {
  max-width: 900px;
  margin: 0 auto;
}

.product-inner .section-title { color: white; }
.product-inner .section-label { color: var(--accent2); }

.product-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-top: 40px;
}

.product-card {
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 32px;
  transition: all 0.2s;
}

.product-card:hover {
  background: rgba(255,255,255,0.1);
  transform: translateY(-4px);
}

.product-card.featured {
  background: var(--accent);
  border-color: var(--accent);
  grid-column: span 2;
}

.product-img {
  width: 100%;
  height: 200px;
  background: rgba(255,255,255,0.1);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 64px;
  margin-bottom: 20px;
  overflow: hidden;
}

.product-img img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  padding: 16px;
}

.product-name {
  font-family: 'Fraunces', serif;
  font-size: 22px;
  color: white;
  margin-bottom: 8px;
  font-weight: 600;
}

.product-desc {
  font-size: 14px;
  color: rgba(255,255,255,0.65);
  line-height: 1.6;
  margin-bottom: 20px;
}

.product-price {
  font-family: 'Fraunces', serif;
  font-size: 32px;
  color: var(--accent2);
  margin-bottom: 4px;
}

.product-card.featured .product-price { color: white; }

.product-price-sub {
  font-size: 13px;
  color: rgba(255,255,255,0.5);
  margin-bottom: 20px;
}

.product-features {
  list-style: none;
  margin-bottom: 24px;
}

.product-features li {
  font-size: 13px;
  color: rgba(255,255,255,0.7);
  padding: 6px 0;
  display: flex;
  gap: 8px;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}

.product-features li:last-child { border-bottom: none; }

.btn-buy {
  width: 100%;
  padding: 14px;
  border-radius: 12px;
  border: none;
  font-family: 'DM Sans', sans-serif;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  text-decoration: none;
  display: block;
  text-align: center;
}

.btn-buy-primary {
  background: white;
  color: var(--brown);
}

.btn-buy-primary:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.2); }

.btn-buy-secondary {
  background: rgba(255,255,255,0.1);
  color: white;
  border: 1px solid rgba(255,255,255,0.2);
}

.btn-buy-secondary:hover { background: rgba(255,255,255,0.15); }

/* ── FAQ ── */
.faq-section { background: var(--warm); padding: 80px 24px; }
.faq-inner { max-width: 700px; margin: 0 auto; }

.faq-list { margin-top: 40px; display: flex; flex-direction: column; gap: 12px; }

.faq-item {
  background: white;
  border-radius: 16px;
  border: 1px solid var(--border);
  overflow: hidden;
}

.faq-q {
  padding: 20px 24px;
  font-size: 16px;
  font-weight: 500;
  color: var(--brown);
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  user-select: none;
}

.faq-q:hover { background: var(--warm); }

.faq-icon { font-size: 20px; transition: transform 0.2s; color: var(--accent); }
.faq-item.open .faq-icon { transform: rotate(45deg); }

.faq-a {
  padding: 0 24px;
  max-height: 0;
  overflow: hidden;
  transition: all 0.3s ease;
  font-size: 14px;
  line-height: 1.7;
  color: var(--text2);
}

.faq-item.open .faq-a {
  max-height: 300px;
  padding: 0 24px 20px;
}

/* ── CTA ── */
.cta-section {
  background: linear-gradient(135deg, var(--accent) 0%, #a0522d 100%);
  padding: 80px 24px;
  text-align: center;
}

.cta-section h2 {
  font-family: 'Fraunces', serif;
  font-size: clamp(28px, 5vw, 44px);
  color: white;
  margin-bottom: 16px;
  font-weight: 600;
}

.cta-section p {
  font-size: 17px;
  color: rgba(255,255,255,0.8);
  margin-bottom: 36px;
  max-width: 500px;
  margin-left: auto;
  margin-right: auto;
}

.btn-cta {
  background: white;
  color: var(--accent);
  padding: 18px 40px;
  border-radius: 100px;
  font-size: 16px;
  font-weight: 600;
  text-decoration: none;
  display: inline-block;
  transition: all 0.2s;
  box-shadow: 0 8px 32px rgba(0,0,0,0.2);
}

.btn-cta:hover { transform: translateY(-3px); box-shadow: 0 12px 40px rgba(0,0,0,0.25); }

/* ── FOOTER ── */
footer {
  background: var(--brown);
  padding: 40px 24px;
  text-align: center;
}

footer p {
  font-size: 13px;
  color: rgba(255,255,255,0.4);
  line-height: 1.8;
}

footer .footer-logo {
  font-family: 'Fraunces', serif;
  font-size: 22px;
  color: var(--accent2);
  margin-bottom: 16px;
}

/* ── RESPONSIVE ── */
@media (max-width: 600px) {
  .comparison { grid-template-columns: 1fr; }
  .product-grid { grid-template-columns: 1fr; }
  .product-card.featured { grid-column: span 1; }
  .hero-stats { gap: 24px; }
}
</style>
</head>
<body>

<!-- NAV -->
<nav class="nav">
  <div class="nav-logo">InsuliiniCheck</div>
  <a href="#tilaa" class="nav-cta">Tilaa nyt</a>
</nav>

<!-- HERO -->
<div class="hero">
  <div class="hero-content">
    <div class="hero-badge">🩸 Uusi kotimittauslaite</div>
    <h1>Mittaa insuliinisi <em>ennen</em> kuin on liian myöhäistä</h1>
    <p>Lääkärit mittaavat vain verensokeria. Mutta insuliini kertoo totuuden — jopa 10 vuotta ennen diabetesta. Nyt voit mitata sen kotona.</p>
    <div class="hero-buttons">
      <a href="#tilaa" class="btn-primary">🛒 Tilaa mittauslaite</a>
      <a href="#miksi" class="btn-secondary">Lue lisää</a>
    </div>
    <div class="hero-stats">
      <div class="stat">
        <div class="stat-num">1/3</div>
        <div class="stat-label">Suomalaisista</div>
        <div style="font-size:11px;color:rgba(255,255,255,0.4);margin-top:2px;">insuliiniresistenssiä</div>
      </div>
      <div class="stat">
        <div class="stat-num">10v</div>
        <div class="stat-label">Ennen diabetesta</div>
        <div style="font-size:11px;color:rgba(255,255,255,0.4);margin-top:2px;">kehittyy hiljalleen</div>
      </div>
      <div class="stat">
        <div class="stat-num">95%</div>
        <div class="stat-label">Ehkäistävissä</div>
        <div style="font-size:11px;color:rgba(255,255,255,0.4);margin-top:2px;">oikeilla toimilla</div>
      </div>
    </div>
  </div>
</div>

<!-- PROBLEM -->
<div class="problem-section" id="miksi">
  <div class="problem-inner">
    <div class="section-label">Ongelma</div>
    <h2 class="section-title">Miksi sokerin mittaus <em>ei riitä?</em></h2>
    <p class="section-text">Verensokeri nousee vasta kun haima on jo ylikuormittunut vuosia. Insuliini sen sijaan alkaa nousta jo kauan ennen — mutta kukaan ei mittaa sitä.</p>

    <div class="warning-box">
      <div class="warning-icon">⚠️</div>
      <div class="warning-text">
        <h4>Tiedätkö tämän?</h4>
        <p>Voit olla täysin "normaali" sokeritesteissä mutta silti kärsitä vakavasta insuliiniresistenssistä vuosia — ja tietämättäsi kehittää tyypin 2 diabetesta.</p>
      </div>
    </div>

    <div class="problem-grid">
      <div class="problem-card">
        <div class="problem-icon">🍬</div>
        <h3>Insuliiniresistenssi</h3>
        <p>Solut lakkaavat reagoimasta insuliiniin. Haima pumppaa enemmän insuliinia — verensokeri pysyy normaalina, mutta vahinko kasvaa.</p>
      </div>
      <div class="problem-card">
        <div class="problem-icon">📈</div>
        <h3>Hiljainen kehitys</h3>
        <p>Ei oireita vuosiin. Väsymys, ylipaino ja keskivartalolihavuus voivat olla merkkejä — mutta ne ohitetaan usein.</p>
      </div>
      <div class="problem-card">
        <div class="problem-icon">🏥</div>
        <h3>Lääkäri ei mittaa</h3>
        <p>Rutiinitesteissä mitataan vain verensokeri ja HbA1c. Insuliinia ei mitata — vaikka se antaisi varhaisen varoituksen.</p>
      </div>
    </div>
  </div>
</div>

<!-- COMPARISON -->
<section>
  <div class="section-label">Vertailu</div>
  <h2 class="section-title">Sokeri vs. <em>Insuliini</em></h2>
  <p class="section-text">Katso miksi insuliinitesti on ylivoimainen varhaisen tunnistamisen väline.</p>

  <div class="comparison">
    <div class="comp-card comp-bad">
      <div class="comp-label">❌ Pelkkä sokeri</div>
      <h3>Liian myöhään</h3>
      <ul class="comp-list">
        <li>🔴 Nousee vasta kun haima on ylikuormittunut</li>
        <li>🔴 Ei kerro insuliiniresistenssistä</li>
        <li>🔴 Näyttää "normaalin" vuosia liian kauan</li>
        <li>🔴 Diagnoosi tulee liian myöhään</li>
      </ul>
    </div>
    <div class="comp-card comp-good">
      <div class="comp-label">✅ Insuliinitesti</div>
      <h3>Varhainen varoitus</h3>
      <ul class="comp-list">
        <li>🟢 Paljastaa resistenssin jopa 10 v. ennen</li>
        <li>🟢 Näyttää kuinka kovasti haima työskentelee</li>
        <li>🟢 Mahdollistaa ajoissa puuttumisen</li>
        <li>🟢 Nyt mitattavissa kotona</li>
      </ul>
    </div>
  </div>
</section>

<!-- SOLUTIONS -->
<div class="solutions-section">
  <section>
    <div class="section-label">Ratkaisu</div>
    <h2 class="section-title">Miten <em>korjata</em> insuliiniresistenssi?</h2>
    <p class="section-text">Hyvä uutinen: insuliiniresistenssi on useimmiten täysin ehkäistävissä ja korjattavissa. Nämä neljä asiaa tekevät suurimman eron.</p>

    <div class="solution-grid">
      <div class="solution-card">
        <div class="solution-emoji">🥗</div>
        <h3>Ruokavalio</h3>
        <p>Vähemmän nopeita hiilihydraatteja, enemmän proteiinia ja hyviä rasvoja. Välimeren ruokavalio toimii parhaiten.</p>
      </div>
      <div class="solution-card">
        <div class="solution-emoji">🏃</div>
        <h3>Liikunta</h3>
        <p>Lihakset käyttävät sokeria ilman insuliinia. Jo 30 min/päivä parantaa insuliiniherkkyyttä merkittävästi.</p>
      </div>
      <div class="solution-card">
        <div class="solution-emoji">😴</div>
        <h3>Uni ja stressi</h3>
        <p>Univaje ja krooninen stressi nostavat kortisolia, joka heikentää insuliiniherkkyyttä suoraan.</p>
      </div>
      <div class="solution-card">
        <div class="solution-emoji">💊</div>
        <h3>Lääkitys</h3>
        <p>Tarvittaessa lääkäri voi määrätä esim. metformiinin, joka parantaa insuliiniherkkyyttä tehokkaasti.</p>
      </div>
      <div class="solution-card">
        <div class="solution-emoji">⚖️</div>
        <h3>Painonhallinta</h3>
        <p>Jo 5–10% painonlasku parantaa insuliiniherkkyyttä huomattavasti, erityisesti vyötärön seudulta.</p>
      </div>
      <div class="solution-card">
        <div class="solution-emoji">📊</div>
        <h3>Seuranta</h3>
        <p>Mittaa insuliinisi säännöllisesti. Näet konkreettisesti miten elämäntapamuutokset vaikuttavat.</p>
      </div>
    </div>
  </section>
</div>

<!-- PRODUCT -->
<div class="product-section" id="tilaa">
  <div class="product-inner">
    <div class="section-label">Tuotteet</div>
    <h2 class="section-title">Tilaa InsuliiniCheck</h2>

    <div class="product-grid">
      <!-- Featured: Laite -->
      <div class="product-card featured">
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center;">
          <div>
            <div class="product-img" id="deviceImage">
              📱
            </div>
          </div>
          <div>
            <div style="font-size:11px;color:rgba(255,255,255,0.6);text-transform:uppercase;letter-spacing:1.5px;margin-bottom:8px;">⭐ Suosituimmat</div>
            <div class="product-name">InsuliiniCheck Laite</div>
            <div class="product-desc">Ammattitason insuliinimittaus kotona. Pieni kuin puhelin, tarkka kuin laboratoriomittaus.</div>
            <div class="product-price">399 €</div>
            <div class="product-price-sub">Sisältää 5 testiä • Kerta-investointi</div>
            <ul class="product-features">
              <li>✓ Laboratoriotasoinen tarkkuus</li>
              <li>✓ Tulos 15 minuutissa</li>
              <li>✓ Helppo käyttää kotona</li>
              <li>✓ Ei tarvita lähetteitä</li>
            </ul>
            <a href="mailto:info@insuliinicheck.fi?subject=Tilaus: InsuliiniCheck Laite" class="btn-buy btn-buy-primary">🛒 Tilaa laite — 399 €</a>
          </div>
        </div>
      </div>

      <!-- Testit -->
      <div class="product-card">
        <div class="product-img">🧪</div>
        <div class="product-name">Insuliinitesti</div>
        <div class="product-desc">Yksittäinen insuliinitesti laitteellesi. Tulokset 15 min.</div>
        <div class="product-price">15 €</div>
        <div class="product-price-sub">per testi • min. 5 kpl</div>
        <ul class="product-features">
          <li>✓ Nopea ja helppo</li>
          <li>✓ Pienestä verinäytteestä</li>
          <li>✓ Tulkintaohje mukana</li>
        </ul>
        <a href="mailto:info@insuliinicheck.fi?subject=Tilaus: Insuliinitestit" class="btn-buy btn-buy-secondary">Tilaa testejä</a>
      </div>

      <!-- Paketti -->
      <div class="product-card">
        <div class="product-img">📦</div>
        <div class="product-name">Vuosipaketti</div>
        <div class="product-desc">Laite + 12 testiä. Mittaa kerran kuukaudessa ja seuraa kehitystä.</div>
        <div class="product-price">549 €</div>
        <div class="product-price-sub">Säästät 30 € • Suositellaan</div>
        <ul class="product-features">
          <li>✓ Laite + 12 testiä</li>
          <li>✓ Seurantaohjelma</li>
          <li>✓ Asiantuntijatuki</li>
        </ul>
        <a href="mailto:info@insuliinicheck.fi?subject=Tilaus: Vuosipaketti" class="btn-buy btn-buy-secondary">Tilaa vuosipaketti</a>
      </div>
    </div>
  </div>
</div>

<!-- FAQ -->
<div class="faq-section">
  <div class="faq-inner">
    <div class="section-label">UKK</div>
    <h2 class="section-title">Usein kysytyt <em>kysymykset</em></h2>

    <div class="faq-list">
      <div class="faq-item">
        <div class="faq-q" onclick="toggleFaq(this)">
          Kenelle insuliinitesti sopii?
          <span class="faq-icon">+</span>
        </div>
        <div class="faq-a">Kaikille aikuisille, erityisesti jos sinulla on ylipaino, väsymystä, makeanhimo tai diabetesta suvussa. Testi sopii myös ennaltaehkäisevään seurantaan täysin terveille.</div>
      </div>
      <div class="faq-item">
        <div class="faq-q" onclick="toggleFaq(this)">
          Tarvitseeko lääkärin lähetteen?
          <span class="faq-icon">+</span>
        </div>
        <div class="faq-a">Ei tarvita. Voit tilata laitteen ja testit suoraan meiltä ja testata kotona. Suosittelemme kuitenkin keskustelemaan tuloksista lääkärin kanssa.</div>
      </div>
      <div class="faq-item">
        <div class="faq-q" onclick="toggleFaq(this)">
          Kuinka tarkka kotimittaus on?
          <span class="faq-icon">+</span>
        </div>
        <div class="faq-a">Laite on laboratoriotasoinen ja sertifioitu. Tarkkuus on verrattavissa sairaalan laboratoriotuloksiin. Tulos on valmis 15 minuutissa.</div>
      </div>
      <div class="faq-item">
        <div class="faq-q" onclick="toggleFaq(this)">
          Mitä normaalit insuliiniarvot ovat?
          <span class="faq-icon">+</span>
        </div>
        <div class="faq-a">Paastoinsuliini alle 10 mIU/L on hyvä. 10–25 viittaa alkavaan resistenssiin. Yli 25 mIU/L on selkeä merkki insuliiniresistenssistä. Jokaisen testin mukana tulee tulkintaohje.</div>
      </div>
      <div class="faq-item">
        <div class="faq-q" onclick="toggleFaq(this)">
          Kuinka usein pitäisi mitata?
          <span class="faq-icon">+</span>
        </div>
        <div class="faq-a">Aloitustilanteen kartoitukseen kerran. Elämäntapamuutosten seurannassa 1–3 kuukauden välein on sopiva tahti. Vuosipaketissa saat 12 testiä — eli yksi per kuukausi.</div>
      </div>
    </div>
  </div>
</div>

<!-- CTA -->
<div class="cta-section">
  <h2>Ota terveytesi haltuun tänään</h2>
  <p>Älä odota lääkärin diagnoosta. Mittaa insuliinisi kotona ja tiedä missä mennään.</p>
  <a href="#tilaa" class="btn-cta">🛒 Tilaa InsuliiniCheck</a>
</div>

<!-- FOOTER -->
<footer>
  <div class="footer-logo">InsuliiniCheck</div>
  <p>
    info@insuliinicheck.fi<br>
    © 2026 InsuliiniCheck.fi — Kaikki oikeudet pidätetään<br>
    <small>Tämä sivusto ei korvaa lääkärin neuvontaa. Keskustele tuloksista terveydenhuollon ammattilaisen kanssa.</small>
  </p>
</footer>

<script>
function toggleFaq(el) {
  const item = el.parentElement;
  item.classList.toggle('open');
}

// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    e.preventDefault();
    const target = document.querySelector(a.getAttribute('href'));
    if (target) target.scrollIntoView({ behavior: 'smooth' });
  });
});
</script>

</body>
</html>
