import sqlite3

conn = sqlite3.connect('praktik_db.sqlite')
cursor = conn.cursor()
print("Database berhasil dibuat dan terkoneksi.")

# Membuat Tabel
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT
    )
''')
print("Tabel 'users' berhasil dibuat.")

# Memasukkan Data ke Tabel
cursor.execute("INSERT INTO users (name, age, email) VALUES (?, ?, ?)", ("rara", 19, "citra@example.com"))
cursor.execute("INSERT INTO users (name, age, email) VALUES (?, ?, ?)", ("alice", 20, "alice@example.com"))
conn.commit()
print("Data berhasil dimasukkan.")

# Data dari Tabel
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
print("Isi tabel users:")
for row in rows:
    print(row)

# Menggunakan Parameter
name_param = "Bob"
cursor.execute("SELECT * FROM users WHERE name = ?", (name_param,))
print("Data pengguna dengan nama Alice:")
print(cursor.fetchall())

# 6. Mengupdate Data
cursor.execute("UPDATE users SET age = ? WHERE name = ?", (25, "Alice"))
conn.commit()
print("Data Bob berhasil diupdate.")

# 7. Menghapus Data
cursor.execute("DELETE FROM users WHERE name = ?", ("rara",))
conn.commit()
print("Data Alice berhasil dihapus.")

# 8. Menambah
with sqlite3.connect('praktik_db.sqlite') as conn2:
    cursor2 = conn2.cursor()
    cursor2.execute("INSERT INTO users (name, age, email) VALUES (?, ?, ?)", ("Charlie", 28, "charlie@example.com"))
    conn2.commit()
    print("Charlie berhasil ditambahkan menggunakan with context.")

# 9. Membuat Database 
def get_user_by_name(name):
    with sqlite3.connect('praktik_db.sqlite') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
        return cursor.fetchall()

result = get_user_by_name("Charlie")
print("Hasil fungsi get_user_by_name:")
print(result)

# 10. Menutup 
conn.close()
print("Koneksi database ditutup.")
