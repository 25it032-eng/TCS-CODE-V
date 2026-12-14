
def solve():
    # Read the 3 rows of digit patterns
    rows = [input() for _ in range(3)]

    # Read the 3 rows of operator patterns
    op_rows = [input() for _ in range(3)]

    # Read the 3 rows of expression patterns
    exp_rows = [input() for _ in range(3)]

    # Find the maximum line width
    width = max(map(len, rows + op_rows + exp_rows))

    rows = [s.ljust(width) for s in rows]
    op_rows = [s.ljust(width) for s in op_rows]
    exp_rows = [s.ljust(width) for s in exp_rows]

    # Extract 3x3 patterns
    def extract_patterns(data):
        patterns = []
        for c in range(0, len(data[0]) - 2, 3):
            pattern = ''.join(
                data[r][c:c+3] for r in range(3)
            )
            patterns.append(pattern)
        return patterns

    digit_patterns = extract_patterns(rows)
    operator_patterns = extract_patterns(op_rows)
    expression_patterns = extract_patterns(exp_rows)

    # Map digit patterns to digits
    digit_map = {}
    for i, pattern in enumerate(digit_patterns):
        digit_map[pattern] = str(i)

    # Operator order:
    # OR, AND, NOT, opening bracket, closing bracket
    symbols = ['|', '&', '!', '(', ')']

    operator_map = {}
    for i, pattern in enumerate(operator_patterns):
        operator_map[pattern] = symbols[i]

    # Convert a digit to its 9-bit representation
    def binary_digit(d):
        return format(int(d), '09b')

    # Decode expression into tokens
    tokens = []
    i = 0

    while i < len(expression_patterns):
        p = expression_patterns[i]

        if p in digit_map:
            number = ''

            while i < len(expression_patterns):
                p = expression_patterns[i]

                if p not in digit_map:
                    break

                number += binary_digit(digit_map[p])
                i += 1

            tokens.append(int(number, 2))
            continue

        elif p in operator_map:
            tokens.append(operator_map[p])

        i += 1

    # Evaluate using recursive descent
    pos = 0

    def parse_primary():
        nonlocal pos

        if tokens[pos] == '(':
            pos += 1
            value = parse_or()
            pos += 1
            return value

        value = tokens[pos]
        pos += 1
        return value

    def parse_not():
        nonlocal pos

        if pos < len(tokens) and tokens[pos] == '!':
            pos += 1
            return ~parse_not()

        return parse_primary()

    def parse_or():
        nonlocal pos

        value = parse_not()

        while pos < len(tokens) and tokens[pos] == '|':
            pos += 1
            value |= parse_not()

        return value

    def parse_and():
        nonlocal pos

        value = parse_or()

        while pos < len(tokens) and tokens[pos] == '&':
            pos += 1
            value &= parse_or()

        return value

    answer = parse_and()

    print(answer)


solve()
