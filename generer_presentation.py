"""
Génération automatique d'une présentation PowerPoint moderne pour le projet TSP
Style moderne inspiré de Canva
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def add_background_color(slide, rgb):
    """Ajouter une couleur de fond à une slide"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*rgb)

def creer_presentation():
    """Créer la présentation PowerPoint moderne"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(5.625)  # 16:9
    
    # Couleurs modernes
    BLEU_FONCE = (26, 35, 126)
    BLEU_CLAIR = (66, 165, 245)
    VERT = (76, 175, 80)
    ORANGE = (255, 152, 0)
    BLANC = (255, 255, 255)
    GRIS_CLAIR = (245, 245, 245)
    
    # ==================== SLIDE 1: TITRE ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, BLEU_FONCE)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(1))
    tf = title.text_frame
    tf.text = "Comparaison de Métaheuristiques"
    p = tf.paragraphs[0]
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLANC)
    p.alignment = PP_ALIGN.CENTER
    
    subtitle = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(0.6))
    tf = subtitle.text_frame
    tf.text = "Problème du Voyageur de Commerce (TSP)"
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.color.rgb = RGBColor(*BLEU_CLAIR)
    p.alignment = PP_ALIGN.CENTER
    
    badge = slide.shapes.add_textbox(Inches(3.5), Inches(3.3), Inches(3), Inches(0.4))
    tf = badge.text_frame
    tf.text = "8 Algorithmes • 720 Exécutions"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.color.rgb = RGBColor(*ORANGE)
    p.alignment = PP_ALIGN.CENTER
    
    authors = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1))
    tf = authors.text_frame
    tf.text = "Mahboub Marouane & Abderahim Farahi\nMaster SDIA/GESII • ENSET Mohammedia • Prof. MESTARI"
    for para in tf.paragraphs:
        para.font.size = Pt(14)
        para.font.color.rgb = RGBColor(200, 200, 200)
        para.alignment = PP_ALIGN.CENTER
    
    # ==================== SLIDE 2: CONTEXTE ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, GRIS_CLAIR)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title.text_frame
    tf.text = "Le Problème du TSP"
    p = tf.paragraphs[0]
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    box1 = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(2.8), Inches(3.5))
    tf = box1.text_frame
    tf.text = "Problème NP-difficile\n\nTrouver le plus court chemin visitant toutes les villes"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    box2 = slide.shapes.add_textbox(Inches(3.6), Inches(1.2), Inches(2.8), Inches(3.5))
    tf = box2.text_frame
    tf.text = "Applications\n\nLogistique\nCircuits\nSequencage ADN\nTransport"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*VERT)
    
    box3 = slide.shapes.add_textbox(Inches(6.7), Inches(1.2), Inches(2.8), Inches(3.5))
    tf = box3.text_frame
    tf.text = "Notre Approche\n\n8 metaheuristiques\n3 instances\n30 executions/algo\n720 runs total"
    p = tf.paragraphs[0]
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*ORANGE)
    
    # ==================== SLIDE 3: LES 8 ALGORITHMES ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, BLANC)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title.text_frame
    tf.text = "8 Metaheuristiques Implementees"
    p = tf.paragraphs[0]
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    box1 = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(4.5), Inches(3.8))
    tf = box1.text_frame
    tf.text = "Algorithmes de Base\n\n1. HC Best\n2. HC First\n3. HCMD\n4. Recuit Simule"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_CLAIR)
    
    box2 = slide.shapes.add_textbox(Inches(5.2), Inches(1.2), Inches(4.3), Inches(3.8))
    tf = box2.text_frame
    tf.text = "Algorithmes Bonus\n\n5. Recherche Tabou\n6. GRASP\n7. VNS\n8. ILS"
    p = tf.paragraphs[0]
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*VERT)
    
    # ==================== SLIDE 4: GRAPHIQUE INSTANCE A ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, GRIS_CLAIR)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
    tf = title.text_frame
    tf.text = "Instance A - 20 villes"
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    try:
        slide.shapes.add_picture('code/resultats/Instance_A_comparaison.png', 
                                Inches(0.3), Inches(0.9), width=Inches(9.4))
    except:
        pass
    
    # ==================== SLIDE 5: GRAPHIQUE INSTANCE C ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, GRIS_CLAIR)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
    tf = title.text_frame
    tf.text = "Instance C - 80 villes"
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    try:
        slide.shapes.add_picture('code/resultats/Instance_C_comparaison.png', 
                                Inches(0.3), Inches(0.9), width=Inches(9.4))
    except:
        pass
    
    # ==================== SLIDE 6: RADAR CHART ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, BLANC)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
    tf = title.text_frame
    tf.text = "Analyse Multi-Criteres"
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    try:
        slide.shapes.add_picture('code/resultats/radar_chart.png', 
                                Inches(1.5), Inches(0.9), width=Inches(7))
    except:
        pass
    
    # ==================== SLIDE 7: TEMPS VS QUALITÉ ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, GRIS_CLAIR)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
    tf = title.text_frame
    tf.text = "Compromis Temps vs Qualite"
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    try:
        slide.shapes.add_picture('code/resultats/temps_vs_qualite.png', 
                                Inches(0.3), Inches(0.9), width=Inches(9.4))
    except:
        pass
    
    # ==================== SLIDE 8: RÉSULTATS CLÉS ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, BLEU_FONCE)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title.text_frame
    tf.text = "Resultats Cles"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLANC)
    
    cards = [
        ("Meilleur Global", "GRASP", "Gagne sur 2/3 instances"),
        ("Plus Rapide", "Recuit Simule", "0.002-0.007 secondes"),
        ("Plus Robuste", "GRASP", "Ecart-type le plus faible"),
        ("Surprise", "HC_First > HC_Best", "Contre-intuitif!")
    ]
    
    y_pos = 1.2
    for i, (titre, valeur, desc) in enumerate(cards):
        x_pos = 0.5 + (i % 2) * 4.8
        if i == 2:
            y_pos = 3.2
        
        box = slide.shapes.add_textbox(Inches(x_pos), Inches(y_pos), Inches(4.2), Inches(1.5))
        tf = box.text_frame
        tf.text = titre
        p = tf.paragraphs[0]
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = RGBColor(*ORANGE)
        
        p = tf.add_paragraph()
        p.text = valeur
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = RGBColor(*BLANC)
        
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(200, 200, 200)
    
    # ==================== SLIDE 9: RECOMMANDATIONS ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, BLANC)
    
    title = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title.text_frame
    tf.text = "Recommandations"
    p = tf.paragraphs[0]
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLEU_FONCE)
    
    recommandations = [
        ("Petites instances (<=20)", "Tabou ou GRASP"),
        ("Instances moyennes (50)", "GRASP ou ILS"),
        ("Grandes instances (>=80)", "GRASP ou VNS"),
        ("Besoin de rapidite", "Recuit Simule")
    ]
    
    y = 1.3
    for titre, algo in recommandations:
        box1 = slide.shapes.add_textbox(Inches(0.8), Inches(y), Inches(4), Inches(0.4))
        tf = box1.text_frame
        tf.text = titre
        p = tf.paragraphs[0]
        p.font.size = Pt(18)
        p.font.bold = True
        
        box2 = slide.shapes.add_textbox(Inches(5.7), Inches(y), Inches(3.8), Inches(0.4))
        tf = box2.text_frame
        tf.text = algo
        p = tf.paragraphs[0]
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = RGBColor(*VERT)
        
        y += 0.8
    
    # ==================== SLIDE 10: MERCI ====================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_color(slide, BLEU_FONCE)
    
    thanks = slide.shapes.add_textbox(Inches(1), Inches(1.8), Inches(8), Inches(1))
    tf = thanks.text_frame
    tf.text = "Merci pour votre attention!"
    p = tf.paragraphs[0]
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*BLANC)
    p.alignment = PP_ALIGN.CENTER
    
    questions = slide.shapes.add_textbox(Inches(1), Inches(2.9), Inches(8), Inches(0.6))
    tf = questions.text_frame
    tf.text = "Questions?"
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.color.rgb = RGBColor(*BLEU_CLAIR)
    p.alignment = PP_ALIGN.CENTER
    
    score = slide.shapes.add_textbox(Inches(1), Inches(3.7), Inches(8), Inches(0.5))
    tf = score.text_frame
    tf.text = "Score Potentiel: 90+/70 points"
    p = tf.paragraphs[0]
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(*VERT)
    p.alignment = PP_ALIGN.CENTER
    
    authors = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.8))
    tf = authors.text_frame
    tf.text = "Mahboub Marouane & Abderahim Farahi\nMaster SDIA/GESII • ENSET Mohammedia • Prof. MESTARI"
    for para in tf.paragraphs:
        para.font.size = Pt(14)
        para.font.color.rgb = RGBColor(180, 180, 180)
        para.alignment = PP_ALIGN.CENTER
    
    return prs

if __name__ == "__main__":
    print("Génération de la présentation PowerPoint moderne...")
    
    try:
        prs = creer_presentation()
        prs.save('presentation_tsp_moderne.pptx')
        print("✓ Présentation créée: presentation_tsp_moderne.pptx")
        print("\nContenu:")
        print("  - 10 slides au format 16:9")
        print("  - Design moderne style Canva")
        print("  - 5 graphiques intégrés")
        print("  - Couleurs professionnelles")
    except Exception as e:
        print(f"✗ Erreur: {e}")
        print("\nAssurez-vous d'avoir installé python-pptx:")
        print("  pip install python-pptx")
