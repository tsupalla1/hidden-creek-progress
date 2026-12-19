"""Rebuild index.html from template.html, carrying over data, fonts, site plan, photos and videos from an existing page."""
import re, sys, json
src, tpl, out, icon = sys.argv[1:5]
h = open(src).read()
t = open(tpl).read()
data = re.search(r'<script type="application/json" id="hc-data">(.*?)</script>', h, re.S).group(1)
photos = re.search(r'<script type="application/json" id="hc-photos">(.*?)</script>', h, re.S).group(1)
vm = re.search(r'<script type="application/json" id="hc-videos">(.*?)</script>', h, re.S)
videos = vm.group(1) if vm else "[]"
plat = re.search(r'window\.HC_PLAT = "(.*?)"', h, re.S).group(1)
import os
fcss = os.path.join(os.path.dirname(os.path.abspath(tpl)), "fonts.css")  # the layout's own fonts, when it has them
fonts = open(fcss).read().strip() if os.path.exists(fcss) else "\n".join(re.findall(r"@font-face \{[^}]*\}", h))
upd = re.search(r'<time id="hc-updated" datetime="([^"]*)"', h).group(1)
ic = open(icon).read().strip()
for k, v in [("{{HC_DATA}}", data), ("{{FONTS}}", fonts), ("{{UPDATED}}", upd), ("{{ICON}}", ic), ("{{PLAT}}", plat), ("{{PHOTOS}}", photos), ("{{VIDEOS}}", videos)]:
    assert k in t, k
    t = t.replace(k, v)
open(out, "w").write(t)
print(len(t))
