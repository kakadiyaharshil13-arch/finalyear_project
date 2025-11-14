# PDF Generation Guide for ScamShield Documentation
## Multiple Methods to Convert Markdown to PDF

---

## 🚀 **Method 1: Using Pandoc (Recommended)**

### Install Pandoc:
```bash
# Windows (using Chocolatey)
choco install pandoc

# Or download from: https://pandoc.org/installing.html
```

### Generate PDFs:
```bash
# Navigate to documentation directory
cd "C:\Users\HARSHIL KAKDIYA\Downloads\Phishing-Detection-with-BERT-main"

# Convert each document to PDF
pandoc TECHNICAL_OVERVIEW.md -o ScamShield_Technical_Overview.pdf --pdf-engine=wkhtmltopdf
pandoc FRONTEND_DOCUMENTATION.md -o ScamShield_Frontend_Documentation.pdf --pdf-engine=wkhtmltopdf
pandoc BACKEND_DOCUMENTATION.md -o ScamShield_Backend_Documentation.pdf --pdf-engine=wkhtmltopdf
pandoc PPT_CONTENT_GUIDE.md -o ScamShield_PPT_Content_Guide.pdf --pdf-engine=wkhtmltopdf

# Generate combined PDF
pandoc TECHNICAL_OVERVIEW.md FRONTEND_DOCUMENTATION.md BACKEND_DOCUMENTATION.md PPT_CONTENT_GUIDE.md -o ScamShield_Complete_Documentation.pdf --pdf-engine=wkhtmltopdf
```

---

## 🔧 **Method 2: Using VS Code Extensions**

### Install Extensions:
1. **Markdown PDF** by yzane
2. **Markdown Preview Enhanced** by Yiyi Wang

### Convert to PDF:
1. Open any `.md` file in VS Code
2. Press `Ctrl+Shift+P`
3. Type "Markdown PDF: Export (pdf)"
4. Select the option and save the PDF

---

## 🌐 **Method 3: Online Conversion Tools**

