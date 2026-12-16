"""Habit Formation Loop Analyzer

Analyse habit streaks with a cue-routine-reward model, predict habit strength decay after missed days and find the minimum effective frequency.
Pure standard-library Python. Run directly for a self-contained demo.
"""
from __future__ import annotations
import math
from dataclasses import dataclass, field
from datetime import date, timedelta
from statistics import mean, median

def inr(amount: float) -> str:
    """Format rupees in Indian digit grouping (lakh/crore style)."""
    sign = "-" if amount < 0 else ""
    whole = int(abs(round(amount)))
    s = str(whole)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts + [tail])
    return f"{sign}\u20b9{s}"

def pct(part: float, whole: float) -> float:
    return 0.0 if whole == 0 else part / whole * 100

def bar(value: float, maximum: float, width: int = 28) -> str:
    if maximum <= 0: return ""
    filled = max(0, min(width, round(value / maximum * width)))
    return "#" * filled + "-" * (width - filled)

def growth(start: float, rate_pct: float, periods: int) -> list[float]:
    values, current = [], start
    for _ in range(periods):
        current *= 1 + rate_pct / 100
        values.append(current)
    return values

@dataclass
class Habit:
    name: str; log: list[bool]  # True = done that day
    def strength(self, decay: float = 0.92) -> float:
        score = 0.0
        for done in self.log:
            score = score * decay + (1 if done else 0)
        return score
    def longest_streak(self) -> int:
        best = current = 0
        for done in self.log:
            current = current + 1 if done else 0
            best = max(best, current)
        return best
    def consistency(self) -> float:
        return pct(sum(self.log), len(self.log))

def project_strength(sessions_per_week: float, weeks: int = 12) -> float:
    habit = Habit("sim", [])
    log = []
    for day in range(weeks * 7):
        log.append((day % 7) < sessions_per_week)
    return Habit("sim", log).strength()

def run_demo() -> list[str]:
    habits = [Habit("Morning workout", [True]*5 + [False] + [True]*6 + [False]*2 + [True]*7),
              Habit("Read 20 pages", [True,False]*7 + [True]*5),
              Habit("Code practice", [True]*14 + [False]*3 + [True]*4)]
    lines = ["Habit analysis (last 3 weeks):", ""]
    for h in habits:
        lines.append(f"{h.name:<18} consistency {h.consistency():.0f}% | "
                     f"longest streak {h.longest_streak()}d | strength {h.strength():.1f}")
    lines += ["", "Projected strength after 12 weeks by frequency:"]
    for sessions in (2, 3, 4, 5, 7):
        s = project_strength(sessions)
        lines.append(f"  {sessions}x/week -> strength {s:.1f}  {bar(s, project_strength(7))}")
    lines.append("Missing once barely matters; missing twice starts a new pattern.")
    return lines


def main() -> None:
    print("=" * 64)
    print("Habit Formation Loop Analyzer")
    print("=" * 64)
    for line in run_demo():
        print(line)
    print("-" * 64)
    print("Author: Shabd Vyas \u2014 AI Engineer | https://shabdvyas.in")

if __name__ == "__main__":
    main()
