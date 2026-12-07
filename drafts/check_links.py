# -*- coding: utf-8 -*-
"""全站死链校验：检查所有 HTML 中的 href/src/srcset/poster 引用的本地资源是否存在。"""
import os, re, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # D:/caidao_deploy

def collect_html():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        for fn in filenames:
            if fn.endswith('.html'):
                out.append(os.path.join(dirpath, fn))
    return out

ATTR_RE = re.compile(r'(?:href|src|poster)\s*=\s*"([^"]+)"', re.I)
SRCSET_RE = re.compile(r'srcset\s*=\s*"([^"]+)"', re.I)

bad = []
checked = 0

for html_file in collect_html():
    rel_dir = os.path.relpath(os.path.dirname(html_file), ROOT)
    with open(html_file, encoding='utf-8') as f:
        content = f.read()
    urls = ATTR_RE.findall(content)
    for m in SRCSET_RE.finditer(content):
        for part in m.group(1).split(','):
            u = part.strip().split(' ')[0]
            if u:
                urls.append(u)
    for u in urls:
        u = u.strip()
        if not u or u.startswith(('http://', 'https://', 'mailto:', 'tel:', 'javascript:', 'data:', '#')):
            continue
        u = html.unescape(u)
        # 去掉锚点/查询
        path_part = u.split('#')[0].split('?')[0]
        if not path_part:
            continue
        if path_part.startswith('/'):
            target = os.path.join(ROOT, path_part.lstrip('/'))
        else:
            target = os.path.join(ROOT, rel_dir, path_part)
        target = os.path.normpath(target)
        checked += 1
        if not os.path.exists(target):
            bad.append((os.path.relpath(html_file, ROOT), u))

print('检查 HTML 文件数: %d' % len(collect_html()))
print('检查引用数: %d' % checked)
if bad:
    print('发现 %d 处死链:' % len(bad))
    for src, u in bad:
        print('  [%s] -> %s' % (src, u))
    sys.exit(1)
else:
    print('OK: 无死链')
