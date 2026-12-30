"""Generic classification metrics on invented examples, not the PE predictor."""
from dataclasses import dataclass

@dataclass(frozen=True)
class BinaryMetrics:
    tp: int
    fp: int
    tn: int
    fn: int

    @staticmethod
    def ratio(n: int, d: int) -> float | None:
        return n / d if d else None

    @property
    def precision(self) -> float | None:
        return self.ratio(self.tp, self.tp + self.fp)

    @property
    def recall(self) -> float | None:
        return self.ratio(self.tp, self.tp + self.fn)

    @property
    def f1(self) -> float | None:
        return self.ratio(2 * self.tp, 2 * self.tp + self.fp + self.fn)

def evaluate(actual: list[int], predicted: list[int]) -> BinaryMetrics:
    if not actual or len(actual) != len(predicted):
        raise ValueError("Provide matching, non-empty label lists")
    if any(type(v) is not int or v not in (0,1) for v in actual + predicted):
        raise ValueError("Labels must be integers 0 or 1")
    pairs = list(zip(actual, predicted))
    return BinaryMetrics(
        pairs.count((1,1)), pairs.count((0,1)),
        pairs.count((0,0)), pairs.count((1,0)),
    )

if __name__ == "__main__":
    # Invented labels, unrelated to the original model or source dataset.
    m = evaluate([1,0,1,0,1,0,0,1], [1,1,1,0,0,0,0,1])
    print("Synthetic illustration only:", m)
    for name in ("precision", "recall", "f1"):
        value = getattr(m, name)
        print(f"{name}: {value:.1%}" if value is not None else f"{name}: undefined")
