calendar = {}

print("=== КАЛЕНДАРНИЙ ПЛАНУВАЛЬНИК ===")
print("Ласкаво просимо до вашого особистого календаря!")
print()

while True:
    print("-" * 40)
    print("МЕНЮ:")
    print("1. Переглянути календар")
    print("2. Додати подію")
    print("3. Видалити подію")
    print("4. Показати події на конкретну дату")
    print("5. Вийти")
    print("-" * 40)
    
    choice = input("Виберіть опцію (1/2/3/4/5): ").strip()

    if choice == "1":
        if calendar:
            print("\n📅 ВАШ КАЛЕНДАР:")
            print("=" * 50)
            for date in sorted(calendar.keys()):
                events = calendar[date]
                if events:
                    print(f"📆 {date}:")
                    for i, event in enumerate(events, 1):
                        print(f"   {i}. {event}")
                    print()
            print("=" * 50)
        else:
            print("\n📭 Календар порожній. Додайте свою першу подію!")

    elif choice == "2":
        print("\n➕ ДОДАВАННЯ НОВОЇ ПОДІЇ")
        date = input("Введіть дату події (у форматі дд.мм.рррр): ").strip()
        
        if len(date) == 10 and date[2] == '.' and date[5] == '.':
            event = input("Введіть назву події: ").strip()
            
            if event:
                if date in calendar:
                    calendar[date].append(event)
                else:
                    calendar[date] = [event]
                
                print(f"✅ Подію '{event}' додано до календаря на {date}")
            else:
                print("❌ Назва події не може бути порожньою!")
        else:
            print("❌ Неправильний формат дати! Використовуйте дд.мм.рррр")

    elif choice == "3":
        print("\n🗑️ ВИДАЛЕННЯ ПОДІЇ")
        date = input("Введіть дату події (у форматі дд.мм.рррр): ").strip()

        if date in calendar and calendar[date]:
            print(f"\nПодії на {date}:")
            for i, event in enumerate(calendar[date], 1):
                print(f"{i}. {event}")
            
            try:
                event_num = int(input("\nВведіть номер події для видалення: ")) - 1
                if 0 <= event_num < len(calendar[date]):
                    removed_event = calendar[date].pop(event_num)
                    print(f"✅ Подію '{removed_event}' видалено з календаря")

                    if not calendar[date]:
                        del calendar[date]
                else:
                    print("❌ Неправильний номер події!")
            except ValueError:
                print("❌ Введіть правильний номер!")
        else:
            print("❌ Події на цю дату не знайдено")

    elif choice == "4":
        print("\n🔍 ПОШУК ПОДІЙ")
        date = input("Введіть дату (у форматі дд.мм.рррр): ").strip()
        
        if date in calendar and calendar[date]:
            print(f"\n📆 Події на {date}:")
            for i, event in enumerate(calendar[date], 1):
                print(f"   {i}. {event}")
        else:
            print(f"📭 На дату {date} подій не знайдено")

    elif choice == "5":
        print("\n👋 До побачення! Гарного дня!")
        break

    else:
        print("❌ Невірний вибір. Спробуйте ще раз.")
