"""Bounded Markdown navigation transformations; historical refs are not links."""

import posixpath
import re

INLINE = re.compile(r'(?<!!)\[([^\[\]\n]+)\]\(([^\s()<>]+)\)')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})')
REFERENCE = re.compile(r'^ {0,3}\[[^\]]+\]:\s*\S+', re.M)


def relative_target(source, destination):
    if (destination.startswith(('/', '#', '//'))
            or re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:', destination)):
        return None
    if any(c in destination for c in '?%\\'):
        raise ValueError(f'{source}: unsupported relative destination {destination}')
    path, marker, fragment = destination.partition('#')
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), path)), marker + fragment


def code_pieces(text):
    """Alternating prose/code spans across lines; unmatched runs remain prose."""
    runs = list(re.finditer(r'`+', text))
    pieces, cursor, index = [], 0, 0
    while index < len(runs):
        opening = runs[index]
        closing_index = next((j for j in range(index + 1, len(runs))
                              if len(runs[j].group()) == len(opening.group())), None)
        if closing_index is None:
            index += 1
            continue
        closing = runs[closing_index]
        pieces.extend((text[cursor:opening.start()], text[opening.start():closing.end()]))
        cursor = closing.end()
        index = closing_index + 1
    pieces.append(text[cursor:])
    return pieces


def prose(text, source, destination, moves, titles):
    pieces = code_pieces(text)
    for number in range(0, len(pieces), 2):
        piece = pieces[number]
        if source != destination and (REFERENCE.search(piece) or '<a ' in piece or '<img ' in piece or '![' in piece):
            raise ValueError(f'{source}: unsupported navigation in moved definition')
        seen = []
        def transform(match):
            label, link = match.groups()
            if re.fullmatch(r'[^\s]+@[0-9a-fA-F]+', label):
                seen.append(match.group(0))
                return match.group(0)
            target = relative_target(source, link)
            seen.append(match.group(0))
            if target is None:
                return match.group(0)
            path, fragment = target
            new_path = moves.get(path, path)
            if path in titles:
                ident, title = titles[path]
                canonical = re.fullmatch(re.escape(ident) + r'(@[1-9][0-9]*)? — .+', label)
                if canonical:
                    # Pins are logical bases: repair the title, never the number.
                    label = ident + (canonical[1] or '') + ' — ' + title
            if new_path != path or source != destination:
                link = posixpath.relpath(new_path, posixpath.dirname(destination)) + fragment
            return f'[{label}]({link})'
        changed = INLINE.sub(transform, piece)
        remainder = piece
        for match in seen:
            remainder = remainder.replace(match, '', 1)
        for old in moves:
            old_link = posixpath.relpath(old, posixpath.dirname(source))
            if old_link in remainder:
                raise ValueError(f'{source}: affected path outside supported inline link: {old_link}')
        if source != destination and re.search(r'\]\([^)]*\)', remainder):
            raise ValueError(f'{source}: unsupported link syntax in moved definition')
        pieces[number] = changed
    return ''.join(pieces)


def rewrite(text, source, destination, moves, titles):
    """Preserve fenced/code examples; reject unsupported navigation, never guess."""
    if not moves and not titles and source == destination:
        return text
    output, block, fence = [], [], None
    for line in text.splitlines(keepends=True):
        if fence:
            output.append(line)
            if re.fullmatch(r' {0,3}' + re.escape(fence[0]) + '{' + str(len(fence)) + r',}\s*', line):
                fence = None
            continue
        if not line.strip():
            output.append(prose(''.join(block), source, destination, moves, titles))
            block = []
            output.append(line)
            continue
        opening = FENCE.match(line)
        if opening:
            output.append(prose(''.join(block), source, destination, moves, titles))
            block = []
            output.append(line)
            fence = opening[1]
        else:
            block.append(line)
    output.append(prose(''.join(block), source, destination, moves, titles))
    return ''.join(output)
