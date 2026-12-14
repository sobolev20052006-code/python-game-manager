games = ["Dota 2", "CS2", "Minecraft"]

while True:
    print("1. Показать игры")
    print("2. Добавить игру")
    print("3. Удалить игру")
    print("4. Выйти")
    
    choice = input("Выберите действие: ")
    
    if choice == "1":
        print("Ваши игры:")
        for game in games:
            print(game)
            
    elif choice == "2":
        new_game = input("Введите название игры: ")
        games.append(new_game)
        print("Игра добавлена!")
        
    elif choice == "3":
        del_game = input("Введите название игры для удаления: ")
        if del_game in games:
            games.remove(del_game)
            print("Игра удалена!")
        else:
            print("Такой игры нет в списке.")
            
    elif choice == "4":
        print("Выход из программы.")
        break
        
    else:
        print("Неизвестная команда, введите число от 1 до 4.")
