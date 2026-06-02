#!/usr/bin/env python3
"""Replace SVG car icons with base64 PNG image in the web prototype."""
import base64
import re

# Read the PNG and encode as base64
with open(r'E:\ZCode\PMassistant\assets\machine_pic_chassis@2x.png', 'rb') as f:
    b64 = base64.b64encode(f.read()).decode()
print(f'base64 length: {len(b64)}')

# Read the HTML file
html_path = r'E:\ZCode\PMassistant\output\prototype\huanweiyun\web\prototype-huanweiyun-web.html'
with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()
print(f'Original html length: {len(html)}')

# 1. Add CSS variable after scrollbar rules
car_var = ':root{--car-img:url(data:image/png;base64,' + b64 + ')}'
html = html.replace(
    '*{scrollbar-width:none;-ms-overflow-style:none}',
    '*{scrollbar-width:none;-ms-overflow-style:none}\n' + car_var
)

# 2. Update .marker-circle CSS
old_marker_css = (
    '.map-marker .marker-circle{width:28px;height:28px;border-radius:50%;'
    'background:#fff;border:2.5px solid #333;display:flex;align-items:center;'
    'justify-content:center;box-shadow:0 1px 4px rgba(0,0,0,.2);position:relative}'
    '\n.map-marker .marker-circle svg{width:16px;height:16px}'
)
new_marker_css = (
    '.map-marker .marker-circle{width:28px;height:28px;border-radius:50%;'
    'background-color:#fff;background-image:var(--car-img);background-size:70%;'
    'background-position:center;background-repeat:no-repeat;border:2.5px solid #333;'
    'box-shadow:0 1px 4px rgba(0,0,0,.2);position:relative}'
)
html = html.replace(old_marker_css, new_marker_css)

# 3. Update .car-card .avatar CSS
old_avatar_css = (
    '.car-card .avatar{height:34px;margin-right:17px;width:34px;flex-shrink:0;'
    'display:flex;align-items:center;justify-content:center;border-radius:50%;overflow:hidden}'
    '\n.car-card .avatar svg{width:22px;height:22px}'
)
new_avatar_css = (
    '.car-card .avatar{height:34px;margin-right:17px;width:34px;flex-shrink:0;'
    'border-radius:50%;overflow:hidden;background-image:var(--car-img);'
    'background-size:70%;background-position:center;background-repeat:no-repeat}'
)
html = html.replace(old_avatar_css, new_avatar_css)

# 4. Update .vd-head-icon CSS
old_vdh_css = (
    '.vd-head-icon{width:36px;height:36px;border-radius:50%;display:flex;'
    'align-items:center;justify-content:center;flex-shrink:0}'
    '\n.vd-head-icon svg{width:20px;height:20px}'
)
new_vdh_css = (
    '.vd-head-icon{width:36px;height:36px;border-radius:50%;flex-shrink:0;'
    'background-image:var(--car-img);background-size:65%;background-position:center;'
    'background-repeat:no-repeat}'
)
html = html.replace(old_vdh_css, new_vdh_css)

# 5. Update .vd-img CSS
old_vdi_css = (
    '.vd-img{width:100%;height:180px;background:#f0f2f5;display:flex;'
    'align-items:center;justify-content:center;overflow:hidden;flex-shrink:0}'
    '\n.vd-img svg{width:100px;height:100px;opacity:.2}'
)
new_vdi_css = (
    '.vd-img{width:100%;height:180px;background-color:#f0f2f5;'
    'background-image:var(--car-img);background-size:60%;background-position:center;'
    'background-repeat:no-repeat;flex-shrink:0}'
)
html = html.replace(old_vdi_css, new_vdi_css)

# 6. Remove SVG car symbols
html = re.sub(r'\s*<!-- Car silhouette[^>]*-->\s*<symbol id="i-car-fill"[^>]*>.*?</symbol>', '', html, flags=re.DOTALL)
html = re.sub(r'\s*<!-- Sweep car silhouette[^>]*-->\s*<symbol id="i-sweep-fill"[^>]*>.*?</symbol>', '', html, flags=re.DOTALL)
html = re.sub(r'\s*<!-- Clean car silhouette[^>]*-->\s*<symbol id="i-clean-fill"[^>]*>.*?</symbol>', '', html, flags=re.DOTALL)

# 7. Remove SVG from map markers (both fill patterns)
html = re.sub(r'<svg viewBox="0 0 24 24" fill="[^"]*" stroke="none"><use href="#i-(?:clean|sweep)-fill"/></svg>', '', html)
html = re.sub(r'<svg viewBox="0 0 24 24" fill="[^"]*"><use href="#i-(?:clean|sweep)-fill"/></svg>', '', html)

# 8. Remove SVG from vd-head-icon in HTML
html = re.sub(r'<svg viewBox="0 0 24 24" fill="[^"]*"><use href="#i-clean-fill"/></svg>', '', html)

# 9. Remove SVG from vd-img
html = re.sub(r'<svg viewBox="0 0 24 24" fill="none" stroke="#bbb" stroke-width="1">.*?</svg>', '', html, flags=re.DOTALL)

# 10. Fix vd-head-icon in JS - remove svg fill manipulation
html = html.replace(
    "document.getElementById('vdHeadIcon').querySelector('svg').setAttribute('fill',v.iconFill);",
    ''
)

# Write back
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'New html length: {len(html)}')
print('Done! All SVG car icons replaced with base64 PNG image.')
