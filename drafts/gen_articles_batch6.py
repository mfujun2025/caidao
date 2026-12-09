#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""菜刀.cn 第六批 SEO 文章生成器（3 篇）
选词来源：keywords-seo-longtail.md 剩余选题
产出：articles/<slug>.html + 更新 articles/index.html + sitemap.xml + 首页最新文章
"""
import os

ROOT = r'D:/caidao_deploy'
DATE = '2026-12-09'

HEADER = '''  <header class="site-header">
    <div class="container">
      <a class="brand" href="../index.html">
        <span class="logo">刀</span>
        <span>菜刀.cn<small>加厚斩骨刀专卖</small></span>
      </a>
      <button class="nav-toggle" aria-label="打开导航菜单" aria-expanded="false">☰</button>
      <nav class="nav" aria-label="主导航">
        <a href="../index.html">首页</a>
        <a href="../products/index.html">产品中心</a>
        <a href="index.html" class="active">文章中心</a>
        <a href="../jielong.html">群接龙下单</a>
        <a href="../about.html">关于我们</a>
        <a href="../jielong.html" class="nav-cta">参与群接龙</a>
      </nav>
    </div>
  </header>'''

FOOTER = '''  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <h4>菜刀.cn</h4>
          <p>专注加厚斩骨刀的线上销售网站。5mm 加厚不锈钢锻打，斩切两用，家用与酒店商用均可。全部订单通过微信群接龙成交，厂家直发，售后无忧。</p>
        </div>
        <div>
          <h4>快速导航</h4>
          <ul>
            <li><a href="../index.html">首页</a></li>
            <li><a href="../products/index.html">产品中心</a></li>
            <li><a href="index.html">文章中心</a></li>
            <li><a href="../jielong.html">群接龙下单</a></li>
            <li><a href="../about.html">关于我们</a></li>
          </ul>
        </div>
        <div>
          <h4>热门文章</h4>
          <ul>
            <li><a href="caidao-duoshao-qian.html">菜刀多少钱一把合适</a></li>
            <li><a href="zhangu-dao-zenme-xuan.html">斩骨刀怎么选</a></li>
            <li><a href="wangshang-mai-caidao-kaopu.html">网上买菜刀靠谱吗</a></li>
            <li><a href="caidao-shengxiu-zenme-chuli.html">菜刀生锈怎么处理</a></li>
          </ul>
        </div>
        <div class="footer-qr">
          <h4>群接龙入口</h4>
          <img src="../assets/images/jielong-qrcode.png" alt="群接龙小程序码" width="130" height="121" loading="lazy" />
          <div class="qr-label">长按识别参与接龙</div>
        </div>
      </div>
      <div class="copyright">
        <span>© 2026 菜刀.cn · 加厚斩骨刀专卖</span>
        <span>本站商品通过微信群接龙下单与成交</span>
      </div>
    </div>
  </footer>

  <script src="../assets/js/main.js" defer></script>
</body>
</html>'''


def faq_jsonld(faq):
    items = ',\n'.join(
        '      {\n        "@type": "Question",\n        "name": %s,\n        "acceptedAnswer": { "@type": "Answer", "text": %s }\n      }' % (
            json_str(q), json_str(a))
        for q, a in faq)
    return '''  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
%s
    ]
  }
  </script>''' % items


def json_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ') + '"'


def render_article(a):
    faq_html = '\n'.join(
        '        <details>\n          <summary>%s</summary>\n          <div class="faq-body">%s</div>\n        </details>' % (q, ans)
        for q, ans in a['faq'])
    related_html = '\n'.join('          <li><a href="%s">%s</a></li>' % (u, t) for u, t in a['related'])
    body = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{a['meta_title'].replace('｜菜刀.cn', '')}｜菜刀.cn</title>
  <meta name="description" content="{a['meta_desc']}" />
  <meta name="keywords" content="{a['keywords']}" />
  <link rel="canonical" href="https://菜刀.cn/articles/{a['slug']}.html" />
  <meta property="og:type" content="article" />
  <meta property="og:title" content="{a['title']}" />
  <meta property="og:description" content="{a['meta_desc']}" />
  <link rel="stylesheet" href="../assets/css/style.css" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "{a['title']}",
    "datePublished": "{DATE}",
    "dateModified": "{DATE}",
    "author": {{ "@type": "Organization", "name": "菜刀.cn" }},
    "publisher": {{ "@type": "Organization", "name": "菜刀.cn" }}
  }}
  </script>
{faq_jsonld(a['faq'])}
</head>
<body>
{HEADER}

  <main class="container">
    <div class="breadcrumb"><a href="../index.html">首页</a><span class="sep">/</span><a href="index.html">文章中心</a><span class="sep">/</span>{a['cat_label']}</div>

    <article class="prose">
      <h1>{a['title']}</h1>
      <div class="article-meta">分类：{a['cat_label']} ｜ 更新：{DATE} ｜ 阅读约 4 分钟</div>

      {a['intro']}

      {a['sections']}

      <h2>常见问题</h2>
      <div class="faq">
{faq_html}
      </div>

      <div class="related-links">
        <h2>相关阅读</h2>
        <ul>
{related_html}
        </ul>
      </div>
    </article>
  </main>

{FOOTER}'''
    return body


# ============ 3 篇文章内容 ============
ARTICLES = []

ARTICLES.append(dict(
    slug='mianbaoda-bu-cizu-sheji',
    title='面包刀不锯齿设计：平刃切面包为什么更好',
    meta_title='面包刀不锯齿设计：平刃切面包为什么更好',
    meta_desc='面包刀为什么不做锯齿？平刃切面包能压出更完整的面包组织、不碎不压扁。本文讲清平刃与锯齿的适用场景，家庭怎么配一把好用的面包刀。',
    keywords='面包刀不锯齿,面包刀平刃,锯齿刀平刃区别,切面包刀,家庭刀具配置',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>面包刀不锯齿（平刃）设计更常见，因为切面包讲究"压而不锯"：平刃下压能完整断开面包组织，锯齿则适合带硬壳的欧包。</strong>家庭配刀时按需选择即可。</p>
      <p>这与中式斩骨刀是两套逻辑：切软面包用平刃，砍硬骨用厚刀。</p>''',
    sections='''<h2>平刃与锯齿的分工</h2>
      <table>
        <thead><tr><th>刃型</th><th>擅长</th><th>短板</th></tr></thead>
        <tbody>
          <tr><td>平刃（长刃）</td><td>软面包、蛋糕、番茄——下压成片、不压扁组织</td><td>切硬壳欧包易打滑</td></tr>
          <tr><td>锯齿</td><td>硬壳欧包、菠萝——咬合切入硬壳</td><td>切软面包容易压碎、撕扯</td></tr>
        </tbody>
      </table>

      <h2>为什么切软面包用平刃更稳</h2>
      <ul>
        <li><strong>下压力</strong>：平刃靠重力下压，面包组织被"压断"而非"锯碎"；</li>
        <li><strong>不粘不碎</strong>：无锯齿牵拉，切面平整、面包不塌；</li>
        <li><strong>好清洗</strong>：平刃无沟槽，不藏面包屑。</li>
      </ul>

      <h2>家庭怎么配</h2>
      <p>多数家庭<strong>一把长平刃面包刀（20~25cm 带锯齿尾或纯平）已够用</strong>；常烤欧包再加一把锯齿刀即可。预算有限时，优先保证主力斩切刀，再补面包刀。主力斩切仍推荐<a href="../products/jiahou-zhangu-dao.html">本站加厚斩骨刀</a>，与面包刀各司其职。</p>''',
    faq=[
        ('面包刀为什么不锯齿？', '切软面包讲究下压成片，平刃更能完整断开面包组织、不压扁；锯齿适合硬壳欧包。'),
        ('平刃和锯齿刀能混用吗？', '可以但效果打折：平刃切硬欧包易打滑，锯齿切软面包易碎，按场景选对刃型更顺手。'),
        ('家庭需要面包刀吗？', '常切面包、蛋糕、番茄的家庭值得配一把 20~25cm 长刀；用主厨刀也能切，但专用刀切面更完整。'),
    ],
    related=[
        ('zhongshi-caidao-vs-xishi-chudao.html', '中式菜刀 vs 西式厨刀'),
        ('chushi-dao-vs-zhuchu-dao.html', '厨师刀和主厨刀的区别'),
        ('caidao-chicun-zenme-xuan.html', '菜刀尺寸怎么选'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='taijihe-jin-caidao',
    title='钛合金菜刀有哪些？优缺点与适合人群',
    meta_title='钛合金菜刀有哪些？优缺点与适合人群',
    meta_desc='钛合金菜刀有哪些？轻、防锈、耐腐蚀，但硬度通常低于高碳钢。本文客观梳理钛合金刀的特点、价格区间与适合人群，基于公开资料整理。',
    keywords='钛合金菜刀,钛合金刀具,钛刀优缺点,轻量化刀具,防锈刀具',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>钛合金菜刀以轻、防锈、耐腐蚀为卖点，但硬度和刃口保持性通常低于高碳钢。</strong>它不是"全能升级"，而是特定场景的选择。</p>
      <p>本文基于公开资料整理其特点与适合人群，不替任何品牌背书。</p>''',
    sections='''<h2>钛合金刀的典型特点</h2>
      <table>
        <thead><tr><th>维度</th><th>钛合金</th><th>常见不锈钢/碳钢</th></tr></thead>
        <tbody>
          <tr><td>重量</td><td>轻，长时间切菜手腕负担小</td><td>视钢材与刀型而定</td></tr>
          <tr><td>防锈</td><td>优，几乎不生锈</td><td>不锈钢较好，碳钢需保养</td></tr>
          <tr><td>硬度/保持性</td><td>通常偏低，需勤磨</td><td>高碳钢锋利且持久</td></tr>
          <tr><td>价格</td><td>偏高，工艺溢价明显</td><td>区间跨度大</td></tr>
        </tbody>
      </table>

      <h2>适合谁</h2>
      <ul>
        <li>追求<strong>轻量</strong>、手臂易酸痛的人；</li>
        <li>懒得保养刀具、怕生锈的家庭；</li>
        <li>户外、露营等怕腐蚀场景。</li>
      </ul>

      <h2>不太适合谁</h2>
      <ul>
        <li>常砍硬骨、需要高硬度的用户（钛合金偏软，斩骨易钝）；</li>
        <li>追求极致锋利度、不愿频繁磨刀的重度使用者。</li>
      </ul>

      <h2>选购提醒</h2>
      <p>注意区分"钛涂层/钛色"与"纯钛/钛合金刀身"：前者是装饰涂装，后者才是材质优势。预算敏感时，一把可靠的不锈钢斩切刀更实用；砍骨需求见<a href="zhangu-dao-zenme-xuan.html">斩骨刀怎么选</a>，本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>主打耐用抗冲击。</p>''',
    faq=[
        ('钛合金菜刀有哪些优点？', '轻、防锈、耐腐蚀，适合长时间切菜和户外场景；缺点是硬度与保持性通常偏低。'),
        ('钛合金刀值得买吗？', '看需求：重轻量、防锈、怕保养可考虑；常砍硬骨、追求锋利持久则不锈钢/碳钢更合适。'),
        ('钛色刀身就是钛合金吗？', '不一定。钛色可能是涂层或涂装，只有明确标注刀身材质（纯钛/钛合金）才有材质优势。'),
    ],
    related=[
        ('caidao-caizhi-zenme-xuan.html', '菜刀材质怎么选'),
        ('damoshige-caidao-zhidi.html', '大马士革钢菜刀值得买吗'),
        ('buxiugang-caidao-napa-zi-hao.html', '不锈钢菜刀哪个牌子好'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='jiaocao-gan-jin-jin-caidao',
    title='夹层钢菜刀和普通钢区别：三层钢为什么贵',
    meta_title='夹层钢菜刀和普通钢区别：三层钢为什么贵',
    meta_desc='夹层钢（多层复合钢）菜刀和普通钢区别在哪？三层结构兼顾硬度与韧性，但价格高、辨别难。本文讲清原理、优缺点与选购避坑要点。',
    keywords='夹层钢菜刀,多层复合钢,三层钢刀,大马士革与普通钢,刀具钢材选择',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>夹层钢（多层复合钢）通过软硬钢材叠合，兼顾硬度与韧性。</strong>普通单层钢要么硬而脆、要么软而钝，夹层结构试图取两者之长，但成本与工艺要求也更高。</p>
      <p>选购时别只看"层数"宣传，要看核心刃材与整体做工。</p>''',
    sections='''<h2>原理：软硬搭配</h2>
      <table>
        <thead><tr><th>结构</th><th>特点</th><th>代价</th></tr></thead>
        <tbody>
          <tr><td>普通单层钢</td><td>成本低，性能由单一钢材决定</td><td>硬则脆、软则钝</td></tr>
          <tr><td>双/三层复合</td><td>硬刃材+软背材，坚韧不易崩</td><td>贵、工艺要求高</td></tr>
          <tr><td>大马士革（多层锻打）</td><td>兼具韧性与花纹美观</td><td>溢价高，花纹≠性能</td></tr>
        </tbody>
      </table>

      <h2>和普通钢的实际差异</h2>
      <ul>
        <li><strong>抗冲击</strong>：软背材吸收冲击，砍硬物更不易崩口；</li>
        <li><strong>磨刀</strong>：刃口硬钢保持锋利，背材好塑形；</li>
        <li><strong>防锈</strong>：常用防锈背材可提升耐腐蚀性；</li>
        <li><strong>价格</strong>：工艺与材料成本决定售价明显更高。</li>
      </ul>

      <h2>选购避坑</h2>
      <ul>
        <li>别为"层数"买单：层数多不代表刃材好；</li>
        <li>确认<strong>核心刃材牌号</strong>（如 VG10、SG2 等）而非只看花纹；</li>
        <li>家用斩切刀，普通好钢+合理结构已够用；预算有限不必追多层复合。</li>
      </ul>
      家用以耐用为先，可参考<a href="caidao-caizhi-zenme-xuan.html">菜刀材质怎么选</a>；砍骨多仍推荐<a href="../products/jiahou-zhangu-dao.html">本站加厚斩骨刀</a>的厚刀结构，而非依赖钢材层数。</p>''',
    faq=[
        ('夹层钢和普通钢区别大吗？', '有：夹层结构软硬搭配，抗冲击与防锈更好，但更贵；家用普通好钢已够，不必盲目追层数。'),
        ('多层锻打=大马士革吗？', '常见叫法接近，但"大马士革"严格指特定锻打工艺；层数多不等于性能强，关键是刃材。'),
        ('家庭需要三层钢刀吗？', '预算充足、追求手感与防锈可考虑；预算有限时，一把可靠的不锈钢斩切刀更实用。'),
    ],
    related=[
        ('caidao-caizhi-zenme-xuan.html', '菜刀材质怎么选'),
        ('damoshige-caidao-zhidi.html', '大马士革钢菜刀值得买吗'),
        ('5mm-jiahou-zhangu-dao.html', '5mm 加厚斩骨刀怎么样'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))


EXCERPTS = {
    'mianbaoda-bu-cizu-sheji': '面包刀不锯齿设计：平刃切软面包能压出完整组织、不碎不压扁；锯齿适合硬壳欧包，家庭按需配置即可。',
    'taijihe-jin-caidao': '钛合金菜刀轻、防锈、耐腐蚀，但硬度与保持性偏低。适合重轻量、怕保养的人；常砍硬骨者仍选不锈钢/碳钢。',
    'jiaocao-gan-jin-jin-caidao': '夹层钢通过软硬钢材叠合兼顾硬度与韧性，比普通单层钢抗冲击、防锈更好，但更贵；别只看层数，要看刃材。',
}


def main():
    # 1. 生成文章页
    for a in ARTICLES:
        path = os.path.join(ROOT, 'articles', a['slug'] + '.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(render_article(a))
        print('生成文章:', a['slug'] + '.html')

    # 2. 更新 articles/index.html
    idx_path = os.path.join(ROOT, 'articles', 'index.html')
    with open(idx_path, encoding='utf-8') as f:
        idx = f.read()
    items = []
    for a in ARTICLES:
        items.append(
            '      <div class="article-item" data-cat="%s">\n'
            '        <div>\n'
            '          <h3><a href="%s.html">%s</a></h3>\n'
            '          <p>%s</p>\n'
            '        </div>\n'
            '        <span class="meta">%s · %s</span>\n'
            '      </div>' % (a['cat'], a['slug'], a['title'], EXCERPTS[a['slug']], a['cat_label'], DATE))
    block = '\n'.join(items) + '\n'
    marker = '<div class="article-list" style="margin-bottom: 56px;">'
    if block.strip() not in idx:
        idx = idx.replace(marker, marker + '\n' + block, 1)
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(idx)
        print('更新文章中心列表: +3 条')
    else:
        print('文章中心列表: 已存在，跳过')

    # 3. 更新 sitemap.xml
    sm_path = os.path.join(ROOT, 'sitemap.xml')
    with open(sm_path, encoding='utf-8') as f:
        sm = f.read()
    urls = ''.join(
        '  <url><loc>https://菜刀.cn/articles/%s.html</loc><lastmod>%s</lastmod><priority>0.8</priority></url>\n' % (a['slug'], DATE)
        for a in ARTICLES)
    sm = sm.replace('</urlset>', urls + '</urlset>')
    with open(sm_path, 'w', encoding='utf-8') as f:
        f.write(sm)
    print('更新 sitemap.xml: +3 个 URL')

    # 4. 首页"最新文章"轮换（保留第1篇，换后两篇为新文章）
    home_path = os.path.join(ROOT, 'index.html')
    with open(home_path, encoding='utf-8') as f:
        home = f.read()
    old_card2 = '''        <div class="article-card">
          <span class="cat">选购指南</span>
          <h3><a href="articles/caidao-tai-qing-haoyong.html">菜刀太轻好不好用？重量怎么选才顺手</a></h3>
          <p>太轻砍骨没分量、易崩。按用途定重量：切片刀 200~300g，斩骨刀 500g 以上。</p>
          <span class="date">2026-12-07</span>
        </div>'''
    new_card2 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/mianbaoda-bu-cizu-sheji.html">面包刀不锯齿设计：平刃切面包为什么更好</a></h3>
          <p>平刃下压成片、切面完整；锯齿适合硬壳欧包。家庭按需配置即可。</p>
          <span class="date">2026-12-09</span>
        </div>'''
    old_card3 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/chushi-dao-vs-zhuchu-dao.html">厨师刀和主厨刀的区别：家庭该选哪种</a></h3>
          <p>两者常被混用但定位不同。对比功能、尺寸、刀型，给出家庭配刀建议。</p>
          <span class="date">2026-12-07</span>
        </div>'''
    new_card3 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/taijihe-jin-caidao.html">钛合金菜刀有哪些？优缺点与适合人群</a></h3>
          <p>轻、防锈、耐腐蚀，但硬度偏低。适合重轻量、怕保养的人；常砍硬骨仍选碳钢。</p>
          <span class="date">2026-12-09</span>
        </div>'''
    if old_card2 in home:
        home = home.replace(old_card2, new_card2, 1)
    if old_card3 in home:
        home = home.replace(old_card3, new_card3, 1)
    with open(home_path, 'w', encoding='utf-8') as f:
        f.write(home)
    print('更新首页最新文章: 轮换 2 篇')


if __name__ == '__main__':
    main()
