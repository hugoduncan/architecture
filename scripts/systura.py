"""Systura CLI: Decisions operations. Entities and analysis are not implemented."""

import sys

try:
    from . import systura_cli as cli
    from . import systura_review as review
    from . import systura_maintain as maintain
    from . import systura_relationships as relationships
except ImportError:
    import systura_cli as cli
    import systura_review as review
    import systura_maintain as maintain
    import systura_relationships as relationships


CAPABILITIES = {"review": review, "maintain": maintain, "relationships": relationships}


def command_tree():
    """Compose execution and help from the same capability definitions."""
    parser = cli.parser("systura.py", __doc__)
    decisions = cli.decisions_parser(parser)
    groups = decisions.add_subparsers(dest="group", required=True, parser_class=cli.Parser)
    paths = {(): parser, ("decisions",): decisions}
    for name, module in CAPABILITIES.items():
        group = groups.add_parser(name)
        paths[("decisions", name)] = group
        for operation, operation_parser in module.register_commands(group).items():
            paths[("decisions", name, operation)] = operation_parser
    return parser, paths


def help_text(argv):
    """Select only the leading path; values and operands cannot extend it."""
    _, paths = command_tree()
    path, index = (), 0
    while index < len(argv):
        word = argv[index]
        if word == "--":
            break
        if word in ("-h", "--help"):
            index += 1
            continue
        option, equals, _ = word.partition("=")
        if not path and option in cli.GLOBAL_OPTIONS:
            if not equals:
                index += 1
                if index == len(argv) or argv[index].startswith("-"):
                    break
            index += 1
            continue
        candidate = (*path, word)
        if candidate not in paths:
            break
        path = candidate
        if len(path) == 3:
            break
        index += 1
    return paths[path].format_help()


def arguments(argv):
    """Validate selectors and capability arguments before repository admission."""
    parser, _ = command_tree()
    args = parser.parse_args(argv)
    if args.group != "relationships":
        CAPABILITIES[args.group].validate_arguments(args)
    return args


def run(args, context):
    """Delegate directly to the selected handler under the shared lock."""
    return CAPABILITIES[args.group].run(args, context)


def main(argv=None):
    return cli.main(arguments, run, help_text, argv)


if __name__ == "__main__":
    sys.exit(main())
