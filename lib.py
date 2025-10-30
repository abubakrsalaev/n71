import psycopg2

conn = psycopg2.connect(
    dbname="n71_saidd",
    user="n71_said",
    password="123",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

def menu():
    while True:
        print("\n1. Category")
        print("2. News")
        print("0. Exit")
        choice = input("Выберите: ")

        if choice == "1":
            category_menu()
        elif choice == "2":
            news_menu()
        elif choice == "0":
            break

def category_menu():
    while True:
        print("\nCATEGORY")
        print("1. Добавить")
        print("2. Смотреть")
        print("3. Удалить")
        print("0. Назад")
        choice = input("Выберите: ")

        if choice == "1":
            title = input("Название: ")
            cur.execute("INSERT INTO category (title) VALUES (%s)", (title,))
            conn.commit()
            print("Добавлено ✅")
        elif choice == "2":
            cur.execute("SELECT * FROM category")
            rows = cur.fetchall()
            for r in rows:
                print(r)
        elif choice == "3":
            cid = input("ID категории: ")
            cur.execute("DELETE FROM category WHERE id = %s", (cid,))
            conn.commit()
            print("Удалено ✅")
        elif choice == "0":
            break

def news_menu():
    while True:
        print("\nNEWS")
        print("1. Смотреть")
        print("2. Добавить")
        print("3. Изменить")
        print("0. Назад")
        choice = input("Выберите: ")

        if choice == "1":
            cur.execute("SELECT * FROM news")
            rows = cur.fetchall()
            for r in rows:
                print(r)

        elif choice == "2":
            title = input("Заголовок: ")
            content = input("Контент: ")
            category_id = input("Категория ID: ")
            cur.execute("INSERT INTO news (title, content, category_id) VALUES (%s, %s, %s)",
                        (title, content, category_id))
            conn.commit()
            print("Добавлено ✅")

        elif choice == "3":
            nid = input("ID новости: ")
            new_title = input("Новый заголовок: ")
            new_content = input("Новый контент: ")
            cur.execute("""UPDATE news
                           SET title=%s, content=%s
                           WHERE id=%s""", (new_title, new_content, nid))
            conn.commit()
            print("Обновлено ✅")

        elif choice == "0":
            break


menu()
cur.close()
conn.close()