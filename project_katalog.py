
def enter():
    print ("Добро пожаловать в магазин смартфонов 'KemerovoSmart'!")
    print ("1 - Войти")
    print ("2 - Зарегистрироваться")
    choise = input ("Введите действие: ")

    if choise == "2":
        username = input ("Придумайте имя пользователя: ")
        while True:
            password = input ("Придумайте пароль: ")
            if 6 > len(password):
                print ('пароль должен быть больше 6 символов')
                continue
            break
        user_exists = False
    
        try:
            with open ("bd_project.txt", "r") as file:
                for line in file:
                    saved_username, saved_password, _ = line.strip().split(":")
                    if username == saved_username:
                        user_exists = True
                        break
        except FileNotFoundError:
            pass
        if user_exists:
            print ("Ошибка, такой пользователь уже есть!", 'вход в аккаунт...', sep='\n')
        else:
            with open ("bd_project.txt","a") as file:
                file.write (f"{username}:{password}:0 \n")
            print ("Регистрация успешна!", 'ввойдите в аккаунт:', sep='\n')
        choise = '1'

    if choise == "1":
        while True:
            username = input ("Введите имя пользователя: ")
            password = input ("Введите пароль: ")
            user_found = False
            password_correct = False
    
            try:
                with open ("bd_project.txt", "r") as file:
                    for line in file:
                        saved_username, saved_password, money = line.strip().split(":")
                        if username == saved_username:
                            user_found = True
                            if password == saved_password:
                                password_correct = True
                                global cash, name, parol
                                name = username
                                parol = password
                                cash = int(money)

                                break 
        
            except FileNotFoundError:
                print ("Файл пользователей не найден! ")
                break
            if not user_found:
                print ("Ошибка! Такого пользователя не существует! ")
            elif not password_correct:
                print ("Ошибка! Неверный пароль! ")
            else:
                print ("Вход выполнен успешно! ")
                break

    else:
        print ("Неверное действие! Ошибка!")


commands = ['для просмотра товаров введите "Товары"',
    'для просмотра корзины введите "корзина"',
    'чтобы добавить товар в корзину введите "добавить в корзину (номер товара)"', 
    'для удаления определёного товара введите "убрать товар (номер товара)"' ,
    'для удаления всей корзины введите "очистить корзину"' ,
    'для покупки определёного товара введите "купить (номер товара)"' ,
    'для покупки всей корзины введите "купить всю корзину"' ,
    'для ввывода ваших сбережений напишите "счёт"',
    'для пополнения счёт(ваша карта автоматически привязына) введите "изменить счёт на (число рублей, что вы хотите добавить)"'
    'для повторения команд введите "commands"',
    'для выхода введите "выход"']
