#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""菜刀.cn 第九批 SEO 文章生成器（5 篇）
选词来源：keywords-seo-longtail.md 剩余选题
产出：articles/<slug>.html + 更新 articles/index.html + sitemap.xml + 首页最新文章
"""
import os

ROOT = r'D:/caidao_deploy'
DATE = '2026-12-19'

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
    slug='caidao-duodajiumo-yici',
    title='菜刀多久磨一次合适？家用磨刀频率指南',
    meta_title='菜刀多久磨一次合适？家用磨刀频率指南',
    meta_desc='菜刀多久磨一次？频率取决于使用频率、钢材和刀型。本文给出家用磨刀周期参考与自测方法，避免过度打磨损伤刀刃。',
    keywords='菜刀多久磨一次,磨刀频率,菜刀多久磨锋利,家用磨刀周期,菜刀钝了怎么办',
    cat='baoyang', cat_label='使用保养',
    intro='''<p><strong>菜刀多久磨一次没有固定答案：日常家用一般 1~3 个月磨一次，砍骨刀因刃口受力大可适当增加频率。</strong>关键不是看日历，而是看刀是否真的变钝。</p>
      <p>频繁磨刀会磨损刀身、缩短寿命；拖太久不磨则切菜费力、易打滑。学会自测比记周期更重要。</p>''',
    sections='''<h2>磨刀频率参考</h2>
      <table>
        <thead><tr><th>使用强度</th><th>建议频率</th><th>说明</th></tr></thead>
        <tbody>
          <tr><td>轻度家用（每周几次）</td><td>2~3 个月一次</td><td>主要用于切菜切肉</td></tr>
          <tr><td>日常下厨（每天用）</td><td>4~8 周一次</td><td>高频使用刃口磨损快</td></tr>
          <tr><td>常砍骨/冻肉</td><td>按需，发现钝即磨</td><td>刃口受力大、易卷刃</td></tr>
          <tr><td>餐饮商用</td><td>每周甚至每天</td><td>出餐量大、要求锋利</td></tr>
        </tbody>
      </table>

      <h2>怎么判断该磨了</h2>
      <ul>
        <li><strong>切番茄打滑</strong>：轻压切不进、挤出水而非切开；</li>
        <li><strong>切肉拉扯</strong>：需要来回锯而不是一刀切断；</li>
        <li><strong>刃口发白反光</strong>：肉眼可见刃线变宽、不锋利。</li>
      </ul>

      <h2>别过度打磨</h2>
      <p>每次磨刀都会磨掉少量钢材，<strong>能荡刀（用荡刀棒理顺刃口）解决的小钝，就不必上磨刀石</strong>。方法见<a href="caidao-zenme-mo-fengli.html">菜刀怎么磨锋利</a>，工具选择见<a href="modaoshi-he-modaoqi-xuanze.html">磨刀石和磨刀器选择</a>。若刃口已崩缺，需先修刃，参考<a href="caidao-bengkou-xiufu.html">菜刀崩口了怎么办</a>。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>刃口偏耐用，日常无需频繁磨。</p>''',
    faq=[
        ('菜刀多久磨一次合适？', '轻度家用 2~3 个月一次，每天下厨 4~8 周一次，常砍骨按需；以切番茄打滑、切肉拉扯等自测为准。'),
        ('菜刀越常磨越好吗？', '不是。每次打磨都会磨损刀身，轻微钝化先用荡刀棒理顺刃口即可，无需频繁上磨刀石。'),
        ('怎么判断菜刀该磨了？', '切番茄打滑挤水、切肉需要来回锯、刃口发白反光，出现这些情况就该磨了。'),
    ],
    related=[
        ('caidao-zenme-mo-fengli.html', '菜刀怎么磨锋利'),
        ('modaoshi-he-modaoqi-xuanze.html', '磨刀石和磨刀器选择'),
        ('caidao-bengkou-xiufu.html', '菜刀崩口了怎么办'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-bengkou-xiufu',
    title='菜刀崩口了怎么办？崩刃修复与预防方法',
    meta_title='菜刀崩口了怎么办？崩刃修复与预防方法',
    meta_desc='菜刀崩口了怎么办？小崩口可自行修磨，大崩口建议专业处理。本文讲清崩刃原因、修复方法与预防措施。',
    keywords='菜刀崩口怎么办,菜刀崩刃修复,刀刃缺口,菜刀崩刃原因,刀具修复',
    cat='baoyang', cat_label='使用保养',
    intro='''<p><strong>菜刀崩口小的话可以自己用磨刀石修磨，缺口较大或刀身有裂纹则建议送专业维修或直接更换。</strong>崩刃多因用刀不当，而非刀本身质量问题。</p>
      <p>先判断崩口大小与成因，再决定修复方式，避免越修越糟。</p>''',
    sections='''<h2>崩口的常见原因</h2>
      <table>
        <thead><tr><th>原因</th><th>表现</th><th>预防</th></tr></thead>
        <tbody>
          <tr><td>砍硬物</td><td>刃口小缺口、卷刃</td><td>用专用斩骨刀，别用薄刃刀硬砍</td></tr>
          <tr><td>钢材偏脆</td><td>崩口较大、刃线不整</td><td>选韧性好的平衡型钢</td></tr>
          <tr><td>切割姿势不当</td><td>侧向用力导致崩刃</td><td>垂直下刀、避免撬</td></tr>
          <tr><td>刀刃磕碰硬物</td><td>局部小缺</td><td>刀刃悬空存放，不混放金属</td></tr>
        </tbody>
      </table>

      <h2>小崩口自己怎么修</h2>
      <ol>
        <li>用粗磨刀石先<strong>修平缺口</strong>，把崩口磨到与刃线齐平；</li>
        <li>再用中细目磨刀石恢复刃口与锋利度；</li>
        <li>最后荡刀理顺，试切确认无卡顿。</li>
      </ol>
      工具与手法见<a href="modaoshi-he-modaoqi-xuanze.html">磨刀石和磨刀器选择</a>、<a href="caidao-zenme-mo-fengli.html">菜刀怎么磨锋利</a>。

      <h2>什么情况别自己修</h2>
      <p>缺口深度超过 2mm、刃口出现裂纹、或刀身变形，自行修磨会<strong>越磨越短且难恢复刃线</strong>，建议找专业刀具维修点。若本来就是薄刀砍骨导致，换一把<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>更根本。钢材韧性的取舍见<a href="duogu-dao-yingdu-renxing.html">剁骨刀硬度和韧性平衡</a>。</p>''',
    faq=[
        ('菜刀崩口了能修吗？', '小崩口可用粗磨石修平缺口再恢复刃口；缺口深或有裂纹建议专业维修，自行修磨效果差。'),
        ('菜刀为什么会崩刃？', '常见是砍硬物、钢材偏脆、侧向用力或刀刃磕碰硬物，多数与用刀方式有关。'),
        ('怎么预防菜刀崩口？', '硬物用专用斩骨刀、垂直下刀不撬、刀刃悬空存放，选韧性好的钢材。'),
    ],
    related=[
        ('caidao-zenme-mo-fengli.html', '菜刀怎么磨锋利'),
        ('modaoshi-he-modaoqi-xuanze.html', '磨刀石和磨刀器选择'),
        ('duogu-dao-yingdu-renxing.html', '剁骨刀硬度和韧性平衡'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='buxiugang-vs-tangang-caidao',
    title='不锈钢菜刀和碳钢菜刀哪个好？两种钢材对比',
    meta_title='不锈钢菜刀和碳钢菜刀哪个好？两种钢材对比',
    meta_desc='不锈钢菜刀和碳钢菜刀哪个好？不锈钢防锈省心、碳钢锋利好磨。本文对比锋利度、保养、耐用性，帮你按使用习惯选。',
    keywords='不锈钢菜刀和碳钢哪个好,不锈钢刀碳钢刀对比,碳钢菜刀缺点,不锈钢菜刀优点,菜刀钢材选择',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>不锈钢菜刀防锈省心、适合大多数人；碳钢菜刀锋利度高、好磨，但需要勤保养防生锈。</strong>没有绝对好坏，看你的使用习惯。</p>
      <p>追求锋利手感且愿意保养选碳钢；怕麻烦、厨房潮湿选不锈钢。</p>''',
    sections='''<h2>两种钢材对比</h2>
      <table>
        <thead><tr><th>维度</th><th>不锈钢</th><th>碳钢</th></tr></thead>
        <tbody>
          <tr><td>锋利度</td><td>不错，保持性较好</td><td>上限高、锋利感强</td></tr>
          <tr><td>防锈</td><td>优，几乎不生锈</td><td>差，用后需擦干上油</td></tr>
          <tr><td>磨刀</td><td>稍难、需好磨石</td><td>容易磨、恢复快</td></tr>
          <tr><td>保养</td><td>省心</td><td>费心，需防酸碱</td></tr>
        </tbody>
      </table>

      <h2>各自适合谁</h2>
      <ul>
        <li><strong>不锈钢</strong>：家庭日常厨房、懒于保养、潮湿地区；</li>
        <li><strong>碳钢</strong>：追求极致锋利、愿意勤磨勤擦、喜欢刀刃变化的人。</li>
      </ul>

      <h2>折中方案</h2>
      <p>很多人最后选<strong>不锈钢主力刀 + 碳钢小刀</strong>：主力刀防锈省心，小刀享受锋利。具体看<a href="caidao-caizhi-zenme-xuan.html">菜刀材质怎么选</a>。若担心生锈，参考<a href="caidao-shengxiu-zenme-chuli.html">菜刀生锈怎么处理</a>与<a href="gaotanggang-caidao-rongyi-shengxiu.html">高碳钢菜刀容易生锈吗</a>。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>采用不锈钢锻打，兼顾防锈与耐用。</p>''',
    faq=[
        ('不锈钢菜刀和碳钢菜刀哪个好？', '不锈钢防锈省心适合大多数人；碳钢锋利好磨但要勤保养。按使用习惯选，没有绝对好坏。'),
        ('碳钢菜刀为什么容易生锈？', '碳钢含碳量高、抗腐蚀性弱，遇水、酸碱易氧化，用后需擦干并可薄涂油防锈。'),
        ('不锈钢菜刀锋利度不如碳钢吗？', '碳钢锋利上限更高、更易磨，但优质不锈钢的锋利保持性也不差，日常家用足够。'),
    ],
    related=[
        ('caidao-caizhi-zenme-xuan.html', '菜刀材质怎么选'),
        ('caidao-shengxiu-zenme-chuli.html', '菜刀生锈怎么处理'),
        ('gaotanggang-caidao-rongyi-shengxiu.html', '高碳钢菜刀容易生锈吗'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='zhanban-caizhi-zenme-xuan',
    title='菜刀配什么砧板好？木、竹、塑料砧板对比',
    meta_title='菜刀配什么砧板好？木、竹、塑料砧板对比',
    meta_desc='菜刀配什么砧板不伤刃？木质砧板护刀但需保养，塑料轻便但易留痕，竹板介于两者之间。本文按刀型和使用场景给出搭配建议。',
    keywords='菜刀配什么砧板,砧板材质怎么选,木砧板还是塑料砧板,砧板伤刀吗,竹砧板优缺点',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>砧板直接影响刀刃寿命：木质砧板最护刀，塑料砧板方便但磨损快，竹砧板较硬需选对工艺。</strong>好刀配错砧板，锋利度掉得飞快。</p>
      <p>选砧板时看硬度是否适中、是否伤刃、是否易清洁，而不是只看价格。</p>''',
    sections='''<h2>常见砧板材质对比</h2>
      <table>
        <thead><tr><th>材质</th><th>对刀刃</th><th>保养</th></tr></thead>
        <tbody>
          <tr><td>木质（银杏、柳木）</td><td>软硬适中、最护刃</td><td>需定期上油、防裂</td></tr>
          <tr><td>竹制</td><td>偏硬、拼接处更硬</td><td>不易裂、好清洗</td></tr>
          <tr><td>塑料（PE/PP）</td><td>较软护刃、易留刀痕</td><td>可消毒、轻便</td></tr>
          <tr><td>玻璃/石材</td><td>极硬、严重伤刃</td><td>不推荐日常切菜</td></tr>
        </tbody>
      </table>

      <h2>按刀型搭配</h2>
      <ul>
        <li><strong>锋利薄刃刀</strong>：配木砧板，避免硬砧板崩刃；</li>
        <li><strong>斩骨刀</strong>：用厚木墩或专用砍骨砧板，别在薄砧板上猛砍；</li>
        <li><strong>切肉切菜分开</strong>：备两块砧板避免交叉污染，见<a href="qieru-dao-qiecaidao-fenkai.html">切肉刀和切菜刀分开</a>。</li>
      </ul>

      <h2>伤刃的其他因素</h2>
      <p>砧板有<strong>沙粒、硬物残留</strong>会加速钝刃，用前擦净；刀刃磕碰见<a href="caidao-bengkou-xiufu.html">菜刀崩口了怎么办</a>，钝化自测见<a href="caidao-duodajiumo-yici.html">菜刀多久磨一次</a>。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>建议配厚木墩使用，砍骨不伤刃也更稳。</p>''',
    faq=[
        ('菜刀配什么砧板不伤刃？', '木质砧板软硬适中、最护刃；塑料轻便但易留痕；竹板偏硬需选工艺好的；玻璃石材最伤刃不建议。'),
        ('斩骨刀用什么砧板？', '用厚木墩或专用砍骨砧板，厚度足够才稳，避免在薄砧板上猛砍。'),
        ('砧板会让菜刀变钝吗？', '会。砧板过硬（玻璃、石材）或有沙粒残留会加速钝刃，选木质砧板并保持清洁。'),
    ],
    related=[
        ('qieru-dao-qiecaidao-fenkai.html', '切肉刀和切菜刀分开'),
        ('caidao-bengkou-xiufu.html', '菜刀崩口了怎么办'),
        ('caidao-duodajiumo-yici.html', '菜刀多久磨一次'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='qie-dongrou-yongshenme-dao',
    title='切冻肉用什么刀？冻肉切割技巧与刀具选择',
    meta_title='切冻肉用什么刀？冻肉切割技巧与刀具选择',
    meta_desc='切冻肉用什么刀？冻肉硬、滑、易伤刀。本文讲清切冻肉的刀具选择、半解冻技巧与安全要点，避免崩刃打滑。',
    keywords='切冻肉用什么刀,冻肉怎么切,切冻肉刀推荐,冻肉切割技巧,砍冻肉',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>切冻肉首选厚实的斩骨刀或斩切刀，不建议用薄刃切片刀硬切。</strong>冻肉又硬又滑，薄刀容易崩刃、打滑甚至伤手。</p>
      <p>更稳妥的做法是<strong>半解冻</strong>再切：表面微软、内部仍硬，既好切又安全。</p>''',
    sections='''<h2>刀具怎么选</h2>
      <table>
        <thead><tr><th>刀具</th><th>适合</th><th>注意</th></tr></thead>
        <tbody>
          <tr><td>厚斩骨刀</td><td>整块冻肉、带骨冻品</td><td>刀厚 5mm 以上更稳</td></tr>
          <tr><td>斩切两用刀</td><td>半解冻肉切片</td><td>兼顾切与剁</td></tr>
          <tr><td>薄切片刀</td><td>完全解冻后的肉</td><td>不宜切硬冻肉，易崩</td></tr>
        </tbody>
      </table>

      <h2>半解冻技巧</h2>
      <ol>
        <li>冻肉从冷冻室移至冷藏室<strong>缓慢解冻</strong>，或室温放置至表面微软；</li>
        <li>切时刀身与肉面垂直，<strong>垂直下压</strong>而非横向拉锯；</li>
        <li>刀刃打滑时停手，擦干肉表面水分再切。</li>
      </ol>

      <h2>安全与护刀</h2>
      <p>冻肉滑动是切伤高发原因，建议用防滑砧板、固定肉块，手部远离刀刃方向。硬冻肉别用小刀硬戳，参考<a href="caidao-bengkou-xiufu.html">菜刀崩口了怎么办</a>。刀具厚度与重量的关系见<a href="zhangu-dao-zenme-xuan.html">斩骨刀怎么选</a>；本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>刀身厚、重心稳，更适合处理冻肉与带骨食材。</p>''',
    faq=[
        ('切冻肉用什么刀最好？', '厚实的斩骨刀或斩切刀更合适，5mm 以上刀身抗冲击、不易崩；薄切片刀不宜切硬冻肉。'),
        ('冻肉太硬切不动怎么办？', '先半解冻至表面微软再切，既省力又安全；切时垂直下压、保持砧板防滑。'),
        ('切冻肉会伤刀吗？', '硬冻肉易使薄刃崩口或卷刃，用厚斩骨刀、垂直下刀、避免撬拉可明显减少损伤。'),
    ],
    related=[
        ('zhangu-dao-zenme-xuan.html', '斩骨刀怎么选'),
        ('caidao-bengkou-xiufu.html', '菜刀崩口了怎么办'),
        ('zhanban-caizhi-zenme-xuan.html', '菜刀配什么砧板好'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))


EXCERPTS = {
    'caidao-duodajiumo-yici': '菜刀多久磨一次？轻度家用 2~3 个月、日常下厨 4~8 周，常砍骨按需；切番茄打滑就是该磨的信号。',
    'caidao-bengkou-xiufu': '菜刀崩口了怎么办？小崩口可用粗磨石修平再恢复刃口，缺口深或开裂建议专业维修，关键是预防。',
    'buxiugang-vs-tangang-caidao': '不锈钢菜刀防锈省心、碳钢菜刀锋利好磨但要保养。按使用习惯选，没有绝对好坏。',
    'zhanban-caizhi-zenme-xuan': '菜刀配什么砧板不伤刃？木质最护刀、塑料易留痕、竹板偏硬、玻璃石材伤刃，按刀型搭配。',
    'qie-dongrou-yongshenme-dao': '切冻肉用什么刀？厚斩骨刀或斩切刀更合适，先半解冻再切，垂直下压避免崩刃打滑。',
}


def main():
    for a in ARTICLES:
        path = os.path.join(ROOT, 'articles', a['slug'] + '.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(render_article(a))
        print('生成文章:', a['slug'] + '.html')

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

    home_path = os.path.join(ROOT, 'index.html')
    with open(home_path, encoding='utf-8') as f:
        home = f.read()
    old_card2 = '''        <div class="article-card">
          <span class="cat">品牌评测</span>
          <h3><a href="articles/jin-kou-caidao-jiage.html">进口菜刀品牌价格多少合适？值不值得买</a></h3>
          <p>价格从几百到上千元，差异在钢材、工艺与品牌溢价，避免盲目追高价。</p>
          <span class="date">2026-12-13</span>
        </div>'''
    new_card2 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/buxiugang-vs-tangang-caidao.html">不锈钢菜刀和碳钢菜刀哪个好？两种钢材对比</a></h3>
          <p>不锈钢防锈省心、碳钢锋利好磨但要保养，按使用习惯选。</p>
          <span class="date">2026-12-19</span>
        </div>'''
    old_card3 = '''        <div class="article-card">
          <span class="cat">使用保养</span>
          <h3><a href="articles/caidao-xiaodu-shajun.html">菜刀消毒杀菌方法：厨房刀具卫生处理指南</a></h3>
          <p>先洗净、再消毒、后擦干，生熟刀具分开，兼顾卫生与刀具保养。</p>
          <span class="date">2026-12-13</span>
        </div>'''
    new_card3 = '''        <div class="article-card">
          <span class="cat">选购指南</span>
          <h3><a href="articles/qie-dongrou-yongshenme-dao.html">切冻肉用什么刀？冻肉切割技巧与刀具选择</a></h3>
          <p>厚斩骨刀更合适，先半解冻再切，垂直下压避免崩刃打滑。</p>
          <span class="date">2026-12-19</span>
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
