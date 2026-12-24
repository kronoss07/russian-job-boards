"""Сравнение каналов в рамках одной вакансии за одинаковый период."""
import csv
import sys
from decimal import Decimal, InvalidOperation


def compare(row):
    cost = Decimal(row['cost_rub'])
    total, suitable, started = (int(row[k]) for k in ('unique', 'qualified', 'started'))
    if not cost.is_finite() or cost < 0 or not total >= suitable >= started >= 0:
        raise ValueError('Проверьте расходы и последовательность этапов')
    return [f'{cost / n:.2f} ₽' if n else '—' for n in (suitable, started)]


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('python3 compare.py example.csv')
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as source:
        print('Канал | За подходящего кандидата | За выход')
        for i, row in enumerate(csv.DictReader(source), 2):
            try:
                print(row['channel'], *compare(row), sep=' | ')
            except (InvalidOperation, ValueError, KeyError, TypeError):
                sys.exit(f'Строка {i}. Проверьте столбцы и числовые значения.')
