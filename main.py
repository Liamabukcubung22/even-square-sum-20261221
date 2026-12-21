"""Sum of the squares of the even integers on one line.

Reads the single ``<id>.in`` file in the input directory (``/input`` on
the grader, ``MAKEFUN_INPUT_DIR`` locally) and writes the exact sum,
followed by a line feed, to ``<id>.out`` in the output directory
(``/output``, or ``MAKEFUN_OUTPUT_DIR``).

Parity is read from each token's last digit, so odd tokens are never
parsed at all -- that matters when an odd token has 1,000 digits.
Even tokens are parsed with Python's exact big integers, squared, and
summed; 0 and negative evens count, odds are ignored, and a line with
no even integer answers 0.
"""

import os


def solve(data):
    """Exact sum of squares of the even integers in ``data`` (bytes).

    A digit byte's own parity is the digit's parity (``ord("0")`` is
    even), so ``token[-1] & 1`` is the token's parity -- sign included,
    since the last byte is always a digit.
    """
    total = 0
    for token in data.split():
        if not token[-1] & 1:
            value = int(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            answer = solve(handle.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(b"%d\n" % answer)


if __name__ == "__main__":
    main()
