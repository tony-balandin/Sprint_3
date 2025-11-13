import datetime


class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {
            'чипсы': 50,
            'кола': 100,
            'печенье': 45,
            'молоко': 55,
            'кефир': 70
        }
        self.__tax_rate = {
            'чипсы': 20,
            'кола': 20,
            'печенье': 20,
            'молоко': 10,
            'кефир': 10
        }

    # 1. Геттеры для приватных атрибутов

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    # 2. Добавить товар в чек
    def add_item_to_cheque(self, name):
        
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')

        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')

        self.__name_items.append(name)
        self.__number_items += 1

    # 3. Удалить товар из чека
    def delete_item_from_check(self, name):
 
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')

        self.__name_items.remove(name)
        self.__number_items -= 1

    # 4. Посчитать общую стоимость товаров
    def check_amount(self):
        total = []

        for item in self.__name_items:
            price = self.__item_price[item]
            total.append(price)

        amount = sum(total)

        if self.__number_items > 10:
            amount = amount * 0.9

        return amount

    # 5. НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)

        for item in twenty_percent_tax:
            price = self.__item_price[item]
            total.append(price)

        amount = sum(total)

        if self.__number_items > 10:
            amount = amount * 0.9

        tax = amount * 0.2
        return tax

    # 6. НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)

        for item in ten_percent_tax:
            price = self.__item_price[item]
            total.append(price)

        amount = sum(total)

        if self.__number_items > 10:
            amount = amount * 0.9

        tax = amount * 0.1
        return tax

    # 7. Общая сумма налогов
    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()

    # 8. Статический метод для номера телефона
    @staticmethod
    def get_telephone_number(telephone_number):

        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')


        phone_str = str(telephone_number)

        if len(phone_str) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')

        return f'+7{phone_str}'