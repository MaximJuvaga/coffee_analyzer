#!/usr/bin/env python3
"""
Скрипт для анализа потребления кофе студентами.

Примеры использования:
    python main.py --files data/math.csv data/physics.csv --report median_coffee
    python main.py -f data/*.csv -r median_coffee --output report.txt
"""

import argparse
import csv
import sys
from pathlib import Path
from collections import defaultdict
from statistics import median


def parse_args():
    """Разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description='Анализ потребления кофе студентами',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры:
    python main.py --files math.csv physics.csv --report median_coffee
    python main.py -f *.csv -r median_coffee --output result.txt
        """
    )
    
    parser.add_argument(
        '--files', '-f',
        nargs='+',
        required=True,
        help='Пути к CSV файлам с данными'
    )
    
    parser.add_argument(
        '--report', '-r',
        required=True,
        help='Название отчета'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Путь к файлу для сохранения отчета '
    )
    
    return parser.parse_args()


def load_csv_files(file_paths):
    """Загрузка данных из нескольких CSV файлов."""
    all_data = []
    
    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            print(f"Warning: Файл не найден: {file_path}", file=sys.stderr)
            continue
            
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_data.append(row)
    
    return all_data


def calculate_median_coffee_report(data):
    """
    Расчет медианы трат на кофе по каждому студенту.
    
    Returns:
        list: Отсортированный список кортежей (student, median_coffee)
    """

    student_coffee = defaultdict(list)
    
    for row in data: 
        student = row['student']
        coffee_spent = float(row['coffee_spent'])
        student_coffee[student].append(coffee_spent)

    report_data = []
    for student, coffee_list in student_coffee.items():
        med = median(coffee_list)
        report_data.append((student, med))

    report_data.sort(key=lambda x: x[1], reverse=True)
    
    return report_data


def format_table(report_data, report_name):
    """Форматирование отчета в виде таблицы."""
    lines = []
    lines.append(f"Отчет: {report_name}")
    lines.append("=" * 60)
    lines.append(f"{'Студент':<30} | {'Медиана кофе (руб)':>20}")
    lines.append("-" * 60)

    for student, med_coffee in report_data: 
        lines.append(f"{student:<30} | {med_coffee:>20.2f}")
    
    lines.append("-" * 60)
    lines.append(f"Всего студентов: {len(report_data)}")
    
    return "\n".join(lines)


def save_report(text, output_path):
    """Сохранение отчета в файл."""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f"✓ Отчет сохранен в файл: {output_path}")


def main():
    """Основная функция."""
    args = parse_args()
    print(f"Загрузка данных из {len(args.files)} файлов...")
    data = load_csv_files(args.files)
    
    if not data:
        print("Error: Не удалось загрузить данные", file=sys.stderr)
        sys.exit(1)
    
    print(f"✓ Загружено {len(data)} записей")
    
    if args.report == 'median_coffee':
        report_data = calculate_median_coffee_report(data)
    else:
        print(f"Error: Неизвестный тип отчета: {args.report}", file=sys.stderr)
        sys.exit(1)

    report_text = format_table(report_data, args.report)
    

    print("\n" + report_text)

    if args.output:
        save_report(report_text, args.output)


if __name__ == '__main__':
    main()