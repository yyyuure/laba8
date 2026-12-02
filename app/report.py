from __future__ import annotations

from models import AggregateSummary


def format_report(summary: AggregateSummary, rejected: list[str]) -> str:
    lines = [
        f"Принято замеров: {summary['count']}",
        f"Суммарный дебит: {summary['total_debit']:.1f} м3/сут",
        f"Средняя обводнённость: {summary['avg_water']:.2f} %",
    ]
    if rejected:
        codes = ", ".join(rejected)
        lines.append(f"Отклонено записей: {len(rejected)} ({codes})")
    return "\n".join(lines)


def print_report(summary: AggregateSummary, rejected: list[str]) -> None:
    """Печатает готовый текст отчёта."""
    print(format_report(summary, rejected))
