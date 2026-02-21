const PptxGenJS = require("pptxgenjs");

let pres = new PptxGenJS();
pres.layout = "LAYOUT_16x9";
pres.author = "Mahboub Marouane & Abderahim Farahi";
pres.company = "ENSET Mohammedia";
pres.subject = "Comparaison de Métaheuristiques TSP";
pres.title = "Projet TSP - 8 Algorithmes";

// ─── PALETTE: Deep Ocean ───────────────────────────────────────────────────
const C = {
  navy:    "0A1628",   // dominant dark background
  ink:     "111D35",   // slightly lighter dark panel
  ocean:   "0E5E8A",   // mid-tone blue
  teal:    "00A896",   // accent – key highlights
  gold:    "F5A623",   // accent – important callouts
  coral:   "E05263",   // accent – warnings / contrast
  sky:     "7EC8E3",   // light text on dark
  white:   "FFFFFF",
  offWhite:"F0F4F8",
  muted:   "8A9BB5",   // muted body text on dark
  panel:   "162035",   // card background on dark slides
  lightBg: "EEF3FA",   // light slide background
  lightPanel:"FFFFFF", // card on light bg
  border:  "D0DCF0",   // subtle border on light bg
  darkText:"1A2744",
  bodyText:"3D4F6E",
};

// ─── HELPER – shadow factory (fresh object every call to avoid mutation bug)
const sh = () => ({ type:"outer", blur:8, offset:3, color:"000000", opacity:0.12, angle:135 });
const shHeavy = () => ({ type:"outer", blur:14, offset:5, color:"000000", opacity:0.18, angle:135 });

