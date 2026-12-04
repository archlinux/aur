"""Render the reviewed English Qoder Terms of Service as UTF-8 plain text."""

import argparse
import re
import sys
from datetime import datetime
from difflib import SequenceMatcher
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import TreeBuilder


class MainContent(HTMLParser):
    """Read the rendered main element, independently of CSS names and hydration data."""

    void = set('area base br col embed hr img input link meta param source track wbr'.split())

    def __init__(self):
        super().__init__()
        self.tree = TreeBuilder()
        self.tags = []
        self.root = None

    def handle_starttag(self, tag, attrs):
        if tag == 'main' and (self.tags or self.root is not None):
            raise ValueError('ambiguous main element')
        if self.tags or tag == 'main':
            self.tree.start(tag, dict(attrs))
            if tag in self.void:
                self.tree.end(tag)
            else:
                self.tags.append(tag)

    def handle_endtag(self, tag):
        if self.tags and tag not in self.void:
            if self.tags.pop() != tag:
                raise ValueError(f'unbalanced markup near </{tag}>')
            self.tree.end(tag)
            if tag == 'main':
                self.root = self.tree.close()

    def handle_data(self, data):
        if self.tags:
            self.tree.data(data)


def clean(text):
    return ' '.join(text.split())


def prose(node):
    text = node.text or ''
    for child in node:
        if child.tag not in ('strong', 'b', 'em', 'i', 'span', 'a'):
            raise ValueError(f'unexpected inline element <{child.tag}>')
        label = prose(child)
        if child.tag == 'a':
            href = child.get('href', '')
            url = urlsplit(href)
            if not clean(label) or not ((url.scheme == 'https' and url.netloc) or
                                        (url.scheme == 'mailto' and url.path)):
                raise ValueError('incomplete or unexpected link')
            if label != href:
                label += f' <{href}>'
        text += label + (child.tail or '')
    return text


def blocks(node):
    if (node.text or '').strip() or any((child.tail or '').strip() for child in node):
        raise ValueError(f'unexpected prose between blocks in <{node.tag}>')


def render_list(node, lines, depth=0):
    blocks(node)
    signature = f'{node.tag}{len(node)}'
    if node.tag == 'ol' and node.attrib.keys() & {'start', 'reversed', 'type'}:
        raise ValueError('review changed list numbering')
    for index, item in enumerate(node, 1):
        if item.tag != 'li' or 'value' in item.attrib:
            raise ValueError('unexpected list item or numbering')
        # Nested lists follow the lead text. Some items wrap their lead in <p>.
        children = list(item)
        sublists = []
        while children and children[-1].tag in ('ol', 'ul'):
            sub = children.pop()
            if (sub.tail or '').strip():
                raise ValueError('unexpected prose following nested list')
            sublists.insert(0, sub)
        item[:] = children
        if len(children) == 1 and children[0].tag == 'p':
            blocks(item)
            item = children[0]
        text = clean(prose(item))
        if not text:
            raise ValueError('empty list item')
        marker = f'{index}.' if node.tag == 'ol' else '-'
        lines.append('  ' * depth + f'{marker} {text}')
        for sub in sublists:
            signature += f'/{index}:{render_list(sub, lines, depth + 1)}'
    return signature


# The reviewed block sequence catches missing unnumbered paragraphs and nested
# items too. Keep upstream's original numbering (including 8.4 in section 9).
OUTLINE = '''p p
p p p
2.1 2.2 ol3/3:ul3 2.3 ol3 2.4
3.1 3.1.1 3.1.2 3.1.3 3.1.4 3.2 p p 3.2.1 3.2.2 ol11 3.2.3 3.2.4 3.2.5 3.2.6 3.2.7 3.2.8 3.2.9 3.2.10 3.2.11 3.2.12 3.2.13 3.2.14 p
4.1 4.2 4.3
5.1 ol8/2:ul2/1:ul2 5.2 5.3
6.1 6.2 ol2/2:ul3/3:ul2 6.3 ol6 6.4 ol4 6.5 6.6
7.1 7.2 7.3 7.4 ol3 p 7.5 ol3 7.6 ol2
p 8.1 8.2 8.3 8.4 8.5 8.6 8.7
9.1 9.2 ol6 9.3 8.4
10.1 ol2 10.2 ol2/1:ul3
p
p ul5 p p p
13.1 ol6/6:ul4 13.3 13.4 13.5 ol2 13.6
14.1 ol6/6:ul4 p p 14.2
15.1 15.2 15.3 15.4 ol3
16.1 ol7 16.2 16.3 16.4 16.5 ol4 16.6 16.7 16.8 ol4 16.9 16.10 16.11 16.12 16.13 16.14 16.15 16.16 16.17 16.18'''.splitlines()


