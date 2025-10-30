import sqlite3
import sys

def add_new_tea(name, composition):
    db_path = '.\\db\\tabletea.db'

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute (f'''
                        INSERT INTO tea
	                        (name, composition)
                        VALUES
	                        (?, ?)
                        ''', (name, composition,)
                        )
        conn.commit()

    except sqlite3.Error as e:
        print(f"Ошибка базы данных: {e}")
    except FileNotFoundError:
        print(f"Файл базы данных не найден: {db_path}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
    finally:

        if conn:
            conn.close()

def main():
    name = sys.argv[1]
    composition = sys.argv[2]
    print (name, composition)

if __name__== "__main":
    main()