### Recommended Online Tools:
1. **Markdown to PDF** (https://www.markdowntopdf.com/)
2. **Dillinger** (https://dillinger.io/) - Export as PDF
3. **StackEdit** (https://stackedit.io/) - Export as PDF

### Steps:
1. Copy the markdown content
2. Paste into the online tool
3. Click "Convert to PDF" or "Export as PDF"
4. Download the generated PDF

---

## 📝 **Method 4: Using GitHub + Print to PDF**

### Steps:
1. Create a GitHub repository (or use GitHub Gist)
2. Upload the `.md` files
3. View the rendered markdown on GitHub
4. Use browser's "Print to PDF" feature
5. Adjust print settings for better formatting

---

## 🎨 **Method 5: Enhanced PDF with Custom Styling**

### Create CSS for better PDF formatting:
```css
/* Save as pdf-style.css */
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
}

h1 { color: #1e40af; border-bottom: 3px solid #1e40af; }
h2 { color: #2563eb; border-bottom: 1px solid #e5e7eb; }
h3 { color: #3b82f6; }

pre, code {
    background-color: #f8fafc;
    border: 1px solid #e5e7eb;
    border-radius: 4px;
    padding: 8px;
}

blockquote {
    border-left: 4px solid #16a34a;
    padding-left: 16px;
    margin-left: 0;
    background-color: #f0fdf4;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 16px 0;
}

th, td {
    border: 1px solid #e5e7eb;
    padding: 8px 12px;
    text-align: left;
}

th { background-color: #f8fafc; }
```

### Generate styled PDF with Pandoc:
```bash
pandoc TECHNICAL_OVERVIEW.md -o ScamShield_Technical_Overview_Styled.pdf --css=pdf-style.css --pdf-engine=wkhtmltopdf --enable-local-file-access
```

---

## 📋 **Method 6: All-in-One Script**

### Create PowerShell script for batch conversion:
```powershell
# Save as generate_pdfs.ps1

$docs = @(
    @{name="Technical_Overview"; file="TECHNICAL_OVERVIEW.md"},
    @{name="Frontend_Documentation"; file="FRONTEND_DOCUMENTATION.md"},
    @{name="Backend_Documentation"; file="BACKEND_DOCUMENTATION.md"},
    @{name="PPT_Content_Guide"; file="PPT_CONTENT_GUIDE.md"}
)

Write-Host "Generating PDFs for ScamShield Documentation..." -ForegroundColor Green

foreach ($doc in $docs) {
    $outputFile = "ScamShield_$($doc.name).pdf"
    Write-Host "Converting $($doc.file) to $outputFile..." -ForegroundColor Yellow
    
    pandoc $doc.file -o $outputFile --pdf-engine=wkhtmltopdf --enable-local-file-access
    
    if (Test-Path $outputFile) {
        Write-Host "✅ Successfully generated: $outputFile" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to generate: $outputFile" -ForegroundColor Red
    }
}

# Generate combined PDF
Write-Host "Generating combined documentation PDF..." -ForegroundColor Yellow
pandoc TECHNICAL_OVERVIEW.md FRONTEND_DOCUMENTATION.md BACKEND_DOCUMENTATION.md PPT_CONTENT_GUIDE.md -o ScamShield_Complete_Documentation.pdf --pdf-engine=wkhtmltopdf --enable-local-file-access

if (Test-Path "ScamShield_Complete_Documentation.pdf") {
    Write-Host "✅ Successfully generated: ScamShield_Complete_Documentation.pdf" -ForegroundColor Green
} else {
    Write-Host "❌ Failed to generate combined PDF" -ForegroundColor Red
}

Write-Host "PDF generation complete!" -ForegroundColor Green
```

### Run the script:
```powershell
# In PowerShell, navigate to documentation directory
cd "C:\Users\HARSHIL KAKDIYA\Downloads\Phishing-Detection-with-BERT-main"

# Run the script
.\generate_pdfs.ps1
```

---

## 🎯 **Quick Start (Easiest Method)**

### If you want PDFs immediately:

1. **Install Pandoc**: Download from https://pandoc.org/installing.html
2. **Install wkhtmltopdf**: Download from https://wkhtmltopdf.org/downloads.html
3. **Run these commands**:

```bash
cd "C:\Users\HARSHIL KAKDIYA\Downloads\Phishing-Detection-with-BERT-main"

# Generate individual PDFs
pandoc TECHNICAL_OVERVIEW.md -o Technical_Overview.pdf
pandoc FRONTEND_DOCUMENTATION.md -o Frontend_Documentation.pdf  
pandoc BACKEND_DOCUMENTATION.md -o Backend_Documentation.pdf
pandoc PPT_CONTENT_GUIDE.md -o PPT_Content_Guide.pdf

# Generate combined PDF
pandoc *.md -o ScamShield_Complete_Documentation.pdf
```

---

## 📊 **Expected PDF Output**

### Individual PDFs:
- **Technical_Overview.pdf** (~15 pages)
- **Frontend_Documentation.pdf** (~12 pages)
- **Backend_Documentation.pdf** (~18 pages)
- **PPT_Content_Guide.pdf** (~8 pages)

### Combined PDF:
- **ScamShield_Complete_Documentation.pdf** (~50+ pages)

---

## 🎨 **PDF Formatting Tips**

### For Professional Appearance:
- Use consistent headers and footers
- Add page numbers
- Include table of contents
- Use consistent fonts and spacing
- Add company logo/branding if needed

### Pandoc Advanced Options:
```bash
pandoc input.md -o output.pdf \
  --pdf-engine=wkhtmltopdf \
  --enable-local-file-access \
  --margin-top=1in \
  --margin-bottom=1in \
  --margin-left=0.8in \
  --margin-right=0.8in \
  --header-center="ScamShield Documentation" \
  --footer-center="Page [page] of [topage]"
```

Choose the method that works best for your setup. Method 1 (Pandoc) provides the most professional results, while Method 3 (online tools) is the quickest if you don't want to install software.