def extract(source):
    page = MainContent()
    page.feed(source)
    page.close()
    if page.root is None or page.tags:
        raise ValueError('missing or incomplete main element')
    articles = [parent for parent in page.root.iter() for title in parent.findall('h1')
                if clean(''.join(title.itertext())) == 'Terms of Service']
    if len(articles) != 1:
        raise ValueError('expected one English Terms of Service article')
    article = articles[0]
    # Remove the rendered article from consideration without discarding its tail.
    # Outside it, allow page chrome and whitespace-only layout wrappers.
    def check_surroundings(node):
        if node is article:
            return
        if node.tag in ('aside', 'nav', 'footer', 'header', 'script', 'style'):
            return
        blocks(node)
        for child in node:
            check_surroundings(child)

    check_surroundings(page.root)
    blocks(article)
    links = len(list(article.iter('a')))
    sections = []
    paragraphs = []
    for node in article:
        if node.tag in ('h1', 'p'):
            text = clean(prose(node))
            if not text:
                raise ValueError('empty heading or paragraph')
            if node.tag == 'h1':
                if sections and not re.fullmatch(rf'{len(sections)}\. .+', text):
                    raise ValueError(f'unexpected section heading: {text}')
                sections.append([])
            else:
                number = re.match(r'(\d+(?:\.\d+)+)\.\s', text)
                if not sections:
                    raise ValueError('missing initial title')
                sections[-1].append(number[1] if number else 'p')
        elif node.tag in ('ol', 'ul') and sections:
            lines = []
            sections[-1].append(render_list(node, lines))
            text = '\n'.join(lines)
        else:
            raise ValueError(f'unexpected article block <{node.tag}>')
        paragraphs.append(text)
    if [' '.join(section) for section in sections] != OUTLINE or links != 10:
        raise ValueError('article outline or links changed; review upstream terms')
    datetime.strptime(paragraphs[1], 'Last updated: %B %d, %Y')
    if not (paragraphs[-1].startswith('16.18. Changes to these Terms.') and
            paragraphs[-1].endswith('immediately instruct us to terminate your account in accordance with these Terms.')):
        raise ValueError('missing or changed ending of clause 16.18')
    return '\n\n'.join(paragraphs) + '\n'


def check_against_packaged_terms(text, previous):
    # At migration the tracked baseline is still the original HTML snapshot.
    if previous.lstrip().lower().startswith('<!doctype html'):
        previous = extract(previous)
    old_lines = previous.splitlines()
    new_lines = text.splitlines()
    if len(old_lines) != len(new_lines):
        raise ValueError('paragraph or list layout differs from packaged LICENSE; review upstream')
    for line_no, (old, new) in enumerate(zip(old_lines, new_lines), 1):
        if old == new:
            continue
        # Compare each paragraph/list item independently. Additions elsewhere
        # must not conceal a deleted clause body or a missing run of words.
        old_words = re.findall(r'\w+|[^\w\s]', old)
        new_words = re.findall(r'\w+|[^\w\s]', new)
        edits = SequenceMatcher(None, old_words, new_words, autojunk=False).get_opcodes()
        # An isolated deletion can remove a legal exception even if another
        # edit in the same paragraph adds words or changes punctuation.
        deleted_words = any(op == 'delete' and any(word.isalnum() for word in old_words[a:b])
                            for op, a, b, _, _ in edits)
        removed = sum(b - a for op, a, b, _, _ in edits if op != 'equal')
        added = sum(d - c for op, _, _, c, d in edits if op != 'equal')
        large_cut = any((b - a) - (d - c) >= 8 for _, a, b, c, d in edits)
        substantial_loss = bool(old_words) and 3 * (removed - added) >= len(old_words)
        if deleted_words or large_cut or substantial_loss:
            raise ValueError(f'possible truncation at LICENSE line {line_no} ({old[:60]}…); review upstream')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('page', type=Path)
    parser.add_argument('--baseline', type=Path, default=Path(__file__).with_name('LICENSE'))
    args = parser.parse_args()
    try:
        text = extract(args.page.read_text(encoding='utf-8'))
        check_against_packaged_terms(text, args.baseline.read_text(encoding='utf-8'))
    except (ValueError, OSError) as error:
        sys.exit(f'ERROR extracting Qoder terms: {error}')
    sys.stdout.buffer.write(text.encode('utf-8'))
