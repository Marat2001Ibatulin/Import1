from application.salary import *
from application.db.people import *
from datetime import *
from cryptmoji import *


if __name__ == '__main__':
    print(datetime.today())
    calculate_salary()
    print('------------------------')
    print(datetime.today())
    get_employees()
    print('------------------------')
    print(datetime.today())
    print(encrypt('Good program', key='day'))