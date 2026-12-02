from pathlib import Path
from app import tambah, kurang, kali, bagi

Path("dist").mkdir(exist_ok=True)

html = f"""
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Praktikum CI/CD</title>
<style>
body {{
    font-family: system-ui;
    background: #0f172a;
    color: white;
    padding: 50px 20px;
}}
main {{
    max-width: 700px;
    margin: auto;
    padding: 32px;
    background: #1e293b;
    border-radius: 16px;
}}
p {{ color: #cbd5e1; }}
li {{ padding: 8px; }}
.status {{ color: #4ade80; }}
</style>
</head>
<body>
<main>
<h1>Praktikum CI/CD</h1>
<p>Rekayasa Perangkat Lunak</p>
<p>Universitas Pendidikan Indonesia</p>
<h2>Hasil Kalkulator</h2>
<ul>
<li>5 + 3 = {tambah(5,3)}</li>
<li>10 - 4 = {kurang(10,4)}</li>
<li>4 x 5 = {kali(4,5)}</li>
<li>10 / 2 = {bagi(10,2)}</li>
</ul>
<h2 class="status">Build berhasil</h2>
</main>
</body>
</html>
"""
Path("dist/index.html").write_text(html, encoding="utf-8")
print("BUILD SUCCESS: dist/index.html")
