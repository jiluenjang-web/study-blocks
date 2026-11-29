#!/usr/bin/env python3
"""Split a study session into focus blocks with breaks between them."""

import argparse


def positive_minutes(value):
    try:
        minutes = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("請輸入正整數分鐘數") from None
    if minutes <= 0:
        raise argparse.ArgumentTypeError("請輸入正整數分鐘數")
    return minutes


def study_blocks(total, focus, rest):
    elapsed = 0
    while elapsed < total:
        end = min(elapsed + focus, total)
        if total - end <= rest:
            end = total
        yield "讀書", elapsed, end
        elapsed = end
        if elapsed < total:
            yield "休息", elapsed, elapsed + rest
            elapsed += rest


def main():
    parser = argparse.ArgumentParser(description="把可用時間拆成讀書和休息時段")
    parser.add_argument("total", type=positive_minutes, help="可用總分鐘數")
    parser.add_argument("--focus", type=positive_minutes, default=25, help="每段讀書分鐘數，預設 25")
    parser.add_argument("--break", dest="rest", type=positive_minutes, default=5, help="休息分鐘數，預設 5")
    arguments = parser.parse_args()
    for label, start, end in study_blocks(arguments.total, arguments.focus, arguments.rest):
        print(f"第 {start:>3}–{end:<3} 分鐘  {label} {end - start} 分鐘")


if __name__ == "__main__":
    main()
