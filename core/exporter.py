from reportlab.lib.pagesizes import letter
from docx import Document
from docx.shared import Inches
import os

def create_markdown(text, image_path, output_path):
    """
    Creates a Markdown file with the analysis results.
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# RxShield Analysis Report\n\n")
            f.write(f"**Image:** {image_path}\n\n")
            f.write(f"## Analysis Results\n\n")
            f.write(text)
        return True
    except Exception as e:
        print(f"Error creating Markdown: {e}")
        return False

def create_word(text, image_path, output_path):
    """
    Creates a Word document with the analysis results.
    """
    try:
        doc = Document()
        doc.add_heading('RxShield Analysis Report', 0)

        if image_path:
            try:
                doc.add_picture(image_path, width=Inches(6))
            except Exception as e:
                doc.add_paragraph(f"[Error adding image: {e}]")

        doc.add_heading('Analysis Results', level=1)
        doc.add_paragraph(text)

        doc.save(output_path)
        return True
    except Exception as e:
        print(f"Error creating Word doc: {e}")
        return False, f"Failed to save Word doc: {e}"

def create_pdf(text, image_path, output_path):
    """
    Creates a professionally formatted PDF report using ReportLab.
    Parses the text to identify headers and content.
    """
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom Styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.teal,
            spaceAfter=20,
            alignment=1 # Center
        )
        
        header_style = ParagraphStyle(
            'CustomHeader',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.darkblue,
            spaceBefore=15,
            spaceAfter=10,
            borderPadding=5,
            borderColor=colors.lightgrey,
            borderWidth=0,
            backColor=colors.whitesmoke
        )
        
        body_style = styles['BodyText']
        body_style.fontSize = 11
        body_style.spaceAfter = 8

        # Application Title
        story.append(Paragraph("RxShield Analysis Report", title_style))
        story.append(Spacer(1, 10))
        
        # Image
        if image_path and os.path.exists(image_path):
            try:
                # Resize image to fit page width (approx 6 inches = 400 pts safe)
                img = RLImage(image_path, width=400, height=300, kind='proportional')
                story.append(img)
                story.append(Spacer(1, 20))
            except Exception as e:
                story.append(Paragraph(f"[Image could not be loaded: {e}]", styles['Italic']))

        # Parse Text Content
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Headers detection (--- Header ---)
            if line.startswith('---') and line.endswith('---'):
                clean_header = line.replace('-', '').strip()
                story.append(Spacer(1, 10))
                story.append(Paragraph(clean_header, header_style))
                story.append(Spacer(1, 5))
            
            # Sub-headers detection (e.g., "Patient Details:")
            elif line.endswith(':') and len(line) < 40:
                story.append(Paragraph(f"<b>{line}</b>", body_style))
                
            # List items
            elif line.startswith('- '):
                # Use bullet point styling or simple indentation
                story.append(Paragraph(f"• {line[2:]}", ParagraphStyle('Bullet', parent=body_style, leftIndent=20)))
                
            # Standard text
            else:
                story.append(Paragraph(line, body_style))

        # Build PDF
        doc.build(story)
        return True
    except Exception as e:
        print(f"Error creating PDF: {e}")
        return False
