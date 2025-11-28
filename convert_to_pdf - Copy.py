"""
Script to convert FinSight_Development_Manual.md to PDF
Requires: markdown, weasyprint or markdown-pdf
"""
import sys
import os

def convert_with_weasyprint():
    """Convert markdown to PDF using weasyprint"""
    try:
        import markdown
        from weasyprint import HTML, CSS
        from weasyprint.text.fonts import FontConfiguration
        
        # Read markdown file
        with open('FinSight_Development_Manual.md', 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(md_content, extensions=['extra', 'codehilite'])
        
        # Add CSS styling
        css_content = """
        @page {
            size: A4;
            margin: 2cm;
        }
        body {
            font-family: 'Arial', sans-serif;
            line-height: 1.6;
            color: #333;
        }
        h1 {
            color: #18ff8f;
            border-bottom: 3px solid #18ff8f;
            padding-bottom: 10px;
        }
        h2 {
            color: #ff9b42;
            margin-top: 30px;
        }
        code {
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }
        pre {
            background: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }
        table {
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #18ff8f;
            color: #000;
        }
        """
        
        # Create full HTML document
        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <style>{css_content}</style>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """
        
        # Convert to PDF
        HTML(string=full_html).write_pdf('FinSight_Development_Manual.pdf')
        print("✓ PDF created successfully: FinSight_Development_Manual.pdf")
        return True
        
    except ImportError:
        print("WeasyPrint not installed. Install with: pip install weasyprint markdown")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def convert_with_pandoc():
    """Convert using pandoc (if available)"""
    import subprocess
    try:
        subprocess.run(['pandoc', 'FinSight_Development_Manual.md', 
                       '-o', 'FinSight_Development_Manual.pdf',
                       '--pdf-engine=wkhtmltopdf',
                       '--variable', 'geometry:margin=2cm'],
                      check=True)
        print("✓ PDF created successfully using pandoc")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Pandoc not found. Install from: https://pandoc.org/installing.html")
        return False

if __name__ == "__main__":
    print("Converting FinSight_Development_Manual.md to PDF...")
    print("\nTrying WeasyPrint method...")
    if convert_with_weasyprint():
        sys.exit(0)
    
    print("\nTrying Pandoc method...")
    if convert_with_pandoc():
        sys.exit(0)
    
    print("\n" + "="*60)
    print("Could not convert to PDF automatically.")
    print("\nAlternative methods:")
    print("1. Use online converter: https://www.markdowntopdf.com/")
    print("2. Install WeasyPrint: pip install weasyprint markdown")
    print("3. Install Pandoc: https://pandoc.org/installing.html")
    print("4. Use VS Code with 'Markdown PDF' extension")
    print("5. Use browser: Open .md file and print to PDF")
    print("="*60)

