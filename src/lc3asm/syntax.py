from dataclasses import dataclass
from functools import reduce
from os import PathLike
from tree_sitter import Query, QueryCursor, Tree

from lc3asm import LC3_LANGUAGE, logger
logger = logger.getChild('syntax')

from .error import Error, ErrorType
from lc3asm.error import Location

def validate_syntax(path: PathLike, tree: Tree) -> Error | None:
    """Validates an AST and return true if there are no syntactic error."""
    logger.debug('Validating the syntax for %s...', path)
    missing_query = Query(LC3_LANGUAGE, """
        (MISSING) @missing
        (ERROR) @error
    """,)
    cursor = QueryCursor(missing_query)
    captures = cursor.captures(tree.root_node)

    if len(captures) == 0:
        return
    
    locations = [node for node in reduce(lambda a, b: a + b, captures.values())]
    locations = [Location.from_node(path, tree, node) for node in locations]
    errors = Error(locations, ErrorType.SyntaxError)

    return errors


