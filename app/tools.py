import math
from statistics import fmean, median

def summarize_numbers(values: list[float]) -> dict:
    if not 1 <= len(values) <= 1000 or any(not math.isfinite(v) or abs(v) > 1e100 for v in values):
        raise ValueError("Provide 1 to 1000 finite numbers of bounded magnitude")
    return {"count": len(values), "sum": math.fsum(values), "mean": fmean(values), "median": median(values), "min": min(values), "max": max(values)}
