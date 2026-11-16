"""Generate the blog lists and separate article pages using Python's standard library."""
from pathlib import Path
from html import escape
from datetime import date
import json
import re

ROOT=Path(__file__).resolve().parents[1]
CATEGORIES={
    'all':('All posts','/blog/'),
    'digital-design':('Digital Design','/blog/digital-design/'),
    'paper-reviews':('Paper Reviews','/blog/paper-reviews/'),
    'research-ideas':('Research Ideas','/blog/research-ideas/'),
    'reading-list':('Reading List','/blog/reading-list/'),
}

def post_url(post):
    prefix='examples' if post.get('sample') else 'posts'
    return f'/blog/{prefix}/{post["slug"]}/'

def category_nav(selected):
    links=''.join(f'<a href="{url}"'+(' aria-current="page"' if key==selected else '')+f'>{label}</a>' for key,(label,url) in CATEGORIES.items())
    return '<nav class="zb-categories" aria-label="Blog categories">'+links+'</nav>'

def render_page(title,content,path):
    shell=(ROOT/'index.html').read_text()
    shell=re.sub(r'<title>.*?</title>','<title>'+escape(title)+' | Ziho Shin</title>',shell)
    header=re.search(r'<header>.*?</header>',shell,re.S).group(0)
    active=re.sub(r' aria-current="page"','',header).replace('<a href="/blog/">','<a href="/blog/" aria-current="page">')
    shell=shell.replace(header,active)
    shell=re.sub(r'<main id="main-content">.*?</main>',lambda _: '<main id="main-content">'+content+'</main>',shell,flags=re.S)
    target=ROOT/path.lstrip('/')/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(shell)

def generate():
    posts=json.loads((ROOT/'content/blog.json').read_text())
    slugs=set()
    for post in posts:
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',post['slug']), 'Invalid slug'
        assert post['slug'] not in slugs, 'Duplicate slug'
        slugs.add(post['slug'])
        assert post['category'] in CATEGORIES and post['category']!='all'
        body=(ROOT/post['body']).resolve()
        assert body.is_relative_to(ROOT/'content/posts') and body.is_file()
        if not post.get('sample'):date.fromisoformat(post['date'])
    posts.sort(key=lambda post:(not post.get('sample',False),post.get('date') or ''),reverse=True)
    for category,(label,url) in CATEGORIES.items():
        selected=[post for post in posts if category=='all' or post['category']==category]
        rows=[]
        for post in selected:
            display_title=('[예시] ' if post.get('sample') else '')+post['title']
            day='—' if post.get('sample') else escape(post['date'])
            cat_label,cat_url=CATEGORIES[post['category']]
            rows.append(f'<tr><td><a class="zb-post-title" href="{post_url(post)}">{escape(display_title)}</a></td><td><a href="{cat_url}">{cat_label}</a></td><td>{day}</td></tr>')
        if not rows:rows=['<tr><td colspan="3" class="zb-empty-list">No posts yet.</td></tr>']
        example_note='<p class="zb-sample-note">[예시] 표시는 화면 확인용 글이며, 실제 작성한 게시글이 아닙니다.</p>' if any(p.get('sample') for p in selected) else ''
        content='<h1>Blog</h1><p class="zr-lead">Digital design, paper reviews, and research ideas.</p>'+category_nav(category)
        content+=f'<section class="zb-board"><h2>{label}</h2><table class="zb-post-list"><colgroup><col><col class="zb-category-col"><col class="zb-date-col"></colgroup><thead><tr><th scope="col">Title</th><th scope="col">Category</th><th scope="col">Date</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table>'+example_note+'</section>'
        render_page('Blog' if category=='all' else label,content,url)
    for post in posts:
        label,category_url=CATEGORIES[post['category']]
        sample=post.get('sample',False)
        display_title=('[예시] ' if sample else '')+post['title']
        metadata='화면 구성 예시 · 실제 작성 글 아님' if sample else escape(post['date'])+' · Ziho Shin'
        content='<div class="zb-reading-links"><a href="/blog/">← All posts</a><a href="'+category_url+'">'+label+' 목록</a></div>'+category_nav(post['category'])
        content+='<article class="zb-article" lang="ko"><p class="zb-article-category">'+label+'</p><h1>'+escape(display_title)+'</h1><p class="zb-article-meta">'+metadata+'</p><div class="zb-article-body">'+(ROOT/post['body']).read_text()+'</div></article>'
        content+='<div class="zb-article-bottom"><a href="/blog/">← All posts</a><a href="'+category_url+'">'+label+' 목록</a></div>'
        render_page(display_title,content,post_url(post))
    print(f'Generated 5 category lists and {len(posts)} separate article pages.')

if __name__=='__main__':generate()
