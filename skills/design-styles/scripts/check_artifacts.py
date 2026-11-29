#!/usr/bin/env python3
# coding: utf-8
"""只读检查设计交接 HTML 的结构与本地链接；不验证渲染或动态业务。"""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

DEFAULT_FILES = ['design/screen.html', 'design-styles/style-spec.html', 'design-styles/component-spec.html']


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.has_title = False
        self.has_viewport = False

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if data.get('id'):
            self.ids.append(data['id'])
        if tag == 'title':
            self.has_title = True
        if tag == 'meta' and data.get('name', '').lower() == 'viewport':
            self.has_viewport = True
        for key in ('href', 'src', 'poster'):
            if data.get(key):
                self.links.append((tag, key, data[key]))


def check(path):
    errors, notes = [], []
    if not path.is_file():
        return ['文件不存在'], notes
    source = path.read_text(encoding='utf-8')
    doc = Document()
    doc.feed(source)
    if not doc.has_title:
        errors.append('缺少 title')
    if not doc.has_viewport:
        errors.append('缺少 viewport')
    for ident, count in Counter(doc.ids).items():
        if count > 1:
            errors.append(f'重复 ID: {ident}')
    for tag, key, value in doc.links:
        url = urlsplit(value)
        if url.scheme or url.netloc:
            if url.scheme in ('http', 'https') and tag != 'a':
                notes.append(f'外部资源，需核实离线可用性: {value}')
            elif url.scheme == 'blob':
                notes.append(f'Blob 引用，需核实重开文件后仍可用: {value}')
            continue
        if url.path:
            target = path.parent / unquote(url.path)
            if not target.exists():
                errors.append(f'本地目标不存在: {value}')
        elif url.fragment and unquote(url.fragment) not in doc.ids:
            notes.append(f'非静态锚点，核实是否动态路由: {value}')
    # 不将 script 文本中的 CSS 选择器当作链接；srcdoc、CSS URL 与动态内容由浏览器核对。
    return errors, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--files', nargs='+', default=DEFAULT_FILES)
    args = parser.parse_args()
    total = 0
    for name in args.files:
        errors, notes = check(args.root / name)
        total += len(errors)
        print(f'{name}: {"FAIL" if errors else "OK"}')
        for item in errors:
            print(f'  ERROR: {item}')
        for item in notes:
            print(f'  REVIEW: {item}')
    print(f'结构错误 {total} 项；未检查 iframe srcdoc、CSS 资源、运行时行为和视觉效果。')
    return 1 if total else 0


if __name__ == '__main__':
    raise SystemExit(main())
