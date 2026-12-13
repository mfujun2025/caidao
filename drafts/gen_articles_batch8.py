#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""菜刀.cn 第八批 SEO 文章生成器（5 篇）
选词来源：keywords-seo-longtail.md 剩余选题
产出：articles/<slug>.html + 更新 articles/index.html + sitemap.xml + 首页最新文章
"""
import os

ROOT = r'D:/caidao_deploy'
DATE = '2026-12-13'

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
    slug='jin-kou-caidao-jiage',
    title='进口菜刀品牌价格多少合适？值不值得买',
    meta_title='进口菜刀品牌价格多少合适？值不值得买',
    meta_desc='进口菜刀品牌价格差异大，从几百到上千元都有。本文基于公开资料梳理主流进口刀具的价格区间、溢价来源与购买建议，避免盲目追高价。',
    keywords='进口菜刀价格,进口菜刀品牌,德国菜刀价格,日本菜刀价格,进口刀具值不值',
    cat='pinpai', cat_label='品牌评测',
    intro='''<p><strong>进口菜刀价格从几百元到上千元不等，是否合理要看钢材、工艺与品牌溢价三部分。</strong>多数情况下，价格越高溢价占比越大，实际切菜体验的提升并不与价格成正比。</p>
      <p>本文基于公开资料整理，不替任何品牌背书，也不做不实对比，仅供选购参考。</p>''',
    sections='''<h2>常见进口刀价格区间</h2>
      <table>
        <thead><tr><th>类型</th><th>常见价格</th><th>特点</th></tr></thead>
        <tbody>
          <tr><td>德系入门（双立人等）</td><td>300~800 元</td><td>钢材稳定、售后成熟</td></tr>
          <tr><td>日系中端（堺刀司等）</td><td>500~1500 元</td><td>刃口锋利、刀型偏薄</td></tr>
          <tr><td>高端手工/大马士革</td><td>2000 元以上</td><td>工艺与收藏溢价明显</td></tr>
        </tbody>
      </table>

      <h2>价格里有什么</h2>
      <ul>
        <li><strong>钢材与热处理</strong>：好钢+成熟热处理确实影响锋利保持性；</li>
        <li><strong>工艺与人工</strong>：手工锻打、开刃工序成本高；</li>
        <li><strong>品牌与渠道</strong>：进口关税、经销层级推高终端价；</li>
        <li><strong>溢价</strong>：部分高价买的是品牌与外观，而非实际性能。</li>
      </ul>

      <h2>值不值得买</h2>
      <p>预算充足、追求锋利手感与品牌售后，进口刀可以考虑，具体可看<a href="shuanglichen-caidao-zhidemai.html">德国双立人菜刀值得买吗</a>与<a href="ri-ben-saidaoji-caidao.html">日本堺刀司菜刀怎么样</a>。家用主力刀更讲实用，先看<a href="caidao-duoshao-qian.html">菜刀多少钱一把合适</a>与<a href="caidao-pinpai-duibi-pingce.html">菜刀品牌对比评测</a>。常砍骨的家庭，把预算优先给一把<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>更划算。</p>''',
    faq=[
        ('进口菜刀一般多少钱？', '德系入门约 300~800 元，日系中端 500~1500 元，高端手工款 2000 元以上，价格差异主要来自钢材、工艺与品牌溢价。'),
        ('进口菜刀比国产贵在哪？', '钢材热处理、手工工艺、品牌与渠道成本都会推高价格，其中相当一部分是溢价，实际体验提升不一定成正比。'),
        ('家用有必要买进口刀吗？', '预算足且追求锋利手感可考虑；以实用为主，国产好钢的主力刀 + 专用斩骨刀性价比更高。'),
    ],
    related=[
        ('shuanglichen-caidao-zhidemai.html', '德国双立人菜刀值得买吗'),
        ('ri-ben-saidaoji-caidao.html', '日本堺刀司菜刀怎么样'),
        ('caidao-pinpai-duibi-pingce.html', '菜刀品牌对比评测'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='pianyi-caidao-pinpai-kaopu',
    title='便宜菜刀哪个牌子可靠？低价刀具选购避坑',
    meta_title='便宜菜刀哪个牌子可靠？低价刀具选购避坑',
    meta_desc='便宜菜刀哪个牌子可靠？低价不等于劣质，但要看钢材、做工和售后。本文给出低价刀具的挑选标准与避坑要点，基于公开资料整理。',
    keywords='便宜菜刀哪个牌子好,便宜菜刀可靠吗,低价菜刀选购,平价刀具推荐,菜刀避坑',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>便宜菜刀也有可靠的选择，关键是看钢材标注是否清晰、做工是否均匀、售后是否明确，而不是只看价格。</strong>低价刀具的常见问题是钢材薄、热处理不到位。</p>
      <p>本文基于公开资料整理挑选标准，不替具体品牌背书。</p>''',
    sections='''<h2>低价刀常见问题</h2>
      <table>
        <thead><tr><th>问题</th><th>表现</th><th>如何识别</th></tr></thead>
        <tbody>
          <tr><td>钢材偏薄</td><td>切硬物易变形、崩口</td><td>看刀背厚度与重量</td></tr>
          <tr><td>热处理差</td><td>不锋利或很快变钝</td><td>试用切番茄、看刃口保持</td></tr>
          <tr><td>做工粗糙</td><td>手柄松动、刃口不齐</td><td>看铆接与刃线均匀度</td></tr>
        </tbody>
      </table>

      <h2>低价刀挑选 4 步</h2>
      <ol>
        <li><strong>看参数</strong>：钢材牌号、刀厚、重量是否明确标注；</li>
        <li><strong>看做工</strong>：刃口平顺、手柄牢固无缝隙；</li>
        <li><strong>试手感</strong>：握持平衡、防滑；</li>
        <li><strong>看售后</strong>：是否有退换与断裂处理说明。</li>
      </ol>

      <h2>别只图便宜</h2>
      <p>低价刀可以先看<a href="pianyi-caidao-rongyi-duan.html">便宜菜刀容易断吗</a>了解风险，再结合<a href="caidao-xuangou-wuqu.html">菜刀选购常见误区</a>判断。若主要用来砍骨，低价薄刀并不省钱，直接选<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>反而更耐用。品牌口碑可参考<a href="guochan-caidao-shida-pinpai.html">国产菜刀十大品牌</a>。</p>''',
    faq=[
        ('便宜菜刀哪个牌子可靠？', '不必迷信品牌，重点看钢材标注是否清晰、做工是否均匀、售后是否明确，国产品牌中口碑稳定的款更稳妥。'),
        ('便宜菜刀容易断吗？', '钢材薄、热处理差的低价刀确实易崩易断，选购时看刀背厚度与重量，避免用薄刀砍骨。'),
        ('低价刀怎么挑不踩坑？', '看参数、看做工、试手感、看售后四步走，先小件试用再决定，别只看价格。'),
    ],
    related=[
        ('pianyi-caidao-rongyi-duan.html', '便宜菜刀容易断吗'),
        ('caidao-xuangou-wuqu.html', '菜刀选购常见误区'),
        ('guochan-caidao-shida-pinpai.html', '国产菜刀十大品牌'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-xianshang-haishi-xianxia',
    title='菜刀线上买还是线下买？两种渠道优劣对比',
    meta_title='菜刀线上买还是线下买？两种渠道优劣对比',
    meta_desc='菜刀线上买还是线下买？线上款式多、比价方便，线下能上手试手感。本文对比两种渠道的价格、体验与售后，给出选购建议。',
    keywords='菜刀线上买还是线下买,网上买菜刀,实体店买菜刀,菜刀购买渠道,买刀渠道对比',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>菜刀线上买价格透明、款式多；线下买能亲自试手感、即买即用。</strong>没有绝对优劣，关键看你更看重价格还是手感体验。</p>
      <p>两种方式的风险点也不同：线上怕图文不符，线下怕渠道加价。</p>''',
    sections='''<h2>线上与线下对比</h2>
      <table>
        <thead><tr><th>维度</th><th>线上</th><th>线下</th></tr></thead>
        <tbody>
          <tr><td>价格</td><td>比价方便、常有活动</td><td>含渠道加价、议价空间有限</td></tr>
          <tr><td>体验</td><td>看不到实物、凭参数判断</td><td>能上手试握感与平衡</td></tr>
          <tr><td>款式</td><td>选择多、长尾款齐全</td><td>受门店面积限制</td></tr>
          <tr><td>售后</td><td>退换需寄回、看平台规则</td><td>当面沟通更直接</td></tr>
        </tbody>
      </table>

      <h2>线上买怎么避坑</h2>
      <ul>
        <li>看<strong>实测参数</strong>而非宣传图，核对刀厚与重量；</li>
        <li>确认退换货规则，先问清破损、崩刃如何处理；</li>
        <li>选有真实评价的店铺，参考<a href="wangshang-mai-caidao-kaopu.html">网上买菜刀靠谱吗</a>。</li>
      </ul>

      <h2>线下买注意什么</h2>
      <p>线下重点试握感与防滑，别被导购话术带偏参数。无论哪种渠道，买前先明确用途：日常切配看<a href="chufang-caidao-jiayong-tuijian.html">厨房菜刀家用推荐</a>，砍骨优先厚斩骨刀。本站通过<a href="../jielong.html">微信群接龙</a>下单，厂家直发，售后统一处理。</p>''',
    faq=[
        ('菜刀线上买靠谱吗？', '线上款式多、比价方便，但要核对实测参数、看真实评价、确认退换规则，选正规店铺即可。'),
        ('线下买菜刀有什么优势？', '能亲自试握感、看做工、即买即用，适合重视手感和即时体验的人。'),
        ('买菜刀哪种渠道更便宜？', '通常线上价格更透明、活动更多；线下有渠道加价，但省运费和等待时间。'),
    ],
    related=[
        ('wangshang-mai-caidao-kaopu.html', '网上买菜刀靠谱吗'),
        ('chufang-caidao-jiayong-tuijian.html', '厨房菜刀家用推荐'),
        ('caidao-duoshao-qian.html', '菜刀多少钱一把合适'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-xiaodu-shajun',
    title='菜刀消毒杀菌方法：厨房刀具卫生处理指南',
    meta_title='菜刀消毒杀菌方法：厨房刀具卫生处理指南',
    meta_desc='菜刀怎么消毒杀菌？生熟交叉污染是厨房隐患。本文梳理刀具清洁、消毒的正确步骤与常见误区，兼顾卫生与刀具保养。',
    keywords='菜刀消毒,菜刀杀菌,刀具清洁,厨房刀具卫生,生熟分开',
    cat='baoyang', cat_label='使用保养',
    intro='''<p><strong>菜刀消毒的核心是"先洗净、再消毒、后擦干"，生熟刀具分开使用与存放。</strong>切过生肉的刀若不彻底清洁，容易带来交叉污染风险。</p>
      <p>消毒方式要兼顾卫生与刀具保养，避免高温、强腐蚀损伤刃口和手柄。</p>''',
    sections='''<h2>正确清洁消毒步骤</h2>
      <ol>
        <li><strong>立即冲洗</strong>：用后及时用流动水冲掉食物残渣；</li>
        <li><strong>洗涤剂清洗</strong>：温水加中性洗涤剂，海绵顺刃方向擦洗；</li>
        <li><strong>消毒</strong>：沸水烫 10~20 秒，或用食品级消毒液浸泡后冲净；</li>
        <li><strong>擦干存放</strong>：用干净布擦干，放入刀架或磁吸条。</li>
      </ol>

      <h2>常见消毒方式对比</h2>
      <table>
        <thead><tr><th>方式</th><th>效果</th><th>注意</th></tr></thead>
        <tbody>
          <tr><td>沸水烫</td><td>日常足够</td><td>不宜久煮，木柄怕开裂</td></tr>
          <tr><td>食品级消毒液</td><td>杀菌更彻底</td><td>泡后务必冲净、擦干</td></tr>
          <tr><td>酒精擦拭</td><td>便捷</td><td>免泡沫残留，注意通风</td></tr>
        </tbody>
      </table>

      <h2>别忽略生熟分开</h2>
      <p>家庭至少准备两把刀：一把切生肉、一把切熟食蔬果，避免交叉污染，具体见<a href="qieru-dao-qiecaidao-fenkai.html">切肉刀和切菜刀分开</a>。消毒后若出现锈点，按<a href="caidao-shengxiu-zenme-chuli.html">菜刀生锈怎么处理</a>处理；收纳避免潮湿见<a href="caidao-cunfang-bian-dun.html">菜刀存放避免钝化</a>。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>为一体锻打刀身，清洗无死角。</p>''',
    faq=[
        ('菜刀怎么消毒最安全？', '先洗净再消毒：沸水烫 10~20 秒或食品级消毒液浸泡后冲净擦干，避免长时间高温煮烫损伤木柄和刃口。'),
        ('菜刀需要用酒精消毒吗？', '日常清洗+沸水烫已足够；切过生肉等需要加强杀菌时可用酒精擦拭或食品级消毒液。'),
        ('为什么菜刀要生熟分开？', '生肉可能带病菌，同一把刀切熟食易交叉污染，家庭建议至少两把刀分别处理。'),
    ],
    related=[
        ('qieru-dao-qiecaidao-fenkai.html', '切肉刀和切菜刀分开'),
        ('caidao-shengxiu-zenme-chuli.html', '菜刀生锈怎么处理'),
        ('caidao-cunfang-bian-dun.html', '菜刀存放避免钝化'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-tuihuanhuo-zhuyi',
    title='菜刀退换货注意事项：网购刀具售后避坑',
    meta_title='菜刀退换货注意事项：网购刀具售后避坑',
    meta_desc='网购菜刀如何退换货？下单前看清规则、收货时验货留存证据、出问题及时沟通。本文梳理刀具售后常见情形与处理建议。',
    keywords='菜刀退换货,刀具售后,网购菜刀退货,菜刀质量问题,刀具保修',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>菜刀退换货的关键是"下单前看清规则、收货时验货留证、出问题及时沟通"。</strong>刀具属特殊商品，部分平台对已开刃商品退换有限制，务必提前确认。</p>
      <p>本文梳理常见售后情形与处理建议，帮你减少纠纷、保护自身权益。</p>''',
    sections='''<h2>下单前先看这几点</h2>
      <ul>
        <li><strong>退换政策</strong>：是否支持无理由、已开刃能否退；</li>
        <li><strong>质保范围</strong>：崩刃、断裂、锈蚀是否覆盖；</li>
        <li><strong>运费承担</strong>：退换运费谁付；</li>
        <li><strong>发货时效</strong>：到货时间与物流破损责任。</li>
      </ul>

      <h2>收货验货三步</h2>
      <table>
        <thead><tr><th>步骤</th><th>做法</th><th>留证</th></tr></thead>
        <tbody>
          <tr><td>外观检查</td><td>看刃口、手柄、刀身有无损伤</td><td>拍照录像</td></tr>
          <tr><td>参数核对</td><td>重量、厚度是否与描述一致</td><td>截图商品页</td></tr>
          <tr><td>试用</td><td>切软物试锋利度，勿先砍硬物</td><td>记录问题</td></tr>
        </tbody>
      </table>

      <h2>常见问题怎么处理</h2>
      <p>若<strong>运输破损</strong>，第一时间拍照联系客服；若<strong>崩刃断裂</strong>，确认是否属质量问题还是使用不当——用薄刀砍骨导致的损坏通常不在质保内，参考<a href="pianyi-caidao-rongyi-duan.html">便宜菜刀容易断吗</a>。网购渠道选择可参考<a href="wangshang-mai-caidao-kaopu.html">网上买菜刀靠谱吗</a>。本站订单通过<a href="../jielong.html">微信群接龙</a>成交，售后统一沟通处理；收到<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>如有疑问可及时反馈。</p>''',
    faq=[
        ('菜刀可以无理由退货吗？', '刀具属特殊商品，部分平台对已开刃商品限制无理由退换，下单前务必看清店铺规则与质保范围。'),
        ('收到菜刀有质量问题怎么办？', '先拍照录像留存证据，及时联系客服说明情况，按平台规则申请换货或退货，避免自行处理影响判定。'),
        ('菜刀崩刃算质量问题吗？', '正常使用下的崩刃可能属质量问题，但用薄刀砍硬物造成的损坏通常不在质保内，需结合使用情况判断。'),
    ],
    related=[
        ('wangshang-mai-caidao-kaopu.html', '网上买菜刀靠谱吗'),
        ('pianyi-caidao-rongyi-duan.html', '便宜菜刀容易断吗'),
        ('caidao-xuangou-wuqu.html', '菜刀选购常见误区'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))


EXCERPTS = {
    'jin-kou-caidao-jiage': '进口菜刀价格从几百到上千元，差异在钢材、工艺与品牌溢价。本文梳理价格区间与购买建议，避免盲目追高价。',
    'pianyi-caidao-pinpai-kaopu': '便宜菜刀哪个牌子可靠？低价不等于劣质，关键看钢材标注、做工与售后，本文给出挑选标准与避坑要点。',
    'caidao-xianshang-haishi-xianxia': '菜刀线上买还是线下买？线上款式多比价方便，线下能试手感，本文对比价格、体验与售后给出建议。',
    'caidao-xiaodu-shajun': '菜刀消毒杀菌方法：先洗净、再消毒、后擦干，生熟刀具分开，兼顾卫生与刀具保养。',
    'caidao-tuihuanhuo-zhuyi': '菜刀退换货注意事项：下单看清规则、收货验货留证、出问题及时沟通，网购刀具售后避坑指南。',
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
          <span class="cat">刀具知识</span>
          <h3><a href="articles/caidao-kairen-jiaodu.html">菜刀开刃角度怎么选？锋利度与耐用性的平衡</a></h3>
          <p>刃角小锋利易崩、大则耐用偏钝。家用切菜 15~20°，斩骨 20~25°。</p>
          <span class="date">2026-12-11</span>
        </div>'''
    new_card2 = '''        <div class="article-card">
          <span class="cat">品牌评测</span>
          <h3><a href="articles/jin-kou-caidao-jiage.html">进口菜刀品牌价格多少合适？值不值得买</a></h3>
          <p>价格从几百到上千元，差异在钢材、工艺与品牌溢价，避免盲目追高价。</p>
          <span class="date">2026-12-13</span>
        </div>'''
    old_card3 = '''        <div class="article-card">
          <span class="cat">使用保养</span>
          <h3><a href="articles/caidao-cunfang-bian-dun.html">菜刀存放避免钝化：刀架、刀套还是磁吸条</a></h3>
          <p>刀刃悬空、互不接触、保持干燥是防钝关键。三种收纳方式对比。</p>
          <span class="date">2026-12-11</span>
        </div>'''
    new_card3 = '''        <div class="article-card">
          <span class="cat">使用保养</span>
          <h3><a href="articles/caidao-xiaodu-shajun.html">菜刀消毒杀菌方法：厨房刀具卫生处理指南</a></h3>
          <p>先洗净、再消毒、后擦干，生熟刀具分开，兼顾卫生与刀具保养。</p>
          <span class="date">2026-12-13</span>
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