class Catalog:
    def __init__(self, money: int):
        with open('katalog_project.txt') as file, open('bd_project.txt') as users:
            self.money = money
            self.basket = []
            self.mobile = [i.strip() for i in file.readlines()]
            self.users = [i.strip() for i in users.readlines()]
    def add_to_basket(self, number:int):
        if int(self.mobile[number-1].split('. ')[1].split(', ')[2]) <= 0:
            print('товар закончился')
        else:
            object = self.mobile[number-1].split('. ')[1]
            kol = int(object.split(', ')[2])-1
            for i in range(len(self.mobile)):
                n = self.mobile[i].split('. ')[1].split(', ')
                if object.split(', ')[0] == n[0]:
                    self.mobile[i] = f'{i+1}. ' + object.split(', ')[0] + ', ' + object.split(', ')[1] + ', ' + str(kol)
            with open('katalog_project.txt', 'w') as file:
                print(*self.mobile, sep = '\n', file=file)
            object = self.mobile[number-1].split('. ')[1]
            self.basket.append(object)
            print(f'{object.split(', ')[0]} успешно добавлен')
    def del_from_basket(self, number:int):
        object = self.mobile[number-1].split('. ')[1]
        if object not in self.basket:
            print('товара нет в корзине')
        else:
            kol = int(object.split(', ')[2])+1
            for i in range(len(self.mobile)):
                n = self.mobile[i].split('. ')[1].split(', ')
                if object.split(', ')[0] == n[0]:
                    self.mobile[i] = f'{i+1}. ' + object.split(', ')[0] + ', ' + object.split(', ')[1] + ', ' + str(kol)
            with open('katalog_project.txt', 'w') as file:
                print(*self.mobile, sep = '\n', file=file)
            self.basket.remove(object)
            print(f'{object.split(', ')[0]} успешно удалён')
    def del_basket(self):
        for i in range(len(self.basket)):
            for n in range(len(self.mobile)):
                if self.basket[i] == self.mobile[n].split('. ')[1]:
                    self.mobile[n] = f'{n+1}. ' + self.basket[i].split(', ')[0] + ', ' + self.basket[i].split(', ')[1] + ', ' + str(int(self.basket[i].split(', ')[2])+1)
                    break
        with open('katalog_project.txt', 'w') as file:
            print(*self.mobile, sep = '\n', file=file)
        self.basket = []
        print('корзина полностью очищена')
    def print_basket(self):
        if self.basket == []:
            print('в корзине пусто!')
        else: [print(f'{i+1}) {self.basket[i].split(', ')[0]}, {self.basket[i].split(', ')[1]} рублей') for i in range(len(self.basket))]
    def print_tovari(self):
        print(*self.mobile, sep='\n')
    def buy_tovar(self, number:int):
        if self.money < int(self.mobile[number-1].split(', ')[1]):
            print('недостаточно средств')
        elif int(self.mobile[number-1].split(', ')[2]) <= 0:
            print('товар закончался')
        else:
            object = self.mobile[number-1].split('. ')[1]
            kol = int(object.split(', ')[2])-1
            self.mobile[number-1] = f'{number}. ' + object.split(', ')[0] + ', ' + object.split(', ')[1] + ', ' + str(kol)
            global cash, name, parol
            cash -= int(self.mobile[number-1].split(', ')[1])
            for i in range(len(self.users)):
                n = self.users[i].split(':')
                if name == n[0]:
                    self.users[i] = name + ':' + parol + ':' + str(cash)
            with open('bd_project.txt', 'w') as users, open('katalog_project.txt', 'w') as file:
                print(*self.users, sep = '\n', file=users)
                print(*self.mobile, sep = '\n', file=file)
            self.money -= int(self.mobile[number-1].split(', ')[1])
            print('товар успешно куплен')
    def buy_busket(self):
        sum = 0
        for i in self.basket:
            sum += int(i.split(', ')[1])
        if self.money < sum:
            print('недостаточно средств')
        else:         
            global cash, name, parol
            cash -= sum
            for i in range(len(self.users)):
                n = self.users[i].split(':')
                if name == n[0]:
                    self.users[i] = name + ':' + parol + ':' + str(cash)
            with open('bd_project.txt', 'w') as users:
                print(*self.users, sep = '\n', file=users)
            self.money -= sum
            self.basket = []
            print('корзина успешно куплена')
    def print_money(self):
        global cash
        print(f'ваш счёт: {cash}')
    def change_money(self, number):
        global cash, name, parol
        cash += number
        for i in range(len(self.users)):
            n = self.users[i].split(':')
            if name == n[0]:
                self.users[i] = name + ':' + parol + ':' + str(cash)
                break
        with open('bd_project.txt', 'w') as users:
            print(*self.users, sep = '\n', file=users)
        self.money += number
        print(f'новый счёт: {cash}')
#----------------------------------------------------------------------#

cash = 0
name = ''
parol = ''
enter()
print(*commands, sep='\n')
catalog = Catalog(cash)
command = ' '
while command.lower() != 'выход':
    try:
        command = input('ваша команда: ')
        if command.lower() == 'товары':
            catalog.print_tovari()
        elif command.lower() == 'корзина':
            catalog.print_basket()
        elif command.lower().split()[0:3] == ['добавить', 'в', 'корзину']:
            if len(command.split()) != 4:
                print('команда введена неправильно')
            else:
                catalog.add_to_basket(int(command.split()[3]))
        elif command.lower().split()[0:2] == ['убрать', 'товар']:
            if len(command.split()) != 3:
                print('команда введена неправильно')
            else:
                catalog.del_from_basket(int(command.split()[2]))
        elif command.lower() == 'очистить корзину':
            catalog.del_basket()
        elif command.lower() == 'commands':
            print(*commands, sep='\n')
        elif command.lower().split()[0] == 'купить' and len(command.lower().split()) == 2:
            num = int(command.split()[1])
            catalog.buy_tovar(num)
        elif command.lower() == 'купить всю корзину':
            catalog.buy_busket()
        elif command.lower() == 'счёт':
            catalog.print_money()
        elif command.lower().split()[0:3] == ['изменить', 'счёт', 'на']:
            num = int(command.lower().split()[3])
            catalog.change_money(num)
    except Exception as e:
        print('Ошибка: ', e)

print('до скорых встреч!')

        

        
        



