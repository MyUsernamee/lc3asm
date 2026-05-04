from argparse import ArgumentParser

def main() -> None:
    parser = ArgumentParser('lc3asm', '<file>')
    _ = parser.add_argument('filename')
