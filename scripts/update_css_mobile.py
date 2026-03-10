from pathlib import Path

path = Path('css/style.css')
text = path.read_text()

start = text.find('@media (max-width:768px){')
if start == -1:
    raise SystemExit('media query not found')

brace = 0
end = None
for i, ch in enumerate(text[start:], start):
    if ch == '{':
        brace += 1
    elif ch == '}':
        brace -= 1
        if brace == 0:
            end = i + 1
            break

if end is None:
    raise SystemExit('end of media query not found')

new_block = """@media (max-width:768px){

.nav-toggle {
  display: block;
}

.nav-dimmer {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.5);
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.25s ease;
  z-index: 18;
}

.nav-menu {
  position: fixed;
  top: 0;
  right: 0;
  height: 100vh;
  width: 260px;
  padding: 80px 20px 20px;
  flex-direction: column;
  gap: 20px;
  background: #fff;
  box-shadow: -6px 0 18px rgba(0,0,0,0.15);
  transform: translateX(100%);
  transition: transform 0.25s ease;
  z-index: 20;
  overflow-y: auto;
}

.nav-open .nav-menu {
  transform: translateX(0);
}

.nav-open .nav-dimmer {
  opacity: 1;
  pointer-events: auto;
}

.category-grid{
  grid-template-columns:1fr;
}

.hero{
  padding:60px 20px;
}

}
"""

path.write_text(text[:start] + new_block + text[end:])
print('updated mobile css block')
