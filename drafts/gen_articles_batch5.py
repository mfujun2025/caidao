#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""菜刀.cn 第五批 SEO 文章生成器（5 篇）
选词来源：keywords-seo-longtail.md 后续选题优先级
产出：articles/<slug>.html + 更新 articles/index.html + sitemap.xml + 首页最新文章
"""
import os

ROOT = r'D:/caidao_deploy'
DATE = '2026-12-07'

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


# ============ 5 篇文章内容 ============
ARTICLES = []

ARTICLES.append(dict(
    slug='caidao-tai-qing-haoyong',
    title='菜刀太轻好不好用？重量怎么选才顺手',
    meta_title='菜刀太轻好不好用？重量怎么选才顺手',
    meta_desc='菜刀太轻好不好用？太轻切菜省力但砍骨没分量、易崩。重量要看用途：切片刀 200~300g、斩骨刀 500g 以上。本文按场景给出重量选择建议。',
    keywords='菜刀太轻好不好用,菜刀重量怎么选,菜刀多重合适,菜刀轻重,斩骨刀重量',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>菜刀太轻好不好用？要分场景：切菜太轻没问题，但砍骨、剁肉太轻的刀没分量、易变形甚至崩口，反而难用。</strong>没有"越轻越好"，只有"按用途选对重量"。</p>
      <p>重量由<strong>刀型、厚度、尺寸</strong>共同决定，关键匹配你的主要用途。</p>''',
    sections='''<h2>不同用途的重量参考</h2>
      <table>
        <thead><tr><th>用途</th><th>建议重量</th><th>说明</th></tr></thead>
        <tbody>
          <tr><td>切片切菜</td><td>200~300g</td><td>轻快省力，长时间切菜手腕不累</td></tr>
          <tr><td>斩切两用</td><td>400~600g</td><td>兼顾切菜与斩剁，均衡之选</td></tr>
          <tr><td>专用斩骨</td><td>600g 以上</td><td>越重越抗冲击，砍骨更稳</td></tr>
        </tbody>
      </table>

      <h2>太轻的刀会有什么影响</h2>
      <ul>
        <li><strong>切菜</strong>：太轻通常没问题，甚至更省力；</li>
        <li><strong>斩剁</strong>：太轻没惯性，砍骨要用力压，刀易变形、崩口；</li>
        <li><strong>手感</strong>：过轻显得廉价、操控稳定性差。</li>
      </ul>

      <h2>太重也不行</h2>
      <p>斩骨刀并非越重越好：<strong>700g 以上长期使用手腕负担大</strong>，且挥动空间受限。家用以 500~875g 的斩切两用刀最均衡。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>重 875g，属家用可接受偏重区间，砍骨省力。更多参数见<a href="zhangu-dao-zenme-xuan.html">斩骨刀怎么选</a>。</p>''',
    faq=[
        ('菜刀太轻好不好用？', '切菜太轻没问题，砍骨太轻没分量易崩。按用途选：切片刀 200~300g，斩骨刀 500g 以上。'),
        ('菜刀多重最合适？', '家用斩切两用 400~600g 最均衡；纯切菜选轻的，砍骨多的选重些。'),
        ('菜刀越重越好吗？', '不是。斩骨刀 700g 以上手腕负担大，且挥动空间受限，家用 500~875g 较合适。'),
    ],
    related=[
        ('zhangu-dao-zenme-xuan.html', '斩骨刀怎么选：厚度、重量、材质'),
        ('5mm-jiahou-zhangu-dao.html', '5mm 加厚斩骨刀怎么样'),
        ('caidao-chicun-zenme-xuan.html', '菜刀尺寸怎么选'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀（875g）'),
    ],
))
ARTICLES.append(dict(
    slug='caidao-fanghu-shouba',
    title='菜刀防滑手柄重要吗？湿手操作安全指南',
    meta_title='菜刀防滑手柄重要吗？湿手操作安全指南',
    meta_desc='菜刀防滑手柄重要吗？湿手切菜是多数家庭常态，手柄防滑直接关系安全。本文讲清防滑手柄的重要性、常见防滑设计与选购要点。',
    keywords='菜刀防滑手柄,菜刀手柄防滑,湿手切菜,防滑刀具,刀具安全',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>菜刀防滑手柄很重要，尤其你经常湿手、剁骨或长时间切菜。</strong>手柄打滑是最常见的切伤原因之一。</p>
      <p>选购时重点看手柄材质、防滑纹路、握感贴合度，以及刀柄与刀身的连接牢固程度。</p>''',
    sections='''<h2>为什么湿手时防滑更关键</h2>
      <ul>
        <li><strong>水膜降低摩擦</strong>：手上有水或油时，光滑手柄摩擦系数大幅下降；</li>
        <li><strong>挥砍发力</strong>：剁骨、切冻肉需要下压力，打滑更容易失控；</li>
        <li><strong>湿手频率高</strong>：多数家庭习惯不擦干就切菜，防滑不是奢侈品。</li>
      </ul>

      <h2>常见的防滑设计</h2>
      <table>
        <thead><tr><th>设计</th><th>效果</th><th>注意</th></tr></thead>
        <tbody>
          <tr><td>橡胶/TPR 包胶手柄</td><td>湿态摩擦高、吸汗</td><td>劣质胶易老化开裂</td></tr>
          <tr><td>凹凸防滑纹路</td><td>增加摩擦、导水</td><td>凹槽藏污，需易清洗</td></tr>
          <tr><td>人体工学曲面</td><td>贴合掌心、不易脱手</td><td>过大手型可能握不拢</td></tr>
          <tr><td>一体成型柄</td><td>无铆钉缝隙、更牢固</td><td>成本更高，做工要均匀</td></tr>
        </tbody>
      </table>

      <h2>选购防滑手柄的 4 个要点</h2>
      <ol>
        <li><strong>看材质</strong>：木质需保养、塑料光滑易滑，橡胶或带防滑纹的手柄更稳妥；</li>
        <li><strong>试湿握</strong>：湿手握住下压，感觉是否稳定；</li>
        <li><strong>看连接</strong>：柄与刀身铆接是否牢靠、有无缝隙积水；</li>
        <li><strong>配重量</strong>：手柄防滑配合整刀重量，挥砍更有掌控。</li>
      </ol>
      本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>配一体锻打手柄，剁骨发力时更稳。日常切菜也可搭配轻快<a href="xiaocaidao-bianxie-shiyong.html">小编小裁刀</a>，但主刀仍建议优先防滑手柄。</p>''',
    faq=[
        ('菜刀防滑手柄重要吗？', '重要。湿手切菜、剁骨时手柄打滑是常见切伤原因，带防滑纹路或橡胶包胶的手柄更安全。'),
        ('什么材质手柄防滑好？', '橡胶/TPR 包胶湿态摩擦较高，其次是带凹凸防滑纹路的手柄；光滑塑料与久用木质易滑。'),
        ('湿手切菜安全吗？', '能尽量擦干更好。若必须湿手，选防滑手柄、不要过轻、刀身稳固，可显著降低打滑风险。'),
    ],
    related=[
        ('caidao-xuangou-wuqu.html', '菜刀选购五问'),
        ('zhangu-dao-zenme-xuan.html', '斩骨刀怎么选'),
        ('caidao-tai-qing-haoyong.html', '菜刀太轻好不好用'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='chushi-dao-vs-zhuchu-dao',
    title='厨师刀和主厨刀的区别：家庭该选哪种',
    meta_title='厨师刀和主厨刀的区别：家庭该选哪种',
    meta_desc='厨师刀和主厨刀常被混用，但定位不同。本文对比功能、尺寸、刀型，说明家庭该选哪种，避免买错刀型。',
    keywords='厨师刀和主厨刀区别,厨师刀,主厨刀,chef knife,家庭刀具',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>厨师刀和主厨刀在很多语境下指同一把"主厨主力刀"，但严格说：主厨刀（Chef's Knife）是西式全能主力刀，厨师刀常指专业厨师用的多功能刀具统称。</strong>家庭一般选一把 20~30cm 的主厨刀即可覆盖多数切配。</p>
      <p>如果主要做中式斩切，则更推荐<a href="zhangu-dao-zenme-xuan.html">中式斩骨刀/切片刀</a>，刀型与西式主厨刀不同。</p>''',
    sections='''<h2>两者的核心差异</h2>
      <table>
        <thead><tr><th>维度</th><th>主厨刀 Chef's Knife</th><th>厨师刀（泛称）</th></tr></thead>
        <tbody>
          <tr><td>定位</td><td>西式厨房主力刀</td><td>专业厨师刀具统称</td></tr>
          <tr><td>常见长度</td><td>20~30cm</td><td>视用途而定</td></tr>
          <tr><td>刀尖</td><td>斜切刀尖（Sheep's Foot / Grind）</td><td>多样</td></tr>
          <tr><td>适合</td><td>切、片、剁馅、切蔬</td><td>按职业场景</td></tr>
        </tbody>
      </table>

      <h2>家庭该选哪种</h2>
      <ul>
        <li><strong>以西餐、烘焙、蔬果为主</strong>：一把 20~24cm 主厨刀最实用；</li>
        <li><strong>以中餐斩切、剁骨为主</strong>：选中式切片刀或斩骨刀，不必硬上西式主厨刀；</li>
        <li><strong>预算有限</strong>：先配一把主力刀，再按短板补小刀，而不是一次买齐。</li>
      </ul>

      <h2>别被"刀型"迷惑</h2>
      <p>商家常把任何主力刀都叫"厨师刀"。家庭选购时，先明确<strong>主要菜系与用途</strong>，再看刀型：中式斩切用<a href="../products/jiahou-zhangu-dao.html">中式厚刀</a>更顺手；西式切配用主厨刀。参考<a href="zhangu-dao-he-qiepian-dao-de-qubie.html">斩骨刀与切片刀区别</a>选对主力。</p>''',
    faq=[
        ('厨师刀和主厨刀是一样的吗？', '日常常被混用。严格说主厨刀是西式主力刀，厨师刀是泛指；家庭选主力刀即可，不必纠结名词。'),
        ('家庭需要主厨刀吗？', '以西餐烘焙为主适合 20~30cm 主厨刀；以中餐斩剁为主更适合中式切片刀或斩骨刀。'),
        ('家庭配几把刀够？', '一把主力刀 + 一把小刀通常够用；预算足再补面包刀、水果刀等专用刀。'),
    ],
    related=[
        ('zhangu-dao-he-qiepian-dao-de-qubie.html', '斩骨刀和切片刀的区别'),
        ('zhongshi-caidao-vs-xishi-chudao.html', '中式菜刀 vs 西式厨刀'),
        ('zhangu-dao-zenme-xuan.html', '斩骨刀怎么选'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-pifa-changjia',
    title='菜刀批发厂家渠道：如何找到靠谱供应商',
    meta_title='菜刀批发厂家渠道：如何找到靠谱供应商',
    meta_desc='菜刀批发厂家渠道怎么选？直接对接厂家可省中间环节，适合餐饮采购、团购与礼品定制。本文给出找厂家的途径与避坑要点。',
    keywords='菜刀批发厂家,刀具批发渠道,餐饮刀具采购,菜刀团购,工厂直供',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>找菜刀批发厂家，核心是确认对方是否"有产能、有品控、可追溯"。</strong>餐饮采购、酒店备货、团购礼品都可对接厂家，但需防小作坊以次充好。</p>
      <p>建议优先选支持样品确认、明确起订量与售后的厂家，而不是只看单价最低。</p>''',
    sections='''<h2>常见找厂家途径</h2>
      <table>
        <thead><tr><th>途径</th><th>优点</th><th>风险</th></tr></thead>
        <tbody>
          <tr><td>产业带（如阳江、义乌）</td><td>货源集中、可验厂</td><td>需筛选，鱼龙混杂</td></tr>
          <tr><td>品牌工厂直营</td><td>品控更稳、有售后</td><td>起订量与价格偏高</td></tr>
          <tr><td>线上 B2B 平台</td><td>比价方便、可查资质</td><td>图文与实物可能有差异</td></tr>
          <tr><td>本地经销商</td><td>物流快、可当面验货</td><td>价格含渠道加价</td></tr>
        </tbody>
      </table>

      <h2>对接厂家的 5 个关键问题</h2>
      <ol>
        <li>能否提供<strong>样品</strong>与实测参数（刀厚、重量、钢材）？</li>
        <li>起订量、交期、是否支持<strong>定制刻字/包装</strong>？</li>
        <li>售后政策：断裂、生锈如何处理？</li>
        <li>是否支持<strong>验厂</strong>或提供工厂实拍？</li>
        <li>物流破损谁负责？</li>
      </ol>

      <h2>避坑要点</h2>
      <ul>
        <li>低价"加厚刀"可能只是钢材薄、表面镀层；</li>
        <li>不要只看报价单，要求寄样并核对钢材与刃口；</li>
        <li>大批量先小单试单，再放量。</li>
      </ul>
      家用少量也可关注<a href="caidao-duoshao-qian.html">菜刀价格区间</a>，避免团购价反贵于零售价。</p>''',
    faq=[
        ('菜刀批发厂家怎么找？', '可从产业带（阳江等）、品牌工厂直营、线上 B2B 平台入手；关键是要样品、验厂、明确售后。'),
        ('餐饮采购刀具注意什么？', '注意钢材、刀厚、重量与耐用性，要求提供参数与样品，避免低价劣质刀影响出餐效率。'),
        ('厂家直供一定便宜吗？', '通常比渠道便宜，但起订量与物流成本会影响总价；先小单试单更稳妥。'),
    ],
    related=[
        ('caidao-duoshao-qian.html', '菜刀多少钱一把合适'),
        ('caidao-tao-xingjiabi.html', '菜刀怎么选性价比'),
        ('jiudian-shangyong-kan-dao.html', '酒店商用砍刀'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='xiaozhong-jingpin-caidao',
    title='小众精品菜刀推荐：值得关注的精品方向',
    meta_title='小众精品菜刀推荐：值得关注的精品方向｜基于公开资料整理',
    meta_desc='小众精品菜刀推荐：小众品牌做工扎实、性价比高，但渠道少。本文列出值得关注的精品方向与挑选标准。基于公开资料整理。',
    keywords='小众菜刀推荐,精品菜刀,手工刀具,小众品牌刀具,高性价比刀具',
    cat='pinpai', cat_label='品牌评测',
    intro='''<p><strong>小众精品菜刀通常指：非大众头部品牌、但做工扎实、钢材或工艺有亮点的刀具。</strong>它们往往性价比高，但渠道少、信息不对称。</p>
      <p>本文不替任何品牌做背书，仅基于公开资料整理方向与挑选标准。</p>''',
    sections='''<h2>小众精品刀的常见亮点</h2>
      <table>
        <thead><tr><th>方向</th><th>典型特点</th><th>适合人群</th></tr></thead>
        <tbody>
          <tr><td>手工锻打</td><td>钢材扎实、刀型厚重</td><td>看重耐用与手感</td></tr>
          <tr><td>地方工坊</td><td>小批量、工艺特色</td><td>喜欢差异化</td></tr>
          <tr><td>出口转内销</td><td>符合外标、品控稳</td><td>预算中等、求稳</td></tr>
          <tr><td>性价比钢材款</td><td>主流钢材+合理定价</td><td>实用主义</td></tr>
        </tbody>
      </table>

      <h2>挑选小众刀的 4 条标准</h2>
      <ol>
        <li><strong>钢材可追溯</strong>：明确钢材牌号或产地；</li>
        <li><strong>做工均匀</strong>：刃口、手柄、锻纹无明显瑕疵；</li>
        <li><strong>售后清晰</strong>：有退换与断裂处理说明；</li>
        <li><strong>口碑可查</strong>：有真实用户评价，而非仅广告。</li>
      </ol>

      <h2>别为"小众"付过高溢价</h2>
      <p>小众不等于更贵或更好。家用主力刀建议结合<a href="caidao-tao-xingjiabi.html">性价比</a>与用途选择；砍骨多可看<a href="../products/jiahou-zhangu-dao.html">本站加厚斩骨刀</a>。品牌对比可参考<a href="chushi-caidao-pinpai.html">厨氏菜刀品牌</a>与<a href="guochan-caidao-shida-pinpai.html">国产菜刀十大牌子</a>。</p>''',
    faq=[
        ('小众菜刀一定更好吗？', '不一定。小众可能做工扎实、渠道少，但需看钢材、做工与售后，避免为"小众"标签付高溢价。'),
        ('怎么判断小众刀值不值得买？', '看钢材是否可追溯、做工是否均匀、售后是否清晰、口碑是否真实；建议先小量试用。'),
        ('小众刀和头部品牌怎么选？', '预算足且重品牌售后选头部；重性价比与工艺特色可关注小众，但务必核实参数与口碑。'),
    ],
    related=[
        ('chushi-caidao-pinpai.html', '厨氏菜刀品牌'),
        ('guochan-caidao-shida-pinpai.html', '国产菜刀十大牌子'),
        ('caidao-tao-xingjiabi.html', '菜刀怎么选性价比'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))


EXCERPTS = {
    'caidao-tai-qing-haoyong': '菜刀太轻好不好用？太轻切菜省力但砍骨没分量、易崩。重量要看用途：切片刀 200~300g、斩骨刀 500g 以上。',
    'caidao-fanghu-shouba': '菜刀防滑手柄重要吗？湿手操作时防滑直接关系安全。本文讲清防滑手柄的重要性、常见防滑设计与选购要点。',
    'chushi-dao-vs-zhuchu-dao': '厨师刀和主厨刀区别：两者常被混用，但定位不同。本文对比功能、尺寸、刀型，说明家庭该选哪种。',
    'caidao-pifa-changjia': '菜刀批发厂家渠道：直接对接厂家能省中间环节，适合餐饮采购与团购。本文给出找厂家的途径与避坑要点。',
    'xiaozhong-jingpin-caidao': '小众精品菜刀推荐：小众品牌做工扎实、性价比高，但渠道少。本文列出值得关注的精品方向与挑选标准。基于公开资料整理。',
}


def main():
    # 1. 生成文章页
    for a in ARTICLES:
        path = os.path.join(ROOT, 'articles', a['slug'] + '.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(render_article(a))
        print('生成文章:', a['slug'] + '.html')

    # 2. 更新 articles/index.html：插入 5 条列表项到列表最前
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
        print('更新文章中心列表: +5 条')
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
    print('更新 sitemap.xml: +5 个 URL')

    # 4. 首页"最新文章"轮换（保留第1篇，换后两篇为新文章）
    home_path = os.path.join(ROOT, 'index.html')
    with open(home_path, encoding='utf-8') as f:
        home = f.read()
    old_card2 = '''        <div class="article-card">
          <span class="cat">品牌评测</span>
          <h3><a href="articles/ri-ben-saidaoji-caidao.html">日本堺刀司菜刀怎么样？进口刀具值不值得买</a></h3>
          <p>锋利度与工艺出色，但溢价明显、刀型偏日式。本文分析其优缺点与适合人群。</p>
          <span class="date">2026-12-05</span>
        </div>'''
    new_card2 = '''        <div class="article-card">
          <span class="cat">选购指南</span>
          <h3><a href="articles/caidao-tai-qing-haoyong.html">菜刀太轻好不好用？重量怎么选才顺手</a></h3>
          <p>太轻砍骨没分量、易崩。按用途定重量：切片刀 200~300g，斩骨刀 500g 以上。</p>
          <span class="date">2026-12-07</span>
        </div>'''
    old_card3 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/damoshige-caidao-zhidi.html">大马士革钢菜刀值得买吗？花纹与性能的真实价值</a></h3>
          <p>花纹美观但多为装饰溢价。拆解大马士革工艺与真实锋利度，避免为外观买单。</p>
          <span class="date">2026-12-05</span>
        </div>'''
    new_card3 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/chushi-dao-vs-zhuchu-dao.html">厨师刀和主厨刀的区别：家庭该选哪种</a></h3>
          <p>两者常被混用但定位不同。对比功能、尺寸、刀型，给出家庭配刀建议。</p>
          <span class="date">2026-12-07</span>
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
