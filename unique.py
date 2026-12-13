"""Keep the first occurrence of each line from standard input."""
import argparse
import sys


def unique(lines, ignore_case=False, trim=False):
    seen = set()
    for raw in lines:
        line = raw.rstrip('\r\n')
        key = line.strip() if trim else line
        if ignore_case:
            key = key.casefold()
        if key not in seen:
            seen.add(key)
            yield line


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-i', '--ignore-case', action='store_true', help='compare using Unicode case folding')
    parser.add_argument('-t', '--trim', action='store_true', help='ignore surrounding whitespace when comparing')
    parser.add_argument('--test', action='store_true', help='run smoke tests and exit')
    args = parser.parse_args()
    if args.test:
        assert list(unique(['b', 'a', 'b\n', '', ''])) == ['b', 'a', '']
        assert list(unique([' A ', 'a'], True, True)) == [' A ']
        assert list(unique(['Straße', 'STRASSE'], True)) == ['Straße']
        print('OK')
    else:
        for item in unique(sys.stdin, args.ignore_case, args.trim):
            print(item)
