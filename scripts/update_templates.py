from pathlib import Path

noscript_header = '''<header>
  <div class="container">
    <h1 class="logo">Green Kitchen Home</h1>
    <nav>
      <ul class="nav-menu">
        <li><a href="index.html">Home</a></li>
        <li><a href="shop.html">Shop</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </nav>
  </div>
</header>
'''

noscript_footer = '''<footer>
  <p>© 2026 Green Kitchen Home</p>
</footer>
'''

files = [
    'index.html',
    'shop.html',
    'about.html',
    'contact.html',
    'product-board.html',
    'product-wraps.html',
    'product-towels.html',
]

for fn in files:
    path = Path(fn)
    if not path.exists():
        print('missing', fn)
        continue
    text = path.read_text()

    # Replace header if not already placeholder
    if '<header id="site-header">' not in text:
        start = text.find('<header>')
        end = text.find('</header>', start)
        if start != -1 and end != -1:
            end += len('</header>')
            placeholder = (
                '<header id="site-header"></header>\n'
                '<noscript>\n'
                f'{noscript_header}'
                '</noscript>\n'
            )
            text = text[:start] + placeholder + text[end:]

    # Replace footer if not already placeholder
    if '<footer id="site-footer">' not in text:
        start = text.rfind('<footer>')
        end = text.rfind('</footer>')
        if start != -1 and end != -1:
            end += len('</footer>')
            placeholder = (
                '<footer id="site-footer"></footer>\n'
                '<noscript>\n'
                f'{noscript_footer}'
                '</noscript>\n'
            )
            text = text[:start] + placeholder + text[end:]

    path.write_text(text)
    print('updated', fn)
