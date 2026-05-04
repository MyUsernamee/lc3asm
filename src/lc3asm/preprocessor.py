from logging import DEBUG
from os import PathLike
from tree_sitter import Language, Parser, QueryCursor, Tree

from . import logger, SEPARATOR_WIDTH
from .parser import parse_tree

logger = logger.getChild('preprocessor')

def get_includes(tree: Tree) -> List[Path]:
    """Get all paths to files attemping to be included in the tree"""
    query = Query(""" (directive (string_literal) @include) """)
    logger.debug("Making includes query...")
    cursor = QueryCursor(query)
    captures = query_cursor.captures()
    
def preprocess(path: PathLike, source: str, parser: Parser) -> str:
    tree, errors = parse_tree(source_file)

    if errors:
        logger.error(f"Error while parsing file {path}.\n{'_' * SEPARATOR_WIDTH}")
        for error in errors:
            error.log(logger)

    includes = get_includes(tree)
