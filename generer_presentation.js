const PptxGenJS = require("pptxgenjs");

let pres = new PptxGenJS();
pres.layout = "LAYOUT_16x9";
pres.author = "Mahboub Marouane & Abderahim Farahi";
pres.company = "ENSET Mohammedia";
pres.subject = "Comparaison de Métaheuristiques TSP";
pres.title = "Projet TSP - 8 Algorithmes";

// ─── PALETTE: Deep Ocean (ALL DARK) ───────────────────────────
const C = {
  navy:    "0A1628",   // dominant dark background
  ink:     "111D35",   // slightly lighter dark panel
  ocean:   "0E5E8A",   // mid-tone blue
  teal:    "00A896",   // accent – key highlights
  gold:    "F5A623",   // accent – important callouts
  coral:   "E05263",   // accent – warnings / contrast
  sky:     "7EC8E3",   // light text on dark
  white:   "FFFFFF",
  muted:   "8A9BB5",   // muted body text on dark
  panel:   "162035",   // card background on dark slides
};

const sh = () => ({ type:"outer", blur:8, offset:3, color:"000000", opacity:0.12, angle:135 });

// ══════════════════════════════════════════════════════════════
// SLIDE 1 – TITLE
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:0.18, h:5.625, fill:{color:C.teal}, line:{type:"none"}
  });

  s.addShape(pres.shapes.OVAL, {
    x:7.2, y:-2.0, w:5.5, h:5.5,
    fill:{color:C.ocean, transparency:78}, line:{type:"none"}
  });
  s.addShape(pres.shapes.OVAL, {
    x:8.0, y:-1.0, w:3.8, h:3.8,
    fill:{color:C.teal, transparency:88}, line:{type:"none"}
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.55, y:0.7, w:2.4, h:0.32,
    fill:{color:C.teal}, line:{type:"none"}
  });
  s.addText("MASTER SDIA/GESII · 2025-2026", {
    x:0.55, y:0.69, w:2.4, h:0.34,
    fontSize:9, bold:true, color:C.navy, align:"center", margin:0, charSpacing:1.5
  });

  s.addText("Comparaison de", {
    x:0.5, y:1.25, w:8.5, h:0.95,
    fontSize:58, bold:true, color:C.white, fontFace:"Calibri"
  });
  s.addText("Métaheuristiques", {
    x:0.5, y:2.1, w:8.5, h:0.95,
    fontSize:58, bold:true, color:C.teal, fontFace:"Calibri"
  });

  s.addText("Problème du Voyageur de Commerce (TSP)", {
    x:0.55, y:3.15, w:7, h:0.5,
    fontSize:20, color:C.sky, fontFace:"Calibri"
  });

  const stats = [
    { n:"8",   l:"Algorithmes" },
    { n:"3",   l:"Instances" },
    { n:"720", l:"Exécutions" },
  ];
  stats.forEach((st, i) => {
    const bx = 0.55 + i * 2.7;
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:3.9, w:2.3, h:1.1,
      fill:{color:C.panel}, line:{color:C.ocean, width:1}
    });
    s.addText(st.n, {
      x:bx, y:3.95, w:2.3, h:0.55,
      fontSize:36, bold:true, color:C.gold, align:"center"
    });
    s.addText(st.l, {
      x:bx, y:4.45, w:2.3, h:0.3,
      fontSize:12, color:C.muted, align:"center"
    });
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.25, w:10, h:0.375,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("Mahboub Marouane & Abderahim Farahi   ·   ENSET Mohammedia   ·   Encadrant: Prof. MESTARI", {
    x:0, y:5.25, w:10, h:0.375,
    fontSize:11, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 2 – LE PROBLÈME TSP
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });

  s.addText("01", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });

  s.addText("Le Problème TSP", {
    x:0.5, y:0.18, w:7, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  const cards = [
    {
      color: C.ocean,
      icon: "NP",
      title: "NP-Difficile",
      body: "Trouver le plus court chemin visitant chaque ville exactement une fois et retournant au point de départ.",
    },
    {
      color: C.teal,
      icon: "AP",
      title: "Applications",
      body: "Logistique & transport · Circuits électroniques · Séquençage ADN · Planification robotique",
    },
    {
      color: C.gold,
      icon: "PR",
      title: "Notre Protocole",
      body: "8 métaheuristiques · 3 instances (20, 50, 80 villes) · 30 runs / algo · 720 exécutions totales",
    }
  ];

  cards.forEach((c, i) => {
    const bx = 0.4 + i * 3.1;
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:1.0, w:2.85, h:4.2,
      fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:1.0, w:2.85, h:0.55,
      fill:{color:c.color}, line:{type:"none"}
    });
    s.addShape(pres.shapes.OVAL, {
      x:bx+0.15, y:0.75, w:0.7, h:0.7,
      fill:{color:c.color}, line:{type:"none"}, shadow:sh()
    });
    s.addText(c.icon, {
      x:bx+0.15, y:0.75, w:0.7, h:0.7,
      fontSize:11, bold:true, color:C.white, align:"center", valign:"middle"
    });
    s.addText(c.title, {
      x:bx+0.15, y:1.65, w:2.55, h:0.45,
      fontSize:17, bold:true, color:C.white
    });
    s.addText(c.body, {
      x:bx+0.15, y:2.18, w:2.55, h:2.8,
      fontSize:13, color:C.muted, valign:"top"
    });
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 3 – 8 ALGORITHMES
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.gold}, line:{type:"none"}
  });

  s.addText("02", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("8 Métaheuristiques Implémentées", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addText("Algorithmes Classiques", {
    x:0.5, y:0.95, w:4.3, h:0.38,
    fontSize:16, bold:true, color:C.sky
  });
  s.addText("Algorithmes Avancés ★", {
    x:5.2, y:0.95, w:4.3, h:0.38,
    fontSize:16, bold:true, color:C.gold
  });

  const left = [
    { num:"01", name:"HC Best",        desc:"Meilleure amélioration locale",     col:C.sky   },
    { num:"02", name:"HC First",       desc:"1ère amélioration locale",           col:C.sky   },
    { num:"03", name:"HCMD",           desc:"Multi-départ (10 runs)",             col:C.sky   },
    { num:"04", name:"Recuit Simulé",  desc:"Acceptation probabiliste T°",        col:C.teal  },
  ];
  const right = [
    { num:"05", name:"Tabou",   desc:"Mémoire des mouvements récents",   col:C.gold  },
    { num:"06", name:"GRASP",   desc:"Construction gloutonne + LS",      col:C.gold  },
    { num:"07", name:"VNS",     desc:"Voisinages variables imbriqués",   col:C.coral },
    { num:"08", name:"ILS",     desc:"Recherche locale itérée",          col:C.coral },
  ];

  const drawAlgoRow = (items, startX) => {
    items.forEach((a, i) => {
      const by = 1.5 + i * 0.95;
      s.addShape(pres.shapes.RECTANGLE, {
        x:startX, y:by, w:4.3, h:0.78,
        fill:{color:C.panel}, line:{color:C.ink, width:1}
      });
      s.addShape(pres.shapes.RECTANGLE, {
        x:startX, y:by, w:0.42, h:0.78,
        fill:{color:a.col}, line:{type:"none"}
      });
      s.addText(a.num, {
        x:startX, y:by, w:0.42, h:0.78,
        fontSize:12, bold:true, color:C.navy, align:"center", valign:"middle"
      });
      s.addText(a.name, {
        x:startX+0.52, y:by+0.06, w:3.65, h:0.32,
        fontSize:15, bold:true, color:C.white
      });
      s.addText(a.desc, {
        x:startX+0.52, y:by+0.38, w:3.65, h:0.28,
        fontSize:11.5, color:C.muted
      });
    });
  };

  drawAlgoRow(left, 0.5);
  drawAlgoRow(right, 5.2);

  s.addShape(pres.shapes.LINE, {
    x:4.95, y:1.0, w:0, h:4.35,
    line:{color:C.ocean, width:1}
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 4 – INSTANCE A (20 villes)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });

  s.addText("03", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });

  s.addText("Instance A — 20 villes", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:9.2, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
  });

  s.addImage({
    path: "code/resultats/Instance_A_comparaison.png",
    x: 0.5,
    y: 1.05,
    w: 9.0,
    h: 3.95
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 5 – INSTANCE B (50 villes)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.gold}, line:{type:"none"}
  });

  s.addText("04", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Instance B — 50 villes", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:9.2, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
  });

  s.addImage({
    path: "code/resultats/Instance_B_comparaison.png",
    x: 0.5,
    y: 1.05,
    w: 9.0,
    h: 3.95
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 6 – INSTANCE C (80 villes)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.coral}, line:{type:"none"}
  });

  s.addText("05", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Instance C — 80 villes", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:9.2, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
  });

  s.addImage({
    path: "code/resultats/Instance_C_comparaison.png",
    x: 0.5,
    y: 1.05,
    w: 9.0,
    h: 3.95
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 7 – ANALYSE COMPARATIVE (explanation slide)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.ocean}, line:{type:"none"}
  });
  s.addText("06", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Analyse Comparative", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  // Key findings cards
  const findings = [
    { 
      title: "Meilleur Algorithme Global",
      value: "GRASP",
      detail: "Gagne sur 2/3 instances avec la meilleure qualité moyenne",
      color: C.gold
    },
    { 
      title: "Plus Rapide",
      value: "Recuit Simulé",
      detail: "0.002 - 0.007 secondes par exécution",
      color: C.teal
    },
    { 
      title: "Plus Robuste",
      value: "GRASP",
      detail: "Écart-type le plus faible sur toutes les instances",
      color: C.coral
    },
    { 
      title: "Découverte Surprenante",
      value: "HC First > HC Best",
      detail: "Contre-intuitif : première amélioration bat meilleure amélioration",
      color: C.sky
    }
  ];

  findings.forEach((f, i) => {
    const row = Math.floor(i / 2);
    const col = i % 2;
    const bx = 0.5 + col * 4.8;
    const by = 1.2 + row * 2.0;

    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:by, w:4.5, h:1.7,
      fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
    });

    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:by, w:4.5, h:0.45,
      fill:{color:f.color}, line:{type:"none"}
    });

    s.addText(f.title, {
      x:bx+0.15, y:by+0.08, w:4.2, h:0.3,
      fontSize:14, bold:true, color:C.navy, valign:"middle"
    });

    s.addText(f.value, {
      x:bx+0.15, y:by+0.6, w:4.2, h:0.5,
      fontSize:22, bold:true, color:C.white
    });

    s.addText(f.detail, {
      x:bx+0.15, y:by+1.15, w:4.2, h:0.45,
      fontSize:12, color:C.muted
    });
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 8 – RADAR CHART
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });
  s.addText("07", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Analyse Multi-Critères", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:9.2, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
  });

  s.addImage({
    path: "code/resultats/radar_chart.png",
    x: 0.5,
    y: 1.05,
    w: 9.0,
    h: 3.95
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 9 – TEMPS vs QUALITÉ
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.gold}, line:{type:"none"}
  });
  s.addText("08", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Compromis Temps vs Qualité", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:9.2, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
  });

  s.addImage({
    path: "code/resultats/temps_vs_qualite.png",
    x: 0.5,
    y: 1.05,
    w: 9.0,
    h: 3.95
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 10 – HEATMAP PERFORMANCES
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.coral}, line:{type:"none"}
  });
  s.addText("09", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Heatmap des Performances", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:9.2, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
  });

  s.addImage({
    path: "code/resultats/heatmap_performances.png",
    x: 0.5,
    y: 1.05,
    w: 9.0,
    h: 3.95
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 11 – RECOMMANDATIONS
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });
  s.addText("10", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Recommandations Pratiques", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  const recs = [
    { ctx:"Petites instances  (≤20 villes)",  algo:"Tabou ou GRASP",  why:"Qualité maximale, temps acceptable",       col:C.ocean },
    { ctx:"Instances moyennes (50 villes)",  algo:"GRASP ou ILS",    why:"Meilleur rapport qualité/temps",            col:C.teal  },
    { ctx:"Grandes instances  (≥80 villes)", algo:"GRASP ou VNS",    why:"Robustesse et scalabilité supérieures",     col:C.gold  },
    { ctx:"Contrainte de temps forte",       algo:"Recuit Simulé",   why:"100× plus rapide, qualité honorable",       col:C.coral },
  ];

  recs.forEach((r, i) => {
    const ry = 1.1 + i * 1.0;
    s.addShape(pres.shapes.RECTANGLE, {
      x:0.4, y:ry, w:9.2, h:0.82,
      fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x:0.4, y:ry, w:0.08, h:0.82,
      fill:{color:r.col}, line:{type:"none"}
    });
    s.addText(r.ctx, {
      x:0.65, y:ry+0.06, w:3.8, h:0.32,
      fontSize:14, bold:true, color:C.white
    });
    s.addText(r.why, {
      x:0.65, y:ry+0.42, w:3.8, h:0.28,
      fontSize:12, color:C.muted
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x:4.55, y:ry+0.28, w:0.5, h:0.26,
      fill:{color:r.col}, line:{type:"none"}
    });
    s.addText("→", {
      x:4.55, y:ry+0.26, w:0.5, h:0.3,
      fontSize:16, bold:true, color:C.white, align:"center"
    });
    s.addText(r.algo, {
      x:5.2, y:ry+0.12, w:4.2, h:0.58,
      fontSize:24, bold:true, color:r.col, valign:"middle"
    });
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 12 – MERCI (NO SCORE)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.OVAL, {
    x:-1.5, y:2.5, w:6, h:6,
    fill:{color:C.ocean, transparency:85}, line:{type:"none"}
  });
  s.addShape(pres.shapes.OVAL, {
    x:6.5, y:-1.5, w:5, h:5,
    fill:{color:C.teal, transparency:88}, line:{type:"none"}
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });

  s.addText("Merci pour votre attention!", {
    x:1, y:1.8, w:8, h:1,
    fontSize:48, bold:true, color:C.white, align:"center"
  });

  s.addText("Questions?", {
    x:1, y:2.9, w:8, h:0.6,
    fontSize:32, color:C.sky, align:"center"
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:4.8, w:10, h:0.85,
    fill:{color:C.panel}, line:{type:"none"}
  });
  
  s.addText([
    { text: "Mahboub Marouane & Abderahim Farahi\n", options: { fontSize: 16, color: C.white, bold: true } },
    { text: "Master SDIA/GESII • ENSET Mohammedia\n", options: { fontSize: 13, color: C.muted } },
    { text: "Encadrant: Prof. MESTARI • Année 2025-2026", options: { fontSize: 13, color: C.muted } }
  ], {
    x:1, y:4.85, w:8, h:0.75,
    align:"center"
  });
}

// ── SAVE ──────────────────────────────────────────────────────
pres.writeFile({ fileName: "presentation_tsp_premium.pptx" })
  .then(() => console.log("✅ Done: presentation_tsp_premium.pptx"))
  .catch(err => console.error("❌ Error:", err));
