#!/usr/bin/env python3
"""한국 로또(6/45) 번호 생성기."""

from __future__ import annotations

import argparse
import random
from typing import List


def generate_lotto_numbers(count: int = 1) -> List[List[int]]:
    """로또 번호 세트를 count개 생성한다.

    각 세트는 1~45 사이 중복 없는 6개 번호로 구성된다.
    """
    if count < 1:
        raise ValueError("count는 1 이상이어야 합니다.")

    tickets: List[List[int]] = []
    for _ in range(count):
        ticket = sorted(random.sample(range(1, 46), 6))
        tickets.append(ticket)
    return tickets


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="로또(6/45) 번호 생성기")
    parser.add_argument(
        "-n",
        "--count",
        type=int,
        default=1,
        help="생성할 번호 세트 개수 (기본값: 1)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="재현 가능한 결과를 위한 랜덤 시드",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    tickets = generate_lotto_numbers(args.count)
    for idx, ticket in enumerate(tickets, start=1):
        formatted = " ".join(f"{num:02d}" for num in ticket)
        print(f"{idx}세트: {formatted}")


if __name__ == "__main__":
    main()
