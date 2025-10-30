import sqlite3

def get_tea_info(tea_id=None):
    db_path = '.\\db\\tabletea.db'

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        if tea_id:
            cursor.execute (f'''SELECT * FROM tea WHERE id = ?''', (tea_id,))
            row = cursor.fetchone()

            if row:
                tea_data = {
                    'id': row[0],
                    'name': row[1],
                    'composition': row[2]
                }
                return tea_data
            else:
                return None

        else:
            cursor.execute ('''SELECT * FROM tea''')
            rows = cursor.fetchall()

            teas = []
            for row in rows:
                tea_data = {
                    'id': row[0],
                    'name': row[1],
                    'composition':row[2]
                }
                teas.append(tea_data)

            return teas
        
    except sqlite3.Error as e:
        print(f'Ошибка базы данных: {e}')
        return None
    
    finally:
        if conn:
            conn.close()



