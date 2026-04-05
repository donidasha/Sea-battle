import random
class Field:
    def __init__(self, size, ships):
        self.size = size
        self.ships_alive = ships
        self.grid =[]
        for i in range(size):
            self.grid.append([None]*self.size)
            
    # Метод для отображения поля
    def display(self, show_ships=False):
        letter_string = "    A B C D E F G H I J"
        print(letter_string)
        counter = 1
        for row in self.grid:
            display_row = ""
            for cell in row:
                if cell == "S" and show_ships:
                    display_row += "■ "
                elif cell == "X":
                    display_row += "X "
                else:
                    display_row += "O "
                    
                
            print(f"{counter:2d}  {display_row}")
            counter += 1
            
class BattleshipGame:
    def __init__(self):
        self.size = 10
        self.ships = 15
        
        # создаём поля для игрока и компьютера
        self.player_field = Field(self.size, self.ships)
        self.computer_field = Field(self.size, self.ships)

    # Метод для случайного размещения кораблей
    def place_ships_randomly(self, field, num_ships):
        for _ in range(num_ships):
            placed = False #обозначить, что корабль ещё не размещён
            while not placed:
                coords = (random.randint(0, self.size - 1), random.randint(0, self.size - 1))
                if self.is_valid_ship_placement(field, coords):# Проверка, можно ли разместить корабль в этих координатах
                    field.grid[coords[0]][coords[1]] = "S"
                    placed = True

    # Метод для проверки расстановки кораблей
    def is_valid_ship_placement(self, field, coords, ship_length=1, ):
        x, y = coords

        # Проверка на наличие соседних клеток по горизонтали и вертикали
        for i in range(ship_length + 2):# Проверяем клетки вокруг, чтобы избежать размещения рядом с другими кораблями
            for j in range(-1, 2):
                for k in range(-1, 2):
                    new_x, new_y = x + j, y + k
                    if 0 <= new_x < self.size and 0 <= new_y < self.size and field.grid[new_x][new_y] == "S":
                        return False # Если рядом есть другой корабль

        return True # Если рядом нет других кораблей

    # Метод для запуска игры
    def play(self):
        # расставляем корабли 
        self.place_ships_randomly(self.computer_field, self.ships)
        self.place_ships_randomly(self.player_field, self.ships)
        
        while True:
            print("Расстановка кораблей компьютера:")
            self.computer_field.display(False)
            
            print("Ваша расстановка кораблей:")
            self.player_field.display(True)
            
            self.player_turn()
            input("Нажмите Enter, чтобы продолжить...")  # Ждём перед ходом компьютера
            
            self.computer_turn()
            input("Нажмите Enter, чтобы продолжить...")
            if self.computer_field.ships_alive == 0:
                print("Вы победили! Все корабли компьютера потопленны!")
                break
         
            
    # Метод для хода игрока
    def player_turn(self):
        x = input("Введите координаты выстрела (A - J): ")
        y = int(input("Введите координаты выстрела (1 - 10): "))
        
        
        x = "ABCDEFGHIJ".index(x.upper())
        y -= 1
        
        if self.computer_field.grid[y][x] == "S":
            print("Вы попали!")
            self.computer_field.grid[y][x] = "X"
            self.computer_field.ships_alive -= 1
        else:
            print("Промах!")
        # input("Нажмите Enter, чтобы продолжить...")
            
    # Метод для хода компьютера
    def computer_turn(self):
        while True:
            # Генерируем случайные координаты выстрела
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)

                # Проверяем, что клетка ещё не была обстреляна
            if self.player_field.grid[y][x] in ["X", "O"]:
                continue  # Пропускаем ход, если уже стреляли в эту клетку

                # Если в клетке корабль, обстрел успешен
            if self.player_field.grid[y][x] == "S":
                print("Компьютер попал!")
                self.player_field.grid[y][x] = "X"  # Отмечаем попадание
                self.player_field.ships_alive -= 1  # Уменьшаем количество целых кораблей
            else:
                print("Компьютер промахнулся!")
                self.player_field.grid[y][x] = "O"  # Отмечаем промах
            break  # Прерываем цикл после успешного выстрела или промаха
                    
    
    
        
        
        
        
        
        
        
        
if __name__ == "__main__":
    game = BattleshipGame()
    game.play()
    
    