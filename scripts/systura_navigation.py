"""Bounded Markdown navigation transformations; historical refs are not links."""

import posixpath
import re

try:
    from .systura_catalog import fence_state
except ImportError:
    from systura_catalog import fence_state

INLINE = re.compile(r'(?<!!)\[([^\[\]\n]+)\]\(([^\s()<>]+)\)')
HTML = re.compile(r'''<!--.*?-->|<[/!?A-Za-z](?:[^>"']|"[^"]*"|'[^']*')*>''', re.S)
# Inspect only destination positions, never arbitrary prose or link labels.
UNSUPPORTED_INLINE = re.compile(r'\]\(\s*<?([^\s<>)]*)')
# Recognize quote/list prefixes only to reject reference navigation, not rewrite it.
REFERENCE_PREFIX = r'^(?: {0,3}(?:>[ \t]?|(?:[-+*]|[0-9]{1,9}[.)])[ \t]+))* {0,3}'
REFERENCE_DESTINATION = re.compile(REFERENCE_PREFIX + r'\[[^\]]+\]:\s*<?([^\s<>]+)', re.M)
HTML_DESTINATION = re.compile(
    r"""\b(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)
REFERENCE = re.compile(REFERENCE_PREFIX + r'\[[^\]]+\]:\s*\S+', re.M)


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
        start = opening.start()
        preceding = start
        while preceding > 0 and text[preceding - 1] == '\\':
            preceding -= 1
        # Outside code, an odd backslash run escapes only the first tick.
        # Any remaining ticks can open a span. Inside code, escapes do not apply.
        start += (start - preceding) % 2
        width = opening.end() - start
        if not width:
            index += 1
            continue
        closing_index = next((j for j in range(index + 1, len(runs))
                              if len(runs[j].group()) == width), None)
        if closing_index is None:
            index += 1
            continue
        closing = runs[closing_index]
        pieces.extend((text[cursor:start], text[start:closing.end()]))
        cursor = closing.end()
        index = closing_index + 1
    pieces.append(text[cursor:])
    return pieces


def navigation_text(text):
    """Mask escaped syntax without changing offsets into the original prose."""
    masked = list(text)
    backslashes = 0
    brackets = []
    for index, char in enumerate(text):
        escaped = backslashes % 2 == 1
        if escaped and char in '![]<':
            masked[index] = ' '
        elif char == '[':
            brackets.append(index)
        elif char == ']':
            if brackets:
                brackets.pop()
            else:
                # An escaped opener does not introduce an inline destination.
                masked[index] = ' '
        backslashes = backslashes + 1 if char == '\\' else 0
    return ''.join(masked)


def unsupported_containers(text):
    """Locate HTML and nested labels before any inner link can be consumed."""
    spans = [match.span() for match in HTML.finditer(text)]
    stack = []
    for index, char in enumerate(text):
        if char == '[':
            stack.append(index)
        elif char == ']' and stack:
            start = stack.pop()
            if '[' in text[start + 1:index]:
                spans.append((start, index + 1))
    return spans


def unsupported_destinations(text):
    """Find bounded Markdown destinations and HTML navigation attributes."""
    for pattern in (UNSUPPORTED_INLINE, REFERENCE_DESTINATION):
        for match in pattern.finditer(text):
            yield match[1]
    for container in HTML.finditer(text):
        for match in HTML_DESTINATION.finditer(container.group()):
            yield next(value for value in match.groups() if value is not None)


def transform_link(original, label, link, source, destination, moves, titles):
    """Transform one supported link, preserving exact citations and external URLs."""
    if re.fullmatch(r'[^\s]+@[0-9a-fA-F]+', label):
        return original
    target = relative_target(source, link)
    if target is None:
        return original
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


def transform_inline(piece, syntax, containers, source, destination, moves, titles):
    """Return changed text and consumed spans in the original offset space.

    Matches inside unsupported containers stay visible to residual validation.
    Read labels and unchanged text from PIECE, never the masked SYNTAX view.
    """
    changed, consumed, cursor = [], [], 0
    for match in INLINE.finditer(syntax):
        start, end = match.span()
        original = piece[start:end]
        if any(left <= start < right for left, right in containers):
            replacement = original
        else:
            label, link = (piece[left:right] for left, right in
                           (match.span(1), match.span(2)))
            replacement = transform_link(original, label, link, source, destination, moves, titles)
            consumed.append((start, end))
        changed.extend((piece[cursor:start], replacement))
        cursor = end
    changed.append(piece[cursor:])
    return ''.join(changed), consumed


def validate_remainder(syntax, consumed, source, destination, affected):
    """Reject unsupported affected navigation after removing only consumed spans."""
    remainder = syntax
    for start, end in reversed(consumed):
        remainder = remainder[:start] + remainder[end:]
    for token in unsupported_destinations(remainder):
        # Use the same rejection boundary as supported inline links. Do not
        # suppress unsupported local encodings or queries based on spelling.
        target = relative_target(source, token)
        if target is not None and target[0] in affected:
            raise ValueError(f'{source}: affected path outside supported inline link: {token}')
    if source != destination and re.search(r'\]\([^)]*\)', remainder):
        raise ValueError(f'{source}: unsupported link syntax in moved definition')


def prose(text, source, destination, moves, titles):
    pieces = code_pieces(text)
    for number in range(0, len(pieces), 2):
        piece = pieces[number]
        syntax = navigation_text(piece)
        if source != destination and (REFERENCE.search(syntax) or '<a ' in syntax or '<img ' in syntax or '![' in syntax):
            raise ValueError(f'{source}: unsupported navigation in moved definition')
        containers = unsupported_containers(syntax)
        if source != destination and containers:
            raise ValueError(f'{source}: unsupported navigation in moved definition')
        changed, consumed = transform_inline(piece, syntax, containers, source, destination, moves, titles)
        validate_remainder(syntax, consumed, source, destination, moves.keys() | titles.keys())
        pieces[number] = changed
    return ''.join(pieces)


def rewrite(text, source, destination, moves, titles):
    """Preserve fenced/code examples; reject unsupported navigation, never guess."""
    if not moves and not titles and source == destination:
        return text
    output, block, fence = [], [], None
    for line in text.splitlines(keepends=True):
        if fence:
            fence, _ = fence_state(fence, line)
            output.append(line)
            continue
        if not line.strip():
            output.append(prose(''.join(block), source, destination, moves, titles))
            block = []
            output.append(line)
            continue
        fence, inert = fence_state(None, line)
        if inert:
            output.append(prose(''.join(block), source, destination, moves, titles))
            block = []
            output.append(line)
        else:
            block.append(line)
    output.append(prose(''.join(block), source, destination, moves, titles))
    return ''.join(output)