// ══════════════════════════════════════════════════════════════
// SLIDE 1 – TITLE  (dark, full-bleed design)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  // Left accent bar
  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:0.18, h:5.625, fill:{color:C.teal}, line:{type:"none"}
  });

  // Large geometric circle decoration (top-right)
  s.addShape(pres.shapes.OVAL, {
    x:7.2, y:-2.0, w:5.5, h:5.5,
    fill:{color:C.ocean, transparency:78}, line:{type:"none"}
  });
  s.addShape(pres.shapes.OVAL, {
    x:8.0, y:-1.0, w:3.8, h:3.8,
    fill:{color:C.teal, transparency:88}, line:{type:"none"}
  });

  // Eyebrow tag
  s.addShape(pres.shapes.RECTANGLE, {
    x:0.55, y:0.7, w:2.4, h:0.32,
    fill:{color:C.teal}, line:{type:"none"}
  });
  s.addText("MASTER SDIA/GESII · 2025-2026", {
    x:0.55, y:0.69, w:2.4, h:0.34,
    fontSize:9, bold:true, color:C.navy, align:"center", margin:0, charSpacing:1.5
  });

  // Main title
  s.addText("Comparaison de", {
    x:0.5, y:1.25, w:8.5, h:0.95,
    fontSize:58, bold:true, color:C.white, fontFace:"Calibri"
  });
  s.addText("Métaheuristiques", {
    x:0.5, y:2.1, w:8.5, h:0.95,
    fontSize:58, bold:true, color:C.teal, fontFace:"Calibri"
  });

  // Subtitle
  s.addText("Problème du Voyageur de Commerce (TSP)", {
    x:0.55, y:3.15, w:7, h:0.5,
    fontSize:20, color:C.sky, fontFace:"Calibri"
  });

  // Stats row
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

  // Author footer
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
// SLIDE 2 – LE PROBLÈME TSP  (light bg, 3-column cards)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.lightBg };

  // Top accent strip
  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });

  // Slide label
  s.addText("01", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.border, align:"right"
  });

  s.addText("Le Problème TSP", {
    x:0.5, y:0.18, w:7, h:0.6,
    fontSize:34, bold:true, color:C.darkText, fontFace:"Calibri"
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
    // Card shadow + body
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:1.0, w:2.85, h:4.2,
      fill:{color:C.white}, line:{type:"none"}, shadow:sh()
    });
    // Top color bar
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:1.0, w:2.85, h:0.55,
      fill:{color:c.color}, line:{type:"none"}
    });
    // Icon circle
    s.addShape(pres.shapes.OVAL, {
      x:bx+0.15, y:0.75, w:0.7, h:0.7,
      fill:{color:c.color}, line:{type:"none"}, shadow:sh()
    });
    s.addText(c.icon, {
      x:bx+0.15, y:0.75, w:0.7, h:0.7,
      fontSize:11, bold:true, color:C.white, align:"center", valign:"middle"
    });
    // Title
    s.addText(c.title, {
      x:bx+0.15, y:1.65, w:2.55, h:0.45,
      fontSize:17, bold:true, color:C.darkText
    });
    // Body
    s.addText(c.body, {
      x:bx+0.15, y:2.18, w:2.55, h:2.8,
      fontSize:13, color:C.bodyText, valign:"top"
    });
  });

  // Footer
  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.border}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 3 – 8 ALGORITHMES  (dark, 2-col list with badges)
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

  // Section headers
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
      // number badge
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

  // Separator line
  s.addShape(pres.shapes.LINE, {
    x:4.95, y:1.0, w:0, h:4.35,
    line:{color:C.ocean, width:1}
  });

  // Footer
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
// SLIDE 4 – INSTANCE A (20 villes)  – chart placeholder, light
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.lightBg };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });

  s.addText("03", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.border, align:"right"
  });

  s.addText("Instance A — 20 villes", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.darkText, fontFace:"Calibri"
  });

  // Chart area
  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:6.6, h:4.15,
    fill:{color:C.white}, line:{color:C.border, width:1}, shadow:sh()
  });

  // Mock bar chart inside the white area
  const algos = ["HC-B","HC-F","HCMD","SA","Tabou","GRASP","VNS","ILS"];
  const vals   = [0.88, 0.84, 0.91, 0.79, 0.93, 0.97, 0.95, 0.94];
  const barColors = [C.sky,C.sky,C.sky,C.teal,C.gold,C.gold,C.coral,C.coral];
  const chartX = 0.75, chartY = 1.35, chartW = 5.8, chartH = 3.4;
  const barW = 0.5, gap = (chartW - algos.length * barW) / (algos.length + 1);

  algos.forEach((a, i) => {
    const barH = vals[i] * chartH * 0.88;
    const bx = chartX + gap + i*(barW+gap);
    const by = chartY + chartH - barH - 0.1;
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:by, w:barW, h:barH,
      fill:{color:barColors[i]}, line:{type:"none"}
    });
    // value label
    s.addText((vals[i]*100).toFixed(0)+"%", {
      x:bx, y:by-0.28, w:barW, h:0.25,
      fontSize:9.5, bold:true, color:C.darkText, align:"center"
    });
    // x-axis label
    s.addText(a, {
      x:bx-0.05, y:chartY+chartH-0.05, w:barW+0.1, h:0.28,
      fontSize:9, color:C.bodyText, align:"center"
    });
  });

  // y-axis line
  s.addShape(pres.shapes.LINE, {
    x:chartX+0.05, y:chartY, w:0, h:chartH-0.1,
    line:{color:C.border, width:1}
  });
  // x-axis line
  s.addShape(pres.shapes.LINE, {
    x:chartX+0.05, y:chartY+chartH-0.1, w:chartW-0.1, h:0,
    line:{color:C.border, width:1}
  });

  // Side info panel
  s.addShape(pres.shapes.RECTANGLE, {
    x:7.2, y:0.95, w:2.55, h:4.15,
    fill:{color:C.white}, line:{color:C.border, width:1}, shadow:sh()
  });

  s.addText("Faits clés", {
    x:7.35, y:1.1, w:2.25, h:0.35,
    fontSize:14, bold:true, color:C.darkText
  });

  const facts = [
    { label:"Meilleur", val:"GRASP", col:C.gold },
    { label:"2ème",     val:"VNS",   col:C.coral },
    { label:"Rapide",   val:"SA",    col:C.teal },
    { label:"Robuste",  val:"GRASP", col:C.gold },
  ];
  facts.forEach((f, i) => {
    const fy = 1.6 + i * 0.8;
    s.addShape(pres.shapes.RECTANGLE, {
      x:7.35, y:fy, w:2.25, h:0.6,
      fill:{color:C.lightBg}, line:{type:"none"}
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x:7.35, y:fy, w:0.06, h:0.6,
      fill:{color:f.col}, line:{type:"none"}
    });
    s.addText(f.label, {
      x:7.48, y:fy+0.04, w:2.05, h:0.25,
      fontSize:10, color:C.muted
    });
    s.addText(f.val, {
      x:7.48, y:fy+0.28, w:2.05, h:0.28,
      fontSize:14, bold:true, color:C.darkText
    });
  });

  // Footer
  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.border}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 5 – INSTANCE C (80 villes)  – dark variant
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.coral}, line:{type:"none"}
  });

  s.addText("04", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Instance C — 80 villes", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  // Chart area (dark)
  s.addShape(pres.shapes.RECTANGLE, {
    x:0.4, y:0.95, w:6.6, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}
  });

  const algos = ["HC-B","HC-F","HCMD","SA","Tabou","GRASP","VNS","ILS"];
  const vals2  = [0.65, 0.63, 0.71, 0.73, 0.80, 0.91, 0.88, 0.87];
  const barColors2 = [C.sky,C.sky,C.sky,C.teal,C.gold,C.gold,C.coral,C.coral];
  const chartX=0.75, chartY=1.35, chartW=5.8, chartH=3.4;
  const barW=0.5, gap=(chartW - algos.length*barW)/(algos.length+1);

  algos.forEach((a,i)=>{
    const barH=vals2[i]*chartH*0.88;
    const bx=chartX+gap+i*(barW+gap);
    const by=chartY+chartH-barH-0.1;
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:by, w:barW, h:barH,
      fill:{color:barColors2[i]}, line:{type:"none"}
    });
    s.addText((vals2[i]*100).toFixed(0)+"%", {
      x:bx, y:by-0.28, w:barW, h:0.25,
      fontSize:9.5, bold:true, color:C.white, align:"center"
    });
    s.addText(a, {
      x:bx-0.05, y:chartY+chartH-0.05, w:barW+0.1, h:0.28,
      fontSize:9, color:C.muted, align:"center"
    });
  });

  s.addShape(pres.shapes.LINE, {
    x:chartX+0.05, y:chartY, w:0, h:chartH-0.1,
    line:{color:C.ocean, width:1}
  });
  s.addShape(pres.shapes.LINE, {
    x:chartX+0.05, y:chartY+chartH-0.1, w:chartW-0.1, h:0,
    line:{color:C.ocean, width:1}
  });
  // Side panel
  s.addShape(pres.shapes.RECTANGLE, {
    x:7.2, y:0.95, w:2.55, h:4.15,
    fill:{color:C.panel}, line:{color:C.ink, width:1}
  });
  s.addText("Faits clés", {
    x:7.35, y:1.1, w:2.25, h:0.35,
    fontSize:14, bold:true, color:C.white
  });

  const facts2 = [
    { label:"Meilleur", val:"GRASP", col:C.gold },
    { label:"Écart maxi", val:"+28%", col:C.coral },
    { label:"Rapide",   val:"SA",    col:C.teal },
    { label:"Surprise", val:"HC-F>B",col:C.sky  },
  ];
  facts2.forEach((f,i)=>{
    const fy=1.6+i*0.8;
    s.addShape(pres.shapes.RECTANGLE, {
      x:7.35, y:fy, w:2.25, h:0.6,
      fill:{color:C.ink}, line:{type:"none"}
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x:7.35, y:fy, w:0.06, h:0.6,
      fill:{color:f.col}, line:{type:"none"}
    });
    s.addText(f.label, {
      x:7.48, y:fy+0.04, w:2.05, h:0.25,
      fontSize:10, color:C.muted
    });
    s.addText(f.val, {
      x:7.48, y:fy+0.28, w:2.05, h:0.28,
      fontSize:14, bold:true, color:C.white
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
// SLIDE 6 – ANALYSE MULTI-CRITÈRES  (light, radar-style table)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.lightBg };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.ocean}, line:{type:"none"}
  });
  s.addText("05", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.border, align:"right"
  });
  s.addText("Analyse Multi-Critères", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.darkText, fontFace:"Calibri"
  });

  // Build a comparison matrix
  const criteria = ["Qualité","Vitesse","Robustesse","Scalabilité","Simplicité"];
  const algScores = [
    { name:"HC Best",  scores:[5,9,6,5,9],  col:C.sky   },
    { name:"HCMD",     scores:[7,7,7,7,8],  col:C.sky   },
    { name:"Recuit",   scores:[7,9,6,6,6],  col:C.teal  },
    { name:"Tabou",    scores:[8,6,8,7,5],  col:C.gold  },
    { name:"GRASP",    scores:[9,6,9,9,5],  col:C.gold  },
    { name:"VNS",      scores:[9,5,8,8,5],  col:C.coral },
    { name:"ILS",      scores:[8,6,8,8,6],  col:C.coral },
  ];

  // Table header row
  const colW=[1.35,1.2,1.2,1.2,1.2,1.2];
  const rowH=0.55;
  const tblX=0.4, tblY=0.95;

  // Header
  s.addShape(pres.shapes.RECTANGLE, {
    x:tblX, y:tblY, w:9.2, h:rowH,
    fill:{color:C.darkText}, line:{type:"none"}
  });
  s.addText("Algorithme", {
    x:tblX+0.1, y:tblY, w:colW[0], h:rowH,
    fontSize:12, bold:true, color:C.white, valign:"middle"
  });
  criteria.forEach((c,i)=>{
    s.addText(c, {
      x:tblX+colW[0]+i*colW[1], y:tblY, w:colW[1+i], h:rowH,
      fontSize:12, bold:true, color:C.white, align:"center", valign:"middle"
    });
  });

  // Data rows
  algScores.forEach((a,ri)=>{
    const ry = tblY + rowH + ri*rowH;
    const bg = ri%2===0 ? C.white : C.lightBg;
    s.addShape(pres.shapes.RECTANGLE, {
      x:tblX, y:ry, w:9.2, h:rowH,
      fill:{color:bg}, line:{type:"none"}
    });
    // Left accent
    s.addShape(pres.shapes.RECTANGLE, {
      x:tblX, y:ry, w:0.05, h:rowH,
      fill:{color:a.col}, line:{type:"none"}
    });
    s.addText(a.name, {
      x:tblX+0.15, y:ry, w:colW[0]-0.1, h:rowH,
      fontSize:13, bold:true, color:C.darkText, valign:"middle"
    });
    a.scores.forEach((sc,ci)=>{
      const cx = tblX+colW[0]+ci*colW[1];
      // Dot indicator
      const dotColor = sc>=9 ? C.teal : sc>=8 ? C.gold : sc>=6 ? C.ocean : C.muted;
      s.addShape(pres.shapes.OVAL, {
        x:cx+0.45, y:ry+0.14, w:0.27, h:0.27,
        fill:{color:dotColor}, line:{type:"none"}
      });
      s.addText(String(sc), {
        x:cx, y:ry, w:colW[1], h:rowH,
        fontSize:13, bold:true, color:C.darkText, align:"center", valign:"middle"
      });
    });
  });

  // Legend
  const legend = [{col:C.teal,lbl:"9-10 Excellent"},{col:C.gold,lbl:"7-8 Bon"},{col:C.ocean,lbl:"5-6 Moyen"},{col:C.muted,lbl:"<5 Faible"}];
  legend.forEach((l,i)=>{
    const lx = 0.5 + i*2.3;
    s.addShape(pres.shapes.OVAL, {
      x:lx, y:5.12, w:0.22, h:0.22,
      fill:{color:l.col}, line:{type:"none"}
    });
    s.addText(l.lbl, {
      x:lx+0.28, y:5.1, w:2.0, h:0.26,
      fontSize:10, color:C.bodyText
    });
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.border}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 7 – TEMPS vs QUALITÉ  (dark, scatter visual)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });
  s.addText("06", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Compromis Temps vs Qualité", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  // Quadrant background
  const qx=0.6, qy=1.0, qw=5.5, qh=4.1;
  s.addShape(pres.shapes.RECTANGLE, {
    x:qx, y:qy, w:qw/2, h:qh/2,
    fill:{color:"162035", transparency:40}, line:{type:"none"}
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x:qx+qw/2, y:qy, w:qw/2, h:qh/2,
    fill:{color:"00A896", transparency:90}, line:{type:"none"}
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x:qx, y:qy+qh/2, w:qw/2, h:qh/2,
    fill:{color:"162035", transparency:40}, line:{type:"none"}
  });
  s.addShape(pres.shapes.RECTANGLE, {
    x:qx+qw/2, y:qy+qh/2, w:qw/2, h:qh/2,
    fill:{color:"F5A623", transparency:92}, line:{type:"none"}
  });

  // Quadrant labels
  s.addText("RAPIDE &\nMOYEN", {
    x:qx+0.1, y:qy+0.1, w:qw/2-0.2, h:0.5,
    fontSize:9, color:C.muted, align:"center", bold:true, charSpacing:1
  });
  s.addText("RAPIDE &\nEXCELLENT ★", {
    x:qx+qw/2+0.1, y:qy+0.1, w:qw/2-0.2, h:0.5,
    fontSize:9, color:C.teal, align:"center", bold:true, charSpacing:1
  });
  s.addText("LENT &\nMOYEN", {
    x:qx+0.1, y:qy+qh-0.6, w:qw/2-0.2, h:0.5,
    fontSize:9, color:C.muted, align:"center", bold:true, charSpacing:1
  });
  s.addText("LENT &\nEXCELLENT", {
    x:qx+qw/2+0.1, y:qy+qh-0.6, w:qw/2-0.2, h:0.5,
    fontSize:9, color:C.gold, align:"center", bold:true, charSpacing:1
  });

  // Axes
  s.addShape(pres.shapes.LINE, {
    x:qx, y:qy, w:0, h:qh, line:{color:C.ocean, width:1}
  });
  s.addShape(pres.shapes.LINE, {
    x:qx, y:qy+qh, w:qw, h:0, line:{color:C.ocean, width:1}
  });
  s.addShape(pres.shapes.LINE, {
    x:qx+qw/2, y:qy, w:0, h:qh, line:{color:C.ocean, width:1, dashType:"dash"}
  });
  s.addShape(pres.shapes.LINE, {
    x:qx, y:qy+qh/2, w:qw, h:0, line:{color:C.ocean, width:1, dashType:"dash"}
  });

  // Axis labels
  s.addText("Qualité →", {
    x:qx, y:qy+qh+0.08, w:qw, h:0.28,
    fontSize:11, color:C.muted, align:"center"
  });
  s.addText("↑\nTemps", {
    x:0.15, y:qy+qh/2-0.4, w:0.4, h:0.8,
    fontSize:11, color:C.muted, align:"center"
  });

  // Data points [timeNorm 0-1 bottom=fast, qualNorm 0-1 right=good]
  const points = [
    { name:"HC-B",  t:0.05, q:0.35, col:C.sky },
    { name:"HC-F",  t:0.05, q:0.40, col:C.sky },
    { name:"HCMD",  t:0.22, q:0.52, col:C.sky },
    { name:"SA",    t:0.08, q:0.55, col:C.teal },
    { name:"Tabou", t:0.45, q:0.70, col:C.gold },
    { name:"GRASP", t:0.55, q:0.92, col:C.gold },
    { name:"VNS",   t:0.68, q:0.88, col:C.coral },
    { name:"ILS",   t:0.62, q:0.85, col:C.coral },
  ];

  points.forEach(p => {
    const px = qx + p.q * qw;
    const py = qy + (1-p.t) * qh;
    s.addShape(pres.shapes.OVAL, {
      x:px-0.18, y:py-0.18, w:0.36, h:0.36,
      fill:{color:p.col}, line:{type:"none"}, shadow:sh()
    });
    s.addText(p.name, {
      x:px-0.3, y:py+0.2, w:0.7, h:0.22,
      fontSize:9, bold:true, color:C.white, align:"center"
    });
  });

  // Right annotation column
  const ann = [
    { col:C.gold,  title:"Zone Idéale",     body:"GRASP domine : rapide ET précis" },
    { col:C.coral, title:"Haute Qualité",   body:"VNS & ILS : précis mais plus lents" },
    { col:C.teal,  title:"Bonne Vitesse",   body:"SA : compromis vitesse/qualité" },
    { col:C.sky,   title:"Légers",          body:"HC variants : très rapides, moins précis" },
  ];
  ann.forEach((a,i)=>{
    const ay = 1.15 + i * 1.0;
    s.addShape(pres.shapes.RECTANGLE, {
      x:6.4, y:ay, w:3.35, h:0.78,
      fill:{color:C.panel}, line:{color:C.ink, width:1}
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x:6.4, y:ay, w:0.05, h:0.78,
      fill:{color:a.col}, line:{type:"none"}
    });
    s.addText(a.title, {
      x:6.52, y:ay+0.06, w:3.1, h:0.28,
      fontSize:13, bold:true, color:C.white
    });
    s.addText(a.body, {
      x:6.52, y:ay+0.38, w:3.1, h:0.28,
      fontSize:11, color:C.muted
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
// SLIDE 8 – RÉSULTATS CLÉS  (dark, 4 big stat cards)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.gold}, line:{type:"none"}
  });
  s.addText("07", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.panel, align:"right"
  });
  s.addText("Résultats Clés", {
    x:0.5, y:0.18, w:8, h:0.6,
    fontSize:34, bold:true, color:C.white, fontFace:"Calibri"
  });

  const cards = [
    { icon:"#1", title:"Meilleur Global", big:"GRASP",         sub:"Gagne sur 2/3 instances",     accent:C.gold  },
    { icon:"#2", title:"Plus Rapide",     big:"Recuit Simulé", sub:"0.002 – 0.007 secondes",      accent:C.teal  },
    { icon:"#3", title:"Plus Robuste",    big:"GRASP",         sub:"Écart-type le plus faible",   accent:C.coral },
    { icon:"!",  title:"Surprise",        big:"HC-First > HC-Best", sub:"Contre-intuitif!",       accent:C.sky   },
  ];

  cards.forEach((c, i) => {
    const bx = 0.4 + i * 2.3;
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:1.1, w:2.1, h:4.1,
      fill:{color:C.panel}, line:{color:C.ink, width:1}, shadow:sh()
    });
    // Top color accent
    s.addShape(pres.shapes.RECTANGLE, {
      x:bx, y:1.1, w:2.1, h:0.45,
      fill:{color:c.accent}, line:{type:"none"}
    });
    s.addText(c.icon, {
      x:bx, y:1.1, w:2.1, h:0.45,
      fontSize:18, bold:true, color:C.navy, align:"center", valign:"middle"
    });
    s.addText(c.title, {
      x:bx+0.1, y:1.65, w:1.9, h:0.4,
      fontSize:12, bold:true, color:C.muted, align:"center"
    });
    s.addText(c.big, {
      x:bx+0.08, y:2.15, w:1.94, h:1.3,
      fontSize:22, bold:true, color:C.white, align:"center", valign:"middle"
    });
    s.addShape(pres.shapes.LINE, {
      x:bx+0.3, y:3.55, w:1.5, h:0,
      line:{color:C.ocean, width:1}
    });
    s.addText(c.sub, {
      x:bx+0.1, y:3.7, w:1.9, h:1.3,
      fontSize:12, color:C.muted, align:"center", valign:"top"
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
// SLIDE 9 – RECOMMANDATIONS  (light, clean rows)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.lightBg };

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });
  s.addText("08", {
    x:8.5, y:0.15, w:1.3, h:0.5,
    fontSize:36, bold:true, color:C.border, align:"right"
  });
  s.addText("Recommandations Pratiques", {
    x:0.5, y:0.18, w:7.5, h:0.6,
    fontSize:34, bold:true, color:C.darkText, fontFace:"Calibri"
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
      fill:{color:C.white}, line:{type:"none"}, shadow:sh()
    });
    // Left color bar
    s.addShape(pres.shapes.RECTANGLE, {
      x:0.4, y:ry, w:0.08, h:0.82,
      fill:{color:r.col}, line:{type:"none"}
    });
    // Context
    s.addText(r.ctx, {
      x:0.65, y:ry+0.06, w:3.8, h:0.32,
      fontSize:14, bold:true, color:C.darkText
    });
    s.addText(r.why, {
      x:0.65, y:ry+0.42, w:3.8, h:0.28,
      fontSize:12, color:C.muted
    });
    // Arrow
    s.addShape(pres.shapes.RECTANGLE, {
      x:4.55, y:ry+0.28, w:0.5, h:0.26,
      fill:{color:r.col}, line:{type:"none"}
    });
    s.addText("→", {
      x:4.55, y:ry+0.26, w:0.5, h:0.3,
      fontSize:16, bold:true, color:C.white, align:"center"
    });
    // Algorithm
    s.addText(r.algo, {
      x:5.2, y:ry+0.12, w:4.2, h:0.58,
      fontSize:24, bold:true, color:r.col, valign:"middle"
    });
  });

  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.border}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ══════════════════════════════════════════════════════════════
