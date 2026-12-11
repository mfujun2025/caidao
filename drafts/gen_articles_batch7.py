#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""菜刀.cn 第七批 SEO 文章生成器（5 篇）
选词来源：keywords-seo-longtail.md 剩余选题
产出：articles/<slug>.html + 更新 articles/index.html + sitemap.xml + 首页最新文章
"""
import os

ROOT = r'D:/caidao_deploy'
DATE = '2026-12-11'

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
    slug='duogongneng-liaoli-dao',
    title='多功能料理刀怎么选？家用辅助刀配置指南',
    meta_title='多功能料理刀怎么选？家用辅助刀配置指南',
    meta_desc='多功能料理刀怎么选？主力刀之外按需配置，先明确主要菜系与用途，再挑刀型与重量。本文给出家庭料理刀配置思路。',
    keywords='多功能料理刀,料理刀怎么选,多功能菜刀,家用刀具配置,厨房刀具',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>多功能料理刀怎么选？核心是先明确主要用途：主力刀之外按需配置，不要指望一把刀包打天下。</strong>切菜、斩骨、削皮各有专用刀型。</p>
      <p>与其追"多功能"，不如把一把主力刀选对，再按短板补辅助刀。</p>''',
    sections='''<h2>常见料理刀分工</h2>
      <table>
        <thead><tr><th>刀型</th><th>擅长</th><th>不适合</th></tr></thead>
        <tbody>
          <tr><td>切片刀 / 主厨刀</td><td>切菜、切肉、切水果</td><td>砍骨</td></tr>
          <tr><td>斩骨刀</td><td>剁骨、冻肉</td><td>精细切片</td></tr>
          <tr><td>水果刀 / 削皮刀</td><td>小件处理、去皮</td><td>大块食材</td></tr>
        </tbody>
      </table>

      <h2>配置思路：先主力后辅助</h2>
      <ol>
        <li><strong>先定主力刀</strong>：按日常菜系选中式切片刀或西式主厨刀；</li>
        <li><strong>再补斩骨</strong>：常做排骨、禽类，加一把厚斩骨刀；</li>
        <li><strong>最后小刀</strong>：水果刀、削皮刀按需添置。</li>
      </ol>

      <h2>别被"多功能"误导</h2>
      <p>刀型越通用，单项性能越折中。家庭厨房一把主力刀配一把厚斩骨刀已能覆盖绝大多数场景，参考<a href="chufang-caidao-jiayong-tuijian.html">厨房菜刀家用推荐</a>。需要砍骨时选<a href="../products/jiahou-zhangu-dao.html">本站加厚斩骨刀</a>，比用主厨刀硬砍更省力也更安全。刀具区分见<a href="zhangu-dao-he-qiepian-dao-de-qubie.html">斩骨刀与切片刀区别</a>。</p>''',
    faq=[
        ('多功能料理刀怎么选？', '先定主力刀再补辅助刀：切菜用切片刀，砍骨用厚斩骨刀，小件用水果刀，不必追求一刀全能。'),
        ('家庭厨房需要几把刀？', '一把主力刀 + 一把斩骨刀通常够用，预算足再补水果刀、削皮刀等专用刀。'),
        ('料理刀能砍骨头吗？', '不建议。主厨刀/切片刀刀身薄，砍骨易崩口，应使用 5mm 以上厚斩骨刀。'),
    ],
    related=[
        ('chufang-caidao-jiayong-tuijian.html', '厨房菜刀家用推荐'),
        ('zhangu-dao-he-qiepian-dao-de-qubie.html', '斩骨刀和切片刀的区别'),
        ('caidao-chicun-zenme-xuan.html', '菜刀尺寸怎么选'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-kairen-jiaodu',
    title='菜刀开刃角度怎么选？锋利度与耐用性的平衡',
    meta_title='菜刀开刃角度怎么选？锋利度与耐用性的平衡',
    meta_desc='菜刀开刃角度怎么选？刃角越小越锋利但越易崩，越大越耐用但切感变钝。本文按用途给出刃角参考与磨刀建议。',
    keywords='菜刀开刃角度,刃角多少度好,菜刀磨刀角度,锋利度耐用性,刀具开刃',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>菜刀开刃角度没有唯一答案：刃角越小越锋利、越易卷刃；刃角越大越耐用、切感越钝。</strong>家用菜刀通常选 15°~20° 的单侧刃角即可兼顾两者。</p>
      <p>斩骨刀因要抗冲击，刃角应更大；切片刀追求锋利，可磨得更小。</p>''',
    sections='''<h2>常见刃角与用途</h2>
      <table>
        <thead><tr><th>单侧刃角</th><th>特点</th><th>适合</th></tr></thead>
        <tbody>
          <tr><td>10°~15°</td><td>极锋利、易卷刃</td><td>精细切片、刺身</td></tr>
          <tr><td>15°~20°</td><td>锋利与耐用均衡</td><td>家用切菜切肉</td></tr>
          <tr><td>20°~25°</td><td>耐用抗崩、切感偏钝</td><td>斩骨、剁冻肉</td></tr>
        </tbody>
      </table>

      <h2>刃角背后的取舍</h2>
      <ul>
        <li><strong>钢材硬度</strong>：硬钢能支撑更小刃角，软钢宜留更大角度；</li>
        <li><strong>使用强度</strong>：常砍硬物选大角度，避免崩刃；</li>
        <li><strong>磨刀频率</strong>：愿意勤磨可选小角度追求锋利。</li>
      </ul>

      <h2>家用怎么磨</h2>
      <p>家用刀推荐固定 15°~20° 反复练习，用<a href="modaoshi-he-modaoqi-xuanze.html">磨刀石或磨刀器</a>保持角度一致。斩骨刀的刃口若崩缺，先修刃再开锋，具体见<a href="caidao-zenme-mo-fengli.html">菜刀怎么磨锋利</a>。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>出厂刃角偏耐用，适合日常斩切不必频繁重磨。</p>''',
    faq=[
        ('菜刀开刃多少度最合适？', '家用切菜切肉 15°~20° 均衡；精细切片 10°~15° 更锋利；斩骨 20°~25° 更抗崩。'),
        ('刃角越小越锋利吗？', '是，但刃角越小刃口越薄，遇硬物易卷刃崩口，要结合钢材与用途。'),
        ('斩骨刀需要多大刃角？', '建议 20°~25°，厚刃能承受砍骨冲击，不易崩口，切感略钝属正常。'),
    ],
    related=[
        ('caidao-zenme-mo-fengli.html', '菜刀怎么磨锋利'),
        ('modaoshi-he-modaoqi-xuanze.html', '磨刀石和磨刀器选择'),
        ('caidao-caizhi-zenme-xuan.html', '菜刀材质怎么选'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='duogu-dao-yingdu-renxing',
    title='剁骨刀硬度和韧性平衡：为什么不是越硬越好',
    meta_title='剁骨刀硬度和韧性平衡：为什么不是越硬越好',
    meta_desc='剁骨刀硬度越高越好吗？硬度高锋利持久但易崩，韧性好抗冲击但易钝。本文讲清硬度与韧性的取舍与选购建议。',
    keywords='剁骨刀硬度,刀具韧性,斩骨刀硬度,硬度韧性平衡,砍骨刀钢材',
    cat='zhishi', cat_label='刀具知识',
    intro='''<p><strong>剁骨刀不是越硬越好：硬度高能保持锋利，但韧性差、砍骨易崩口；韧性好能抗冲击，但刃口容易钝。</strong>选购的关键是硬度与韧性的平衡，加上足够的刀身厚度。</p>
      <p>家用斩骨刀宁可选韧性好、刃角偏大的厚刀，也不要片面追求高硬度参数。</p>''',
    sections='''<h2>硬度与韧性各管什么</h2>
      <table>
        <thead><tr><th>特性</th><th>优点</th><th>代价</th></tr></thead>
        <tbody>
          <tr><td>高硬度</td><td>锋利保持久、耐磨</td><td>脆性大，砍硬骨易崩口</td></tr>
          <tr><td>高韧性</td><td>抗冲击、不易断裂</td><td>刃口易钝，需勤磨</td></tr>
          <tr><td>平衡型</td><td>兼顾耐用与锋利</td><td>参数不极致，但最实用</td></tr>
        </tbody>
      </table>

      <h2>为什么斩骨更看重韧性</h2>
      <ul>
        <li><strong>冲击载荷</strong>：砍骨是瞬间冲击，脆性钢易崩刃甚至断裂；</li>
        <li><strong>刀身厚度</strong>：5mm 以上厚刀能分散冲击，比单纯堆硬度更有效；</li>
        <li><strong>刃角</strong>：大刃角配韧性钢，才扛得住反复砍骨。</li>
      </ul>

      <h2>选购建议</h2>
      <p>家用别被"HRC 越高越好"误导，先看<a href="caidao-caizhi-zenme-xuan.html">菜刀材质</a>与<a href="zhangu-dao-zenme-xuan.html">刀身厚度、重量</a>，再考虑硬度参数。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>以 5mm 厚刀身 + 平衡型钢材应对日常斩切，刃口保护见<a href="zhangu-dao-baoyang.html">斩骨刀保养</a>。</p>''',
    faq=[
        ('剁骨刀硬度越高越好吗？', '不是。硬度高易崩口，砍骨更看重韧性和刀身厚度，平衡型钢+5mm 以上厚刀更实用。'),
        ('韧性好是不是就不锋利？', '韧性好的钢材刃口保持性略差、需要勤磨，但砍骨不易崩，家用更省心。'),
        ('斩骨刀多厚合适？', '家用建议 5mm 以上，能有效分散砍骨冲击，配合偏大的刃角更耐用。'),
    ],
    related=[
        ('caidao-caizhi-zenme-xuan.html', '菜刀材质怎么选'),
        ('zhangu-dao-zenme-xuan.html', '斩骨刀怎么选'),
        ('zhangu-dao-baoyang.html', '斩骨刀保养方法'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='caidao-cunfang-bian-dun',
    title='菜刀存放避免钝化：刀架、刀套还是磁吸条',
    meta_title='菜刀存放避免钝化：刀架、刀套还是磁吸条',
    meta_desc='菜刀怎么存放不钝刃？刀刃互相摩擦、潮湿环境是钝化主因。本文对比刀架、刀套、磁吸条三种存放方式，给出家用建议。',
    keywords='菜刀存放,刀具收纳,菜刀变钝原因,刀架还是磁吸条,刀具保养',
    cat='baoyang', cat_label='使用保养',
    intro='''<p><strong>菜刀存放导致钝化的主因是刀刃互相磕碰摩擦和长期潮湿。</strong>正确存放应让刀刃悬空、互不接触、保持干燥。</p>
      <p>刀架、刀套、磁吸条各有优劣，按厨房空间和使用频率选择即可。</p>''',
    sections='''<h2>三种存放方式对比</h2>
      <table>
        <thead><tr><th>方式</th><th>优点</th><th>注意</th></tr></thead>
        <tbody>
          <tr><td>木刀架</td><td>取放方便、刀刃朝下隔离</td><td>内部易积潮，需定期晾干</td></tr>
          <tr><td>刀套/刀鞘</td><td>单片保护最好、适合收纳</td><td>套内潮湿会闷锈，用前擦干</td></tr>
          <tr><td>磁吸刀条</td><td>刀刃悬空、一目了然、省台面</td><td>吸力要够，避免滑落</td></tr>
        </tbody>
      </table>

      <h2>避免钝化的 4 个习惯</h2>
      <ul>
        <li><strong>不叠放</strong>：刀刃互相摩擦是钝刃头号原因；</li>
        <li><strong>擦干再收</strong>：洗后擦干，避免潮气锈蚀刃口；</li>
        <li><strong>分区</strong>：斩骨刀与切片刀分开，避免大刀碰小刀；</li>
        <li><strong>远离硬物</strong>：别把刀和其他金属餐具混放抽屉。</li>
      </ul>

      <h2>已钝了怎么救</h2>
      <p>轻微钝化用<a href="modaoshi-he-modaoqi-xuanze.html">磨刀石或磨刀器</a>即可恢复，方法见<a href="caidao-zenme-mo-fengli.html">菜刀怎么磨锋利</a>；若刃口崩缺需先修刃。生锈问题另见<a href="caidao-shengxiu-zenme-chuli.html">菜刀生锈怎么处理</a>。本站<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>刀身厚实，磁吸条悬挂最省空间。</p>''',
    faq=[
        ('菜刀怎么存放不会钝？', '让刀刃悬空、互不接触、保持干燥。刀架刀刃朝下、刀套擦干再用、磁吸条吸牢即可。'),
        ('刀架和磁吸条哪个好？', '刀架取放方便但要防潮；磁吸条刀刃悬空、省台面但需保证吸力。按空间和习惯选。'),
        ('菜刀放抽屉会钝吗？', '容易。与其他金属餐具混放会磕碰刃口，建议加刀套或分隔收纳。'),
    ],
    related=[
        ('zhangu-dao-baoyang.html', '斩骨刀保养方法'),
        ('caidao-zenme-mo-fengli.html', '菜刀怎么磨锋利'),
        ('caidao-shengxiu-zenme-chuli.html', '菜刀生锈怎么处理'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))

ARTICLES.append(dict(
    slug='shuiguo-dao-xiaocai-dao-tuijian',
    title='水果刀小菜刀推荐：家用辅助刀怎么挑',
    meta_title='水果刀小菜刀推荐：家用辅助刀怎么挑',
    meta_desc='水果刀小菜刀怎么挑？辅助刀讲究轻巧顺手、刀型匹配用途。本文给出水果刀、小菜刀的选购要点与家庭配置建议。',
    keywords='水果刀推荐,小菜刀怎么选,家用水果刀,辅助刀具,削皮刀选购',
    cat='xuangou', cat_label='选购指南',
    intro='''<p><strong>水果刀和小菜刀属于辅助刀，选购核心是轻巧顺手、刀型匹配用途，而不是追求"多功能"。</strong>它们是主力刀之外的补充，用对场景才高效。</p>
      <p>削皮、切水果用小刀，切肉切菜仍交给主力刀，别让小刀干重活。</p>''',
    sections='''<h2>常见小刀类型</h2>
      <table>
        <thead><tr><th>类型</th><th>擅长</th><th>特点</th></tr></thead>
        <tbody>
          <tr><td>水果刀</td><td>切水果、削皮</td><td>刃短灵活、易操控</td></tr>
          <tr><td>削皮刀/刨刀</td><td>去皮、刨丝</td><td>专用高效，不占主力刀</td></tr>
          <tr><td>小菜刀（6~9cm）</td><td>小件切配、辅食</td><td>轻巧、适合小手与精细活</td></tr>
        </tbody>
      </table>

      <h2>挑小刀的 3 个要点</h2>
      <ul>
        <li><strong>刃长</strong>：日常 8~12cm 水果刀最顺手，太短不实用、太长失去灵活；</li>
        <li><strong>手柄</strong>：握感贴合、防滑，小刀更要注意打滑；</li>
        <li><strong>易清洗</strong>：结构简单、无死角，切水果后好冲洗。</li>
      </ul>

      <h2>家庭怎么配</h2>
      <p>一般家庭：一把主力刀 + 一把水果刀 + 一把削皮刀即可覆盖绝大多数场景；做辅食可另备<a href="shuhudao-bao-bao-zhuanyong.html">专用辅食刀</a>。小刀的便携用法见<a href="xiaocaidao-bianxie-shiyong.html">小菜刀便携实用吗</a>，主力刀配置见<a href="chufang-caidao-jiayong-tuijian.html">厨房菜刀家用推荐</a>。需要砍骨时仍用<a href="../products/jiahou-zhangu-dao.html">加厚斩骨刀</a>，勿用小刀硬砍。</p>''',
    faq=[
        ('水果刀选多长合适？', '日常 8~12cm 最顺手，兼顾灵活与实用；削皮、雕花等精细活可选更短的刀。'),
        ('小菜刀能代替主刀吗？', '不能。小刀适合削皮、小件切配，切肉砍骨仍需主力刀和斩骨刀。'),
        ('水果刀需要很锋利吗？', '适度锋利即可，太锋利易伤手；保持刃口干净、用后擦干更重要。'),
    ],
    related=[
        ('xiaocaidao-bianxie-shiyong.html', '小菜刀便携实用吗'),
        ('shuhudao-bao-bao-zhuanyong.html', '辅食刀宝宝专用'),
        ('chufang-caidao-jiayong-tuijian.html', '厨房菜刀家用推荐'),
        ('../products/jiahou-zhangu-dao.html', '本站产品：加厚斩骨刀'),
    ],
))


EXCERPTS = {
    'duogongneng-liaoli-dao': '多功能料理刀怎么选？主力刀之外按需配置，先明确主要菜系与用途，再挑刀型与重量。',
    'caidao-kairen-jiaodu': '菜刀开刃角度怎么选？刃角小锋利易崩、大则耐用偏钝。家用切菜 15~20°，斩骨 20~25°。',
    'duogu-dao-yingdu-renxing': '剁骨刀硬度不是越高越好：高硬度易崩、韧性抗冲击。砍骨更看重韧性与 5mm 以上厚刀身。',
    'caidao-cunfang-bian-dun': '菜刀存放避免钝化：刀刃悬空、互不接触、保持干燥。对比刀架、刀套、磁吸条三种方式。',
    'shuiguo-dao-xiaocai-dao-tuijian': '水果刀小菜刀怎么挑？辅助刀讲究轻巧顺手、刀型匹配用途，8~12cm 最实用。',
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
          <h3><a href="articles/mianbaoda-bu-cizu-sheji.html">面包刀不锯齿设计：平刃切面包为什么更好</a></h3>
          <p>平刃下压成片、切面完整；锯齿适合硬壳欧包。家庭按需配置即可。</p>
          <span class="date">2026-12-09</span>
        </div>'''
    new_card2 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/caidao-kairen-jiaodu.html">菜刀开刃角度怎么选？锋利度与耐用性的平衡</a></h3>
          <p>刃角小锋利易崩、大则耐用偏钝。家用切菜 15~20°，斩骨 20~25°。</p>
          <span class="date">2026-12-11</span>
        </div>'''
    old_card3 = '''        <div class="article-card">
          <span class="cat">刀具知识</span>
          <h3><a href="articles/taijihe-jin-caidao.html">钛合金菜刀有哪些？优缺点与适合人群</a></h3>
          <p>轻、防锈、耐腐蚀，但硬度偏低。适合重轻量、怕保养的人；常砍硬骨仍选碳钢。</p>
          <span class="date">2026-12-09</span>
        </div>'''
    new_card3 = '''        <div class="article-card">
          <span class="cat">使用保养</span>
          <h3><a href="articles/caidao-cunfang-bian-dun.html">菜刀存放避免钝化：刀架、刀套还是磁吸条</a></h3>
          <p>刀刃悬空、互不接触、保持干燥是防钝关键。三种收纳方式对比。</p>
          <span class="date">2026-12-11</span>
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
