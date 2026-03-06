import mysql.connector as mydbconnection 


conn = mydbconnection.connect(
    database='registrationdb',
    user='root',
    password='Animo1984$', 
    port='3306'
)

if conn.is_connected():
    print('Successfully Connected to MySQL database')

# ─────────────────────────────────────────────
# 1. generate_user_table()
# ─────────────────────────────────────────────
def generate_user_table():     # Create the user table and insert initial data into DB 
    try:
        cursor = conn.cursor()

        cursor.execute("DROP TABLE IF EXISTS user")
        cursor.execute(""" 
            CREATE TABLE user (
                email    VARCHAR(100),
                name     VARCHAR(50),
                password VARCHAR(30)
            )
        """)
    
        users = [
            ('ywbaek@perscholas.org',  'young',   'letsgomets'),
            ('mcordon@perscholas.org', 'marcial', 'perscholas'),
            ('mhaseeb@perscholas.org', 'haseeb',  'platform'),
        ]

        cursor.executemany("INSERT INTO user VALUES (%s, %s, %s)", users)

        conn.commit()
        cursor.close()
        print("User table created and populated successfully.")

    except mydbconnection.Error as e:  # ← try needs an except
        print(f"Database error: {e}")

# ─────────────────────────────────────────────
# 2. get_all_users()
# ─────────────────────────────────────────────
def get_all_users():
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT email, name, password FROM user")
        users = cursor.fetchall()
        cursor.close()

        print("get_all_users():")
        for email, name, password in users:
            print(f"  Email: {email} | Name: {name} | Password: {password}")
        print()
        return users
    
    except mydbconnection.Error as e:           # ← required except block
        print(f"Database error: {e}")
        return []

# ─────────────────────────────────────────────
# 3. get_user_by_name(name)
# ─────────────────────────────────────────────
def get_user_by_name(name):
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT email, password FROM user WHERE name = %s",
            (name,)
        )
        user = cursor.fetchone()
        cursor.close()

        print(f"get_user_by_name('{name}'):")
        if user:
            print(f"  Email: {user[0]} | Password: {user[1]}")
        else:
            print(f"  No user found with name '{name}'.")
        print()
        return user
    
    except mydbconnection.Error as e:                             # ← required except block
        print(f"Database error: {e}")
        return None

# ─────────────────────────────────────────────
# 4. validate_user(email, password)
# ─────────────────────────────────────────────
def validate_user(email, password):
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT 1 FROM user WHERE email = %s AND password = %s",
            (email, password)
        )
        found = cursor.fetchone() is not None
        cursor.close()

        status = "VALID" if found else "INVALID"
        print(f"validate_user('{email}', '{password}'):  {status}")
        print()
        return found
    
    except mydbconnection.Error as e:          # ← required except block
        print(f"Database error: {e}")
        return None

# ─────────────────────────────────────────────
# 5. update_user(email, name, password)
# ─────────────────────────────────────────────
def update_user(email, name, password):
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE user SET name = %s, password = %s WHERE email = %s",
            (name, password, email)
        )
        conn.commit()
        success = cursor.rowcount > 0
        cursor.close()
        result = "SUCCESS" if success else "FAILED (no user found)"
        print(f"update_user('{email}', '{name}', '{password}'):  {result}")
        print()
        return success
    
    except mydbconnection.Error as e:               # ← required except block
        print(f"Database error: {e}")
        return None

# ─────────────────────────────────────────────────────────────────────
# Test all functions
# ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("  Python Database API — RegistrationDB Demo")
    print("=" * 60)
    print()

    # Step 1 – create table & seed data
    generate_user_table()

    # Step 2 – retrieve all users
    get_all_users()

    # Step 3 – look up a user by name
    get_user_by_name("young")
    get_user_by_name("haseeb")

    # Step 4 – validate credentials
    validate_user("ywbaek@perscholas.org", "letsgomets")    # True
    validate_user("ywbaek@perscholas.org", "wrongpassword") # False

    # Step 5 – update a user and verify
    update_user("mcordon@perscholas.org", "marcial_updated", "newpass123")
    print("--- All users after update ---")
    get_all_users()

    # Manual check hint
    print("Manual verification SQL:")
    print('  mysql -u root -p registrationdb -e "SELECT * FROM user;"')