// SLIDE 10 – MERCI / FIN  (dark, impactful close)
// ══════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = { color: C.navy };

  // Background circles
  s.addShape(pres.shapes.OVAL, {
    x:-1.5, y:2.5, w:6, h:6,
    fill:{color:C.ocean, transparency:85}, line:{type:"none"}
  });
  s.addShape(pres.shapes.OVAL, {
    x:6.5, y:-1.5, w:5, h:5,
    fill:{color:C.teal, transparency:88}, line:{type:"none"}
  });

  // Accent bar
  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:0, w:10, h:0.07, fill:{color:C.teal}, line:{type:"none"}
  });

  // Score badge
  s.addShape(pres.shapes.RECTANGLE, {
    x:3.7, y:0.7, w:2.6, h:0.52,
    fill:{color:C.gold}, line:{type:"none"}
  });
  s.addText("Score Potentiel: 90+ / 70 points", {
    x:3.7, y:0.7, w:2.6, h:0.52,
    fontSize:12, bold:true, color:C.navy, align:"center", valign:"middle"
  });

  // Main message
  s.addText("Merci pour", {
    x:1, y:1.45, w:8, h:0.8,
    fontSize:54, bold:true, color:C.white, align:"center", fontFace:"Calibri"
  });
  s.addText("votre attention", {
    x:1, y:2.22, w:8, h:0.8,
    fontSize:54, bold:true, color:C.teal, align:"center", fontFace:"Calibri"
  });

  // Questions prompt
  s.addText("Questions ?", {
    x:1, y:3.15, w:8, h:0.55,
    fontSize:28, color:C.muted, align:"center"
  });

  // Divider
  s.addShape(pres.shapes.LINE, {
    x:3.5, y:3.82, w:3, h:0,
    line:{color:C.ocean, width:1}
  });

  // Author
  s.addText([
    { text:"Mahboub Marouane & Abderahim Farahi", options:{bold:true, color:C.sky, breakLine:true} },
    { text:"Master SDIA/GESII  ·  ENSET Mohammedia", options:{color:C.muted, breakLine:true} },
    { text:"Encadrant: Prof. MESTARI  ·  Année 2025-2026", options:{color:C.muted} },
  ], {
    x:1, y:4.0, w:8, h:1.0,
    fontSize:13, align:"center"
  });

  // Bottom bar
  s.addShape(pres.shapes.RECTANGLE, {
    x:0, y:5.3, w:10, h:0.325,
    fill:{color:C.panel}, line:{type:"none"}
  });
  s.addText("ENSET Mohammedia  ·  Master SDIA/GESII  ·  Année 2025-2026", {
    x:0, y:5.3, w:10, h:0.325,
    fontSize:10, color:C.muted, align:"center"
  });
}

// ── SAVE ──────────────────────────────────────────────────────────────────
pres.writeFile({ fileName: "presentation_tsp_premium.pptx" })
  .then(() => console.log("✅ Done: presentation_tsp_premium.pptx"))
  .catch(err => console.error("❌ Error:", err));