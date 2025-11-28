def require_role(role):
    def decorator(func):
        def wrapper(user):
            if "role" in user and user["role"] == role:
                print("Доступ дозволено")
                return func(user)
            else:
                print("Доступ відхилено")
        return wrapper
    return decorator

# Приклад
@require_role("admin")
def enter_room(user):
    print("Функція виконана!")

user1 = {"name": "Alice", "role": "admin"}
user2 = {"name": "Bob", "role": "guest"}