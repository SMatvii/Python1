import subprocess
import sys
import os

def run_program(script_name, description):
    print(f"\n{'='*60}")
    print(f"🚀 ЗАПУСК: {description}")
    print(f"📁 Файл: {script_name}")
    print(f"{'='*60}")
    
    choice = input(f"Запустити {description}? (y/n): ").lower().strip()
    
    if choice in ['y', 'yes', 'так', 'д']:
        try:
            python_exe = "E:/Python1/.venv/Scripts/python.exe"
            script_path = os.path.join("e:\\Python1", script_name)
            
            print(f"\n▶️ Запускаю {script_name}...")
            print("-" * 60)
            
            result = subprocess.run([python_exe, script_path], 
                                  capture_output=False, 
                                  text=True)
            
            print("-" * 60)
            print(f"✅ Програма {script_name} завершена")
            
        except Exception as e:
            print(f"❌ Помилка при запуску {script_name}: {e}")
    else:
        print(f"⏭️ Пропускаю {description}")

def show_program_info():
    print("📚 ОПИС ПРОГРАМ:")
    print("-" * 60)
    
    programs = [
        {
            "name": "calendar_planner.py",
            "title": "📅 Календарний планувальник",
            "description": [
                "• Додавання подій до календаря",
                "• Перегляд всіх запланованих подій",
                "• Видалення подій",
                "• Пошук подій за датою",
                "• Валідація формату дати"
            ]
        },
        {
            "name": "message_encoder.py", 
            "title": "🔐 Шифрувальник повідомлень",
            "description": [
                "• Шифрування тексту шифром Цезаря",
                "• Дешифрування зашифрованих повідомлень",
                "• Демонстрація процесу шифрування/дешифрування",
                "• Підтримка українських і англійських літер",
                "• Збереження розділових знаків і пробілів"
            ]
        },
        {
            "name": "flight_simulator.py",
            "title": "✈️ Симулятор польоту літака", 
            "description": [
                "• Планування польотів з розрахунком відстані",
                "• Розрахунок тривалості польоту",
                "• Аналіз прибутковості маршрутів",
                "• Детальна фінансова звітність",
                "• База даних популярних напрямків",
                "• Аналіз рентабельності різних маршрутів"
            ]
        }
    ]
    
    for program in programs:
        print(f"\n{program['title']}")
        print(f"📄 Файл: {program['name']}")
        print("🔧 Функції:")
        for feature in program['description']:
            print(f"   {feature}")
        print()

def main():
    print("🎯 ДЕМОНСТРАЦІЯ ПРОГРАМ PYTHON")
    print("=" * 60)
    print("Цей скрипт дозволяє запустити будь-яку з трьох створених програм")
    
    while True:
        print(f"\n{'='*60}")
        print("ГОЛОВНЕ МЕНЮ:")
        print("1. Показати опис всіх програм")
        print("2. Запустити календарний планувальник")
        print("3. Запустити шифрувальник повідомлень") 
        print("4. Запустити симулятор польоту")
        print("5. Запустити всі програми по черзі")
        print("6. Вийти")
        print("=" * 60)
        
        choice = input("Виберіть опцію (1-6): ").strip()
        
        if choice == "1":
            show_program_info()
            
        elif choice == "2":
            run_program("calendar_planner.py", "📅 Календарний планувальник")
            
        elif choice == "3":
            run_program("message_encoder.py", "🔐 Шифрувальник повідомлень")
            
        elif choice == "4":
            run_program("flight_simulator.py", "✈️ Симулятор польоту літака")
            
        elif choice == "5":
            print("\n🚀 ЗАПУСК ВСІХ ПРОГРАМ ПО ЧЕРЗІ")
            programs = [
                ("calendar_planner.py", "📅 Календарний планувальник"),
                ("message_encoder.py", "🔐 Шифрувальник повідомлень"),
                ("flight_simulator.py", "✈️ Симулятор польоту літака")
            ]
            
            for script, desc in programs:
                run_program(script, desc)
                input("\n⏸️ Натисніть Enter для продовження...")
                
        elif choice == "6":
            print("\n👋 До побачення!")
            print("📝 Створені файли:")
            print("   • calendar_planner.py - Календарний планувальник")
            print("   • message_encoder.py - Шифрувальник повідомлень")
            print("   • flight_simulator.py - Симулятор польоту")
            print("   • text_analyzer.py - Аналізатор тексту")
            print("   • text_analyzer_demo.py - Демо аналізатора тексту")
            break
            
        else:
            print("❌ Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    main()
