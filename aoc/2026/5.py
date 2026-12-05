from typing import Literal

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"

Button = (tuple[Literal['append'], str]
          | tuple[Literal['mul'], int]
          | tuple[Literal['div'], int]
          | tuple[Literal['replace'], str, str]
          | tuple[Literal['oct']]
          | tuple[Literal['bksp']])


def parse_buttons(raw_text):
    """Parses whitespace-separated '[...]' button tokens into tagged tuples."""
    buttons: list[Button] = []
    for token in raw_text.split():
        if len(token) < 3 or token[0] != '[' or token[-1] != ']':
            raise ValueError(f'Unrecognized button token: {token!r}')
        label = token[1:-1]
        if label == 'oct':
            buttons.append(('oct', ))
        elif label == 'bksp':
            buttons.append(('bksp', ))
        elif label.startswith('*') and label[1:].isdigit():
            buttons.append(('mul', int(label[1:])))
        elif label.startswith('/') and label[1:].isdigit():
            divisor = int(label[1:])
            if divisor == 0:
                raise ValueError(
                    f'Division by zero button is invalid: {token!r}')
            buttons.append(('div', divisor))
        elif '->' in label:
            src, dst = label.split('->', maxsplit=1)
            if not (src.isdigit() and dst.isdigit()):
                raise ValueError(f'Invalid replace button: {token!r}')
            buttons.append(('replace', src, dst))
        elif label.isdigit():
            buttons.append(('append', label))
        else:
            raise ValueError(f'Unrecognized button token: {token!r}')
    return buttons


def apply_button(button, value):
    """Applies a single parsed button press to the displayed value."""
    match button:
        case ('append', digits):
            return int(digits) if value == 0 else int(f'{value}{digits}')
        case ('mul', factor):
            return value * factor
        case ('div', divisor):
            return value // divisor
        case ('replace', src, dst):
            return int(str(value).replace(src, dst))
        case ('oct', ):
            return int(format(value, 'o'))
        case ('bksp', ):
            return value // 10
        case _:
            raise ValueError(f'Unknown button: {button!r}')


def reachable_values(buttons, max_presses=None, max_value=None, start=0):
    seen = {start}
    current_level = {start}
    presses = 0
    while current_level and (max_presses is None or presses < max_presses):
        next_level = set()
        for value in current_level:
            for button in buttons:
                next_value = apply_button(button, value)
                if max_value is not None and next_value > max_value:
                    continue
                if next_value not in seen:
                    seen.add(next_value)
                    next_level.add(next_value)
        if not next_level:
            break
        presses += 1
        current_level = next_level
    return seen


def read_input(file):
    with open(file, encoding='utf-8') as f:
        return parse_buttons(f.read())


def part_1(file):
    # BFS with max depth
    buttons = read_input(file)
    ans = sum(reachable_values(buttons, 3))
    print(f"Part 1: {ans}")


def part_2(file):
    # BFS with have a maximum of 10000 states
    buttons = read_input(file)
    ans = sum(reachable_values(buttons, max_value=9999))
    print(f"Part 2: {ans}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
