from tree_sitter import Parser, Language
from logging import DEBUG
import tree_sitter_lc3asm as tslc3asm

from lc3asm.error import Error
from lc3asm.syntax import validate_syntax

LC3_LANGUAGE = Language(tslc3asm.language())

def make_parser() -> Parser:
    return Parser(LC3_LANGUAGE, logger = (DEBUG, 'preprocessor'))

def parse_tree(source: str, parser: Parser) -> (Tree, List[Error] | None):
    tree = parser.parse(source)
    errors = validate_syntax(tree)
    return tree, errors
