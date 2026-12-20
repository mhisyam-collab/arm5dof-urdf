#!/usr/bin/env python3
"""Copy the URDF into docs/index.html so the web viewer always shows the latest model.

Run from the repository root after editing the URDF:
    python3 tools/embed_urdf.py
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
urdf = (root / 'arm5dof_description/urdf/arm5dof.urdf').read_text()
page = root / 'docs/index.html'
html = page.read_text()
new, n = re.subn(r'(<script type="text/plain" id="urdf-src">\n).*?(\n</script>)',
                 lambda m: m.group(1) + urdf.strip() + m.group(2), html, flags=re.S)
if n != 1:
    raise SystemExit('Could not find the embedded URDF block in docs/index.html')
page.write_text(new)
print('Embedded', len(urdf), 'bytes of URDF into docs/index.html')
