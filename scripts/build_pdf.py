
import markdown
from weasyprint import HTML, CSS

with open('/tmp/happili_v4/businessplan_v4.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

html_body = markdown.markdown(md_content, extensions=['tables', 'fenced_code', 'toc'])

html_doc = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<title>happili Businessplan v4</title>
</head>
<body>
{html_body}
</body>
</html>"""

css = CSS(string="""
@page {
    size: A4;
    margin: 2cm 1.8cm;
    @bottom-right {
        content: counter(page) " / " counter(pages);
        font-size: 9pt;
        color: #888;
    }
    @bottom-left {
        content: "happili – Businessplan v4 – Mai 2026";
        font-size: 9pt;
        color: #888;
    }
}
body {
    font-family: 'Helvetica', 'Arial', sans-serif;
    color: #2c2c2c;
    line-height: 1.55;
    font-size: 10.5pt;
}
h1 {
    color: #d96a8a;
    font-size: 22pt;
    border-bottom: 3px solid #d96a8a;
    padding-bottom: 8px;
    margin-top: 28px;
    page-break-before: auto;
}
h1:first-of-type { page-break-before: avoid; }
h2 {
    color: #c5557a;
    font-size: 15pt;
    margin-top: 22px;
    border-bottom: 1px solid #f0c9d4;
    padding-bottom: 4px;
}
h3 {
    color: #8a4a5e;
    font-size: 12pt;
    margin-top: 16px;
}
h4 {
    color: #555;
    font-size: 11pt;
}
p, li { font-size: 10.5pt; }
table {
    border-collapse: collapse;
    width: 100%;
    margin: 10px 0;
    font-size: 9.5pt;
}
th {
    background: #fbeef2;
    color: #8a4a5e;
    text-align: left;
    padding: 6px 8px;
    border: 1px solid #e8c4ce;
}
td {
    padding: 5px 8px;
    border: 1px solid #eedce2;
    vertical-align: top;
}
tr:nth-child(even) td { background: #fcf7f9; }
blockquote {
    border-left: 4px solid #d96a8a;
    background: #fdf3f6;
    margin: 10px 0;
    padding: 8px 14px;
    color: #5a3a47;
    font-style: italic;
    border-radius: 4px;
}
code {
    background: #f4f4f4;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 9.5pt;
    color: #c5557a;
}
hr { border: none; border-top: 1px dashed #d4b3bf; margin: 18px 0; }
strong { color: #8a4a5e; }
ul, ol { padding-left: 22px; }
li { margin-bottom: 3px; }
""")

HTML(string=html_doc).write_pdf('/tmp/happili_v4/happili_Businessplan_v4_Mai2026.pdf', stylesheets=[css])
print("PDF generated.")
