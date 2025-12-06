"""
Module 4: Notes Exporter

This module handles:
- Exporting study notes to multiple formats (.txt, .md, .pdf)
- Formatting content appropriately for each format
- Creating clean, readable output files

Supports: Text (.txt), Markdown (.md), and PDF (.pdf) formats
"""

import os
from pathlib import Path
from datetime import datetime
import re

# PDF libraries (already installed: fpdf, reportlab)
try:
    from fpdf import FPDF
    FPDF_AVAILABLE = True
except ImportError:
    FPDF_AVAILABLE = False

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


def export_notes(
    notes_content: str,
    output_path: str,
    formats: list = ["txt", "md", "pdf"],
    title: str = "Study Notes"
) -> dict:
    """
    Export study notes to multiple file formats.
    
    What this function does:
    1. Takes the notes content (markdown text)
    2. Exports to requested formats (.txt, .md, .pdf)
    3. Returns paths to all created files
    
    :param notes_content: The study notes content (markdown format)
    :param output_path: Base path for output files (without extension)
    :param formats: List of formats to export (default: ["txt", "md", "pdf"])
    :param title: Title for the document
    :return: Dictionary with format as key and file path as value
    """
    
    output_path_obj = Path(output_path)
    output_dir = output_path_obj.parent
    base_name = output_path_obj.stem
    
    # Create output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)
    
    exported_files = {}
    
    print(f"\n{'='*60}")
    print("EXPORTING NOTES")
    print(f"{'='*60}")
    print(f"Base path: {output_path}")
    print(f"Formats: {', '.join(formats)}")
    print(f"{'='*60}\n")
    
    # Export to each requested format
    if "txt" in formats:
        txt_path = export_to_txt(notes_content, output_path, title)
        exported_files["txt"] = txt_path
        print(f"✓ Exported to TXT: {txt_path}")
    
    if "md" in formats:
        md_path = export_to_md(notes_content, output_path, title)
        exported_files["md"] = md_path
        print(f"✓ Exported to MD: {md_path}")
    
    if "pdf" in formats:
        try:
            pdf_path = export_to_pdf(notes_content, output_path, title)
            exported_files["pdf"] = pdf_path
            print(f"✓ Exported to PDF: {pdf_path}")
        except Exception as e:
            print(f"⚠ PDF export failed: {e}")
            print("   (TXT and MD files were created successfully)")
    
    print(f"\n{'='*60}")
    print("EXPORT COMPLETE")
    print(f"{'='*60}")
    print(f"Exported {len(exported_files)} file(s)")
    print(f"{'='*60}\n")
    
    return exported_files


def export_to_txt(notes_content: str, output_path: str, title: str) -> str:
    """
    Export notes to plain text format (.txt).
    
    What this function does:
    - Removes markdown formatting
    - Converts to plain text
    - Saves as .txt file
    
    :param notes_content: Markdown content
    :param output_path: Base output path
    :param title: Document title
    :return: Path to created .txt file
    """
    output_path_obj = Path(output_path)
    txt_file = output_path_obj.with_suffix('.txt')
    
    # Convert markdown to plain text
    plain_text = markdown_to_plain_text(notes_content)
    
    # Add header
    header = f"{title}\n"
    header += "=" * len(title) + "\n"
    header += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    header += "\n" + "-" * 60 + "\n\n"
    
    full_content = header + plain_text
    
    # Write to file
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(full_content)
    
    return str(txt_file)


def export_to_md(notes_content: str, output_path: str, title: str) -> str:
    """
    Export notes to Markdown format (.md).
    
    What this function does:
    - Keeps markdown formatting
    - Adds metadata header
    - Saves as .md file
    
    :param notes_content: Markdown content
    :param output_path: Base output path
    :param title: Document title
    :return: Path to created .md file
    """
    output_path_obj = Path(output_path)
    md_file = output_path_obj.with_suffix('.md')
    
    # Add metadata header (YAML front matter)
    header = "---\n"
    header += f"title: {title}\n"
    header += f"generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    header += "---\n\n"
    
    full_content = header + notes_content
    
    # Write to file
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(full_content)
    
    return str(md_file)


