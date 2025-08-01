import string

def encrypt_message(message, key):
    encrypted = ""
    
    for char in message:
        if char.isalpha():
            if char.islower():
                shifted = (ord(char) - ord('a') + key) % 26
                encrypted += chr(shifted + ord('a'))
            else:
                shifted = (ord(char) - ord('A') + key) % 26
                encrypted += chr(shifted + ord('A'))
        else:
            encrypted += char
    
    return encrypted

def decrypt_message(message, key):
    return encrypt_message(message, -key)

def main():
    print("=== ШИФРУВАЛЬНИК ПОВІДОМЛЕНЬ ===")
    print("Програма використовує шифр Цезаря")
    print()
    
    while True:
        print("-" * 50)
        print("МЕНЮ:")
        print("1. Зашифрувати повідомлення")
        print("2. Дешифрувати повідомлення")
        print("3. Зашифрувати і одразу дешифрувати")
        print("4. Вийти")
        print("-" * 50)
        
        choice = input("Виберіть опцію (1/2/3/4): ").strip()
        
        if choice == "1":
            print("\n🔒 ШИФРУВАННЯ ПОВІДОМЛЕННЯ")
            message = input("Введіть повідомлення для шифрування: ")
            
            try:
                key = int(input("Введіть ключ шифрування (число від 1 до 25): "))
                
                if 1 <= key <= 25:
                    encrypted = encrypt_message(message, key)
                    print(f"\n✅ Оригінальне повідомлення: {message}")
                    print(f"🔐 Зашифроване повідомлення: {encrypted}")
                    print(f"🔑 Ключ: {key}")
                else:
                    print("❌ Ключ повинен бути від 1 до 25!")
                    
            except ValueError:
                print("❌ Ключ повинен бути числом!")
        
        elif choice == "2":
            print("\n🔓 ДЕШИФРУВАННЯ ПОВІДОМЛЕННЯ")
            encrypted_message = input("Введіть зашифроване повідомлення: ")
            
            try:
                key = int(input("Введіть ключ дешифрування: "))
                
                decrypted = decrypt_message(encrypted_message, key)
                print(f"\n🔐 Зашифроване повідомлення: {encrypted_message}")
                print(f"✅ Дешифроване повідомлення: {decrypted}")
                print(f"🔑 Ключ: {key}")
                
            except ValueError:
                print("❌ Ключ повинен бути числом!")
        
        elif choice == "3":
            print("\n🔄 ДЕМОНСТРАЦІЯ ШИФРУВАННЯ/ДЕШИФРУВАННЯ")
            message = input("Введіть повідомлення: ")
            
            try:
                key = int(input("Введіть ключ: "))
                
                if 1 <= key <= 25:
                    encrypted = encrypt_message(message, key)
                    decrypted = decrypt_message(encrypted, key)
                    
                    print(f"\n📝 Оригінальне повідомлення: {message}")
                    print(f"🔐 Зашифроване повідомлення: {encrypted}")
                    print(f"🔓 Дешифроване повідомлення: {decrypted}")
                    print(f"🔑 Ключ: {key}")
                    
                    if message == decrypted:
                        print("✅ Успіх! Дешифрування працює правильно!")
                    else:
                        print("❌ Помилка в алгоритмі!")
                else:
                    print("❌ Ключ повинен бути від 1 до 25!")
                    
            except ValueError:
                print("❌ Ключ повинен бути числом!")
        
        elif choice == "4":
            print("\n👋 До побачення!")
            break
        
        else:
            print("❌ Невірний вибір. Спробуйте ще раз.")
        
        print()

if __name__ == "__main__":
    main()
