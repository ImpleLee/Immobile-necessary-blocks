from typing import Iterator
from itertools import product

Cell = tuple[int, int]
Shape = frozenset[Cell]
KickTable = list[Cell]  # list of (dx, dy) offsets
  
def move(shape: Shape, diff: Cell) -> Shape:
  return frozenset((x + diff[0], y + diff[1]) for (x, y) in shape)

def minimal_set(iter: Iterator[Shape]) -> set[Shape]:
  result: set[Shape] = set()
  for block in iter:
    if any(block.issuperset(other) for other in result):
      continue
    result = {other for other in result if not other.issuperset(block)}
    result.add(block)
  return result

def find_immobile_spin_blocks(
    shape: Shape,
    shape_rotated: Shape,
    kicks: KickTable,
    up_only: bool = True,
) -> set[Shape]:
  """
  Find the minimal set of blocks needed to make an immobile spin.
  The last kick is considered the successful one, and others are considered failed attempts.
  If `up_only` is True, we only consider the blocks that would prevent the piece from moving up
  (because other directions are definitely blocked to form a line clear).
  If `up_only` is False, we consider all directions.
  """
  def iter_immobile_spin_blocks():
    rotated = move(shape_rotated, kicks[-1])
    empty = shape | rotated
    ALL_MOVES: list[Cell] = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    MOVES: list[Cell] = [(0, 1)] if up_only else ALL_MOVES
    if not all(move(rotated, m) - empty for m in ALL_MOVES):
      return
    blockers = [
      move(rotated, m) - empty
      for m in MOVES
    ] + [
      move(shape_rotated, kick) - empty
      for kick in kicks[:-1]
    ]
    for bs in product(*blockers):
      yield frozenset(bs)
  return minimal_set(iter_immobile_spin_blocks())

