
import random

def calculate_distance(destination):
    distances = {
        "київ": 0,
        "львів": 540,
        "одеса": 440,
        "харків": 480,
        "дніпро": 480,
        "варшава": 690,
        "берлін": 1200,
        "париж": 2400,
        "лондон": 2100,
        "рим": 1900,
        "madrid": 3000,
        "нью-йорк": 7800,
        "токіо": 8300,
        "сідней": 15400
    }
    
    destination_lower = destination.lower()
    return distances.get(destination_lower, 1000)

def calculate_flight_duration(distance, speed=850):
    return distance / speed

def main():
    print("=== СИМУЛЯТОР ПОЛЬОТУ ЛІТАКА ===")
    print("✈️ Ласкаво просимо до авіасимулятора!")
    print()
    
    while True:
        print("-" * 60)
        print("МЕНЮ:")
        print("1. Запланувати новий політ")
        print("2. Показати популярні напрямки")
        print("3. Розрахувати рентабельність маршруту")
        print("4. Вийти")
        print("-" * 60)
        
        choice = input("Виберіть опцію (1/2/3/4): ").strip()
        
        if choice == "1":
            print("\n✈️ ПЛАНУВАННЯ НОВОГО ПОЛЬОТУ")
            print("=" * 50)
            
            destination = input("Введіть напрямок польоту: ").strip()
            
            try:
                passengers = int(input("Введіть кількість пасажирів (макс. 300): "))
                if passengers > 300:
                    print("⚠️ Занадто багато пасажирів! Встановлено максимум 300.")
                    passengers = 300
                elif passengers < 0:
                    print("❌ Кількість пасажирів не може бути від'ємною!")
                    continue
                
                fuel = float(input("Введіть кількість палива (у літрах): "))
                if fuel < 0:
                    print("❌ Кількість палива не може бути від'ємною!")
                    continue
                
                fuel_price_per_liter = float(input("Введіть вартість палива за літр (грн): "))
                ticket_price = float(input("Введіть вартість одного квитка (грн): "))
                
            except ValueError:
                print("❌ Введіть правильні числові значення!")
                continue
            
            distance = calculate_distance(destination)
            flight_duration_hours = calculate_flight_duration(distance)
            flight_duration_minutes = flight_duration_hours * 60
            
            fuel_cost = fuel * fuel_price_per_liter
            income = ticket_price * passengers
            
            crew_cost = flight_duration_hours * 500
            airport_fees = passengers * 50
            maintenance_cost = distance * 2
            
            total_expenses = fuel_cost + crew_cost + airport_fees + maintenance_cost
            profit = income - total_expenses
            profit_margin = (profit / income * 100) if income > 0 else 0
            
            print("\n" + "=" * 60)
            print("📊 ДЕТАЛЬНА ІНФОРМАЦІЯ ПРО ПОЛІТ")
            print("=" * 60)
            print(f"🎯 Напрямок польоту: {destination}")
            print(f"📏 Відстань: {distance:,.0f} км")
            print(f"⏱️ Тривалість польоту: {flight_duration_hours:.1f} год ({flight_duration_minutes:.0f} хв)")
            print(f"👥 Кількість пасажирів: {passengers}")
            print(f"⛽ Кількість палива: {fuel:,.1f} л")
            print()
            print("💰 ФІНАНСОВІ ПОКАЗНИКИ:")
            print(f"📈 Загальний дохід: {income:,.2f} грн")
            print(f"📉 Загальні витрати: {total_expenses:,.2f} грн")
            print(f"   • Паливо: {fuel_cost:,.2f} грн")
            print(f"   • Екіпаж: {crew_cost:,.2f} грн")
            print(f"   • Аеропортні збори: {airport_fees:,.2f} грн")
            print(f"   • Технічне обслуговування: {maintenance_cost:,.2f} грн")
            print()
            if profit > 0:
                print(f"💚 Прибуток: +{profit:,.2f} грн ({profit_margin:.1f}%)")
                print("✅ Політ рентабельний!")
            else:
                print(f"🔴 Збиток: {profit:,.2f} грн ({profit_margin:.1f}%)")
                print("❌ Політ збитковий!")
            
            print("=" * 60)
        
        elif choice == "2":
            print("\n🌍 ПОПУЛЯРНІ НАПРЯМКИ:")
            print("=" * 40)
            destinations = [
                ("Львів", 540, "🇺🇦"),
                ("Одеса", 440, "🇺🇦"),
                ("Варшава", 690, "🇵🇱"),
                ("Берлін", 1200, "🇩🇪"),
                ("Париж", 2400, "🇫🇷"),
                ("Лондон", 2100, "🇬🇧"),
                ("Нью-Йорк", 7800, "🇺🇸"),
                ("Токіо", 8300, "🇯🇵")
            ]
            
            for city, dist, flag in destinations:
                duration = calculate_flight_duration(dist)
                print(f"{flag} {city:<12} - {dist:>5} км ({duration:.1f} год)")
        
        elif choice == "3":
            print("\n📊 АНАЛІЗ РЕНТАБЕЛЬНОСТІ МАРШРУТУ")
            print("Введіть параметри для аналізу:")
            
            try:
                avg_passengers = int(input("Середня кількість пасажирів: "))
                avg_ticket_price = float(input("Середня ціна квитка (грн): "))
                fuel_consumption = float(input("Витрата палива на 100 км (л): "))
                fuel_price = float(input("Ціна палива за літр (грн): "))
                
                print("\nАналіз різних маршрутів:")
                print("-" * 50)
                
                test_routes = ["Львів", "Варшава", "Берлін", "Париж", "Нью-Йорк"]
                
                for route in test_routes:
                    distance = calculate_distance(route)
                    fuel_needed = (distance / 100) * fuel_consumption
                    
                    income = avg_passengers * avg_ticket_price
                    fuel_cost = fuel_needed * fuel_price
                    duration = calculate_flight_duration(distance)
                    other_costs = duration * 500 + avg_passengers * 50 + distance * 2
                    
                    total_cost = fuel_cost + other_costs
                    profit = income - total_cost
                    margin = (profit / income * 100) if income > 0 else 0
                    
                    status = "💚 Прибутковий" if profit > 0 else "🔴 Збитковий"
                    print(f"{route:<12} | {profit:>8.0f} грн | {margin:>5.1f}% | {status}")
                
            except ValueError:
                print("❌ Введіть правильні числові значення!")
        
        elif choice == "4":
            print("\n✈️ Дякуємо за використання авіасимулятора!")
            print("🛬 Щасливих польотів!")
            break
        
        else:
            print("❌ Невірний вибір. Спробуйте ще раз.")
        
        print()

if __name__ == "__main__":
    main()
