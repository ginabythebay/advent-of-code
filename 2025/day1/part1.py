import sys


def rotate(pos: int, amount: int) -> int:
    return (pos + amount) % 100


def die(msg: str) -> None:
        print(msg)
        sys.exit(-1)


def main() -> None:
    if len(sys.argv) != 2:
        die(f'run this like {sys.argv[0]} <input_file_name>')

    dial = 50
    zero_cnt = 0
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.rstrip()
            # skip blank lines
            if not line:
                continue
            direction = line[0].upper()
            amount = int(line[1:])

            if not (direction == 'L' or direction == 'R'):
                die(f'unable to parse [{line}]...first character should be "L" or "R" ')
            if amount == 0 and line[1:] != '0':
                die(f'unable to parse [{line}]...expected int after first character')

            if direction == 'L':
                amount = 0 - amount

            dial = rotate(dial, amount)
            if dial == 0:
                zero_cnt += 1

    print(f'zero count: {zero_cnt}')


if __name__ == '__main__':
    main()