def export_to_pdf(notes_content: str, output_path: str, title: str) -> str:
    """
    Export notes to PDF format (.pdf).
    
    What this function does:
    - Converts markdown to PDF
    - Uses reportlab for better formatting
    - Falls back to fpdf if reportlab not available
    
    :param notes_content: Markdown content
    :param output_path: Base output path
    :param title: Document title
    :return: Path to created .pdf file
    """
    output_path_obj = Path(output_path)
    pdf_file = output_path_obj.with_suffix('.pdf')
    
    if REPORTLAB_AVAILABLE:
        return export_to_pdf_reportlab(notes_content, str(pdf_file), title)
    elif FPDF_AVAILABLE:
        return export_to_pdf_fpdf(notes_content, str(pdf_file), title)
    else:
        raise ImportError(
            "No PDF library available. Install one:\n"
            "  pip install reportlab  (recommended)\n"
            "  or\n"
            "  pip install fpdf2"
        )


def export_to_pdf_reportlab(notes_content: str, pdf_path: str, title: str) -> str:
    """
    Export to PDF using reportlab (better formatting).
    """
    # Create PDF document
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    story = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#000000',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor='#000000',
        spaceAfter=12,
        spaceBefore=12
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor='#333333',
        spaceAfter=8,
        spaceBefore=8
    )
    
    normal_style = styles['Normal']
    normal_style.fontSize = 11
    normal_style.leading = 14
    
    # Add title
    story.append(Paragraph(title, title_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Add generation date
    date_text = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    story.append(Paragraph(date_text, styles['Normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Parse markdown and convert to PDF elements
    lines = notes_content.split('\n')
    for line in lines:
        line = line.strip()
        
        if not line:
            story.append(Spacer(1, 0.1*inch))
            continue
        
        # Headers
        if line.startswith('# '):
            text = line[2:].strip()
            story.append(Paragraph(text, heading1_style))
        elif line.startswith('## '):
            text = line[3:].strip()
            story.append(Paragraph(text, heading2_style))
        elif line.startswith('### '):
            text = line[4:].strip()
            story.append(Paragraph(text, heading2_style))
        # Bullet points
        elif line.startswith('- ') or line.startswith('* '):
            text = line[2:].strip()
            # Remove markdown formatting
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'_(.*?)_', r'<i>\1</i>', text)
            story.append(Paragraph(f"• {text}", normal_style))
        else:
            # Regular text
            text = line
            # Remove markdown formatting but keep basic formatting
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'_(.*?)_', r'<i>\1</i>', text)
            story.append(Paragraph(text, normal_style))
    
    # Build PDF
    doc.build(story)
    
    return pdf_path


def export_to_pdf_fpdf(notes_content: str, pdf_path: str, title: str) -> str:
    """
    Export to PDF using fpdf (fallback option).
    """
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Set font
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, title, ln=True, align='C')
    pdf.ln(10)
    
    pdf.set_font("Arial", size=10)
    date_text = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    pdf.cell(0, 10, date_text, ln=True, align='C')
    pdf.ln(10)
    
    # Convert markdown to plain text
    plain_text = markdown_to_plain_text(notes_content)
    
    # Add content (fpdf handles text wrapping)
    pdf.set_font("Arial", size=11)
    for line in plain_text.split('\n'):
        if line.strip():
            pdf.cell(0, 8, line, ln=True)
        else:
            pdf.ln(4)
    
    pdf.output(pdf_path)
    
    return pdf_path


def markdown_to_plain_text(markdown_text: str) -> str:
    """
    Convert markdown text to plain text.
    
    Removes markdown formatting while preserving structure.
    """
    text = markdown_text
    
    # Remove markdown headers but keep text
    text = re.sub(r'^#+\s+(.+)$', r'\1', text, flags=re.MULTILINE)
    
    # Remove bold/italic but keep text
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'_(.*?)_', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    
    # Remove links but keep text
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    
    # Remove code blocks
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    
    # Clean up extra whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    return text.strip()


# Example usage (for testing):
if __name__ == "__main__":
    # Test with sample notes
    sample_notes = """# Study Notes: Test Topic

## Key Points
- Point 1: Important information
- Point 2: More details
- Point 3: Additional context

## Detailed Summary
### Section 1: Introduction
- Detail 1
- Detail 2

### Section 2: Main Content
- Main point 1
- Main point 2

## Important Takeaways
- Takeaway 1
- Takeaway 2
"""
    
    try:
        # Test export
        output_path = "downloads/test_export"
        results = export_notes(
            notes_content=sample_notes,
            output_path=output_path,
            formats=["txt", "md", "pdf"],
            title="Test Study Notes"
        )
        
        print("\n✓ Test export successful!")
        print("Created files:")
        for format_type, file_path in results.items():
            print(f"  - {format_type.upper()}: {file_path}")
            
    except Exception as e:
        print(f"\n✗ Error: {e}")

