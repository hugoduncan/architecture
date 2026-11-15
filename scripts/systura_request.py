"""Validate the complete caller-carried publication request before dispatch."""

import re
from pathlib import PurePosixPath


try:
    from . import systura_catalog as catalog
except ImportError:
    import systura_catalog as catalog


def require(condition):
    if not condition:
        raise ValueError('malformed preview request')


def text(value):
    return isinstance(value, str) and bool(value) and '\0' not in value


def absolute(value):
    return text(value) and value.startswith('/')


def relative(value):
    return text(value) and not value.startswith('/') and '..' not in PurePosixPath(value).parts


def positive(value):
    return type(value) is int and 0 < value <= catalog.MAX_REVISION


def integer(value):
    return type(value) is int and value >= 0


def digest(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def oid(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{40}|[0-9a-f]{64}', value) is not None


def nullable(check):
    return lambda value: value is None or check(value)


def fields(value, schema):
    require(isinstance(value, dict) and value.keys() == schema.keys())
    for key, check in schema.items():
        require(check(value[key]))
    return True


def rows(value, schema, identity):
    require(isinstance(value, list))
    for row in value:
        fields(row, schema)
    keys = [row[identity] for row in value]
    require(keys == sorted(set(keys)))
    return True


def ordered(value, check):
    require(isinstance(value, list) and all(check(item) for item in value))
    require(value == sorted(set(value)))
    return True


def arguments(name, args):
    require(isinstance(args, dict))
    ident = lambda v: text(v) and re.fullmatch(r'[^\s\[\]]+', v) is not None
    schemas = {
        'preview-pin': ({'source', 'kind', 'target', 'revision', 'affirm-reconciled', 'source-classification'}, {'prepared-revision'}),
        'preview-revision': ({'id'}, {'material', 'non-material', 'reason', 'prepared-revision'}),
        'preview-init-marker': ({'id', 'path'}, set()),
        'build': (set(), set()), 'change': ({'id', 'non-material'}, {'title', 'path'}),
        'retire': ({'id'}, set()), 'restore': ({'id'}, set()),
        'reindex': ({'non-material'}, set()),
    }
    require(isinstance(name, str) and name in schemas)
    required, optional = schemas[name]
    require(required <= args.keys() <= required | optional)
    checks = {'id': ident, 'source': ident, 'target': ident, 'path': relative,
              'title': text, 'revision': positive, 'prepared-revision': positive,
              'material': lambda v: v is True, 'non-material': lambda v: v is True,
              'affirm-reconciled': lambda v: v is True,
              'kind': lambda v: v in ('depends-on', 'addresses'),
              'source-classification': lambda v: v in ('non-material', 'prepared-material', 'new'),
              'reason': lambda v: v in ('continuing-requirement', 'complete-unknown')}
    for key, value in args.items():
        require(checks[key](value))
    if name == 'preview-pin':
        require(('prepared-revision' in args) == (args['source-classification'] == 'prepared-material'))
    if name == 'preview-revision':
        require(('material' in args) != ('non-material' in args))
        require(('reason' in args) == ('material' in args))
    if name == 'change':
        require('title' in args or 'path' in args)


def validate(req):
    require(isinstance(req, dict) and set(req) == {'version', 'repository', 'operation', 'capture', 'proposal'})
    require(type(req['version']) is int and req['version'] == 1 and absolute(req['repository']))
    op = req['operation']
    require(isinstance(op, dict) and set(op) == {'name', 'arguments', 'conflicts'})
    arguments(op['name'], op['arguments'])
    ordered(op['conflicts'], absolute)
    rows(req['proposal'], {'path': relative, 'before': nullable(digest), 'after': nullable(digest)}, 'path')
    stat = lambda v: fields(v, dict.fromkeys(('device', 'inode', 'size', 'mtime_ns', 'ctime_ns'), integer))
    numbers = lambda v: ordered(v, positive)
    conflict_document = lambda v: fields(v, {
        'format': lambda x: x == 'systura-conflicts/1',
        'conflicts': lambda x: isinstance(x, list) and all(fields(e, {
            'id': text, 'revision': positive, 'note': lambda n: text(n) and bool(n.strip())}) for e in x)})
    fields(req['capture'], {
        'head': lambda v: fields(v, {'oid': oid, 'symbolic': nullable(text)}),
        'refs': lambda v: rows(v, {'name': text, 'oid': oid}, 'name'),
        'history_configuration': lambda v: fields(v, {'shallow': lambda x: type(x) is bool, 'grafts_sha256': nullable(digest)}),
        'index': lambda v: fields(v, {
            'storage': lambda x: rows(x, {'path': absolute, 'sha256': nullable(digest)}, 'path'),
            'entries': lambda x: rows(x, {'path': relative, 'mode': lambda m: isinstance(m, str) and re.fullmatch('[0-7]{6}', m) is not None,
                                         'oid': oid, 'stage': lambda n: type(n) is int and n == 0}, 'path')}),
        'files': lambda v: rows(v, {'path': relative, 'kind': lambda k: k in ('file', 'absent'),
                                  'mode': nullable(integer), 'sha256': nullable(digest), 'stat': nullable(stat)}, 'path'),
        'directories': lambda v: rows(v, {'path': relative, 'device': integer, 'inode': integer, 'mode': integer}, 'path'),
        'path_sets': lambda v: fields(v, dict.fromkeys(('model', 'navigation', 'absent'), lambda x: ordered(x, relative))),
        'allocations': lambda v: rows(v, {'id': text, 'retained': numbers, 'index': numbers, 'working': numbers}, 'id'),
        'conflicts': lambda v: rows(v, {'path': absolute, 'sha256': digest, 'document': conflict_document}, 'path'),
    })
    require(op['conflicts'] == [e['path'] for e in req['capture']['conflicts']])
    for entry in req['capture']['files']:
        require(all(entry[k] is None for k in ('mode', 'sha256', 'stat')) if entry['kind'] == 'absent'
                else all(entry[k] is not None for k in ('mode', 'sha256', 'stat')))
