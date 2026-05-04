from dataclasses import dataclass
from functools import reduce
from os import PathLike
from tree_sitter import Query, QueryCursor, Tree

from .error import Error, ErrorType
from lc3asm.error import Location

def validate_syntax(tree: Tree, location: PathLike) -> List[Error] | None:
    """Validates an AST and return true if there are no syntactic error."""
    missing_query = Query("""
        (MISSING) @missing
        (ERROR) @error
    """,)
    cursor = QueryCursor(missing_query)
    captures = cursor.captures(tree.root_node)

    if len(captures) == 0:
        return
    
    locations = [node for node in reduce(lambda a, b: a + b, captures.values())]
    locations = [Location(location, tree.root_node.text, node.start_byte, node.end_byte, node.start_point.row, node.end_point.row) for node in locations]
    errors = [Error(loc, ErrorType.SyntaxError) for loc in locations]

    return errors


