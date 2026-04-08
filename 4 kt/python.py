class User:
    count = 0

    def __init__(self, name, login, password, score):
        self.name = name #записываю знач внутри объекта 
        self.login = login
        self.password = password
        self.score = score
        type(self).count += 1
        #это класс текущего обЪекта (можно юзать для доступа к атрибутам класса, например для счетчика количества объектов)
#Геттер — это когда ты открываешь шкафчик и читаешь значение:
    @property #позволяет обращаться к методу как к атрибуту.decorator
    def name(self):
        return self._name
   #Когда кто-то попросит name, берем текущий объект self и возвр его _name
#Сеттер — это когда ты кладешь туда новое значение:
    @name.setter
    def name(self, value):
        object.__setattr__(self, "_name", value)

    @property
    def login(self):
        return self._login

    @login.setter
    def login(self, value):
        if "_login" in self.__dict__:  #проверяем, есть ли уже атрибут _login в словаре атрибутов объекта
            print("Невозможно изменить логин!")
        else:
            object.__setattr__(self, "_login", value)

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, value):
        object.__setattr__(self, "_password", value)

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, value):
        object.__setattr__(self, "_score", value)

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}")

    def __lt__(self, other): #lt = less than = меньше
        return self.score < other.score #метод для сравнения объектов по их атрибуту score. 
    #Он возвращает True, если score текущего объекта меньше, чем score другого объекта, и False в противном случае.

    def __gt__(self, other):#gt = greater than = больше
        return self.score > other.score

    def __eq__(self, other): #eq = equal = равно
        return self.score == other.score

    def __getattr__(self, item):#Этот метод вызывается, когда атрибут не найден обычным способом. 
                                 #Он принимает имя атрибута в виде строки и может вернуть значение 
                                 # или вызвать исключение AttributeError.
        return f"Неизвестное свойство {item}"

    def __setattr__(self, key, value):
        allowed = {
            "name", "login", "password", "score",
            "_name", "_login", "_password", "_score"
        }

        if key in allowed:#проверяем, входит ли имя атрибута в множество разрешенных атрибутов.
            if key == "name":   #Если имя атрибута - "name", то вызываем сеттер для name, передавая ему значение.
                type(self).name.fset(self, value)#type(self) - это класс текущего объекта, а name.fset - это сеттер для атрибута name.
            elif key == "login":                 #fget — получить значение
                                                 #fset — установить значение
                type(self).login.fset(self, value)
            elif key == "password":
                type(self).password.fset(self, value)
            elif key == "score":
                type(self).score.fset(self, value)
            else:
                object.__setattr__(self, key, value)
        else:
            print(f"Неизвестное свойство {key}")


class SuperUser(User):#класс SuperUser наследует от класса User, что означает, что он имеет все атрибуты и методы класса User, а также может добавлять свои собственные атрибуты и методы.
    count = 0

    def __init__(self, name, login, password, role, score):#метод __init__ класса SuperUser принимает дополнительные аргументы role и score, помимо тех, что принимает класс User.
        super().__init__(name, login, password, score)#внутри метода __init__ класса SuperUser вызывается метод __init__ класса User с помощью функции super(), передавая ему аргументы name, login, password и score. Это позволяет инициализировать атрибуты, определенные в классе User, для объекта класса SuperUser.
        self.role = role #затем устанавливает значение атрибута role для объекта класса SuperUser. Атрибут role является специфичным для класса SuperUser и не определен в классе User.

    @property
    def role(self):#Создаю свойство role для чтения
        return self._role #Возвращаю внутреннее значение _role 

    @role.setter
    def role(self, value): #Создаю свойство role для записи
        object.__setattr__(self, "_role", value) #устанавливает значение атрибута _role для объекта класса SuperUser. Атрибут _role является внутренним атрибутом, который используется для хранения значения роли супер-пользователя.

    def __setattr__(self, key, value):
        if key in {"role", "_role"}:
            if key == "role":
                type(self).role.fset(self, value)
            else:
                object.__setattr__(self, key, value)
        else:
            super().__setattr__(key, value)


# Проверка из задания
user1 = User('Paul McCartney', 'paul', '1234', 3)
user2 = User('George Harrison', 'george', '5678', 2)
user3 = User('Richard Starkey', 'ringo', '8523', 3)
admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

user1.show_info()
admin.show_info()

users = User.count
admins = SuperUser.count

print(f'Всего обычных пользователей: {users}')
print(f'Всего супер-пользователей: {admins}')

print(user1 < user2)
print(admin > user3)
print(user1 == user3)

user3.name = 'Ringo Starr'
user1.password = 'PassW0rd'

print(user3.name)
print(user2.password)
print(user2.login)

user2.login = 'geo'

print(user1.grade)
admin.grade = 10