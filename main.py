from application.db.people import get_employees
from application.salary import calculate_salary
import datetime as dt
from cryptmoji import encrypt as ec


if __name__ == '__main__':
    print(dt.datetime.today())
    calculate_salary()
    print('------------------------')
    print(dt.datetime.today())
    get_employees()
    print('------------------------')
    print(dt.datetime.today())
    print(ec('Good program', key='day'))


