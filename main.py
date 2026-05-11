from datetime import datetime

from application.db.people import get_employees
from application.salary import calculate_salary


def print_current_date():
    """Print the current date."""
    current_date = datetime.now().strftime('%Y-%m-%d')
    print(f'Current date: {current_date}')


if __name__ == '__main__':
    print_current_date()
    calculate_salary()
    get_employees()
