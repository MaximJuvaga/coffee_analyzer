import pytest
import csv
import tempfile
from pathlib import Path
from main import load_csv_files, calculate_median_coffee_report


def test_load_csv_files():
    """Тест загрузки CSV файлов."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write("student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n")
        f.write("Иван,2024-06-01,300,7,5,норм,Математика\n")
        f.write("Мария,2024-06-01,200,8,4,отл,Математика\n")
        temp_file = f.name
    
    try:
        data = load_csv_files([temp_file])
        
        assert len(data) == 2
        assert data[0]['student'] == 'Иван'
        assert data[1]['student'] == 'Мария'
        assert float(data[0]['coffee_spent']) == 300
    finally:
        Path(temp_file).unlink()


def test_calculate_median_coffee_report():
    """Тест расчета медианы кофе."""
    data = [
        {'student': 'Иван', 'coffee_spent': '300'},
        {'student': 'Иван', 'coffee_spent': '400'},
        {'student': 'Иван', 'coffee_spent': '500'},
        {'student': 'Мария', 'coffee_spent': '200'},
        {'student': 'Мария', 'coffee_spent': '250'},
    ]
    
    report = calculate_median_coffee_report(data)
    assert len(report) == 2
    ivan = next(r for r in report if r[0] == 'Иван')
    maria = next(r for r in report if r[0] == 'Мария')
    assert ivan[1] == 400
    assert maria[1] == 225
    assert report[0][0] == 'Иван'


def test_empty_data():
    """Тест с пустыми данными."""
    report = calculate_median_coffee_report([])
    assert len(report) == 0


def test_single_student():
    """Тест одного студента."""
    data = [
        {'student': 'Алексей', 'coffee_spent': '500'},
        {'student': 'Алексей', 'coffee_spent': '600'},
        {'student': 'Алексей', 'coffee_spent': '550'},
    ] 
    report = calculate_median_coffee_report(data)
    assert len(report) == 1
    assert report[0][0] == 'Алексей'
    assert report[0][1] == 550