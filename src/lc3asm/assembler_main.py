from argparse import ArgumentParser, Namespace
from pathlib import Path
from . import logger
from .assembler import assemble
from .preprocessor import preprocess

def parse_args() -> Namespace:
    parser = ArgumentParser('lc3asm', '<source_file> [<output_file>]', 'A super simple extended assembler compiler for LC3.')
    _ = parser.add_argument('input')
    _ = parser.add_argument('-s', '--output-preprocessor', required=False, help='Outputs assembly file after preprocessing.')
    _ = parser.add_argument('-o', '--output', required=False, help='Where to output the resulting .obj file')

    args = parser.parse_args()

    args.input = Path(args.input)

    if not args.output:
        args.output = args.input.with_suffix('obj')
        logger.debug("No output filename provided, changing %s to %s", args.input, args.output)

    if args.output_preprocessor:
            args.output_preprocessor = Path(args.output_preprocessor)

    return args

def assembler_main() -> None:

    args = parse_args()

    input_file = open(args.input, 'r').read()
    postprocess = preprocess(input_file)

    if args.output_preprocessor:
        open(args.output_preprocessor, 'w').write(postprocess)

    obj_file = assemble(input_file)
    open(args.output, 'wb').write(obj_file)



    


