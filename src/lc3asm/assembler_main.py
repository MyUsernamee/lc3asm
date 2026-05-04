from argparse import ArgumentParser

def assembler_main() -> None:
    parser = ArgumentParser('lc3asm', '<source_file> [<output_file>]', 'A super simple extended assembler compiler for LC3.')
    _ = parser.add_argument('input_filename')
    _ = parser.add_argument('-s', required=False, help='Outputs assembly file after preprocessing.')
    _ = parser.add_argument('-o', '--output', required=False, help='Where to output the resulting .obj file')

          

