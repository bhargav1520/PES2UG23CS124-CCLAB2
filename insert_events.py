from database import get_db

try:
    db = get_db()
    
    # Create table if not exists
    db.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        fee INTEGER
    )
    """)
    
    events = [
        ("Hackathon", 500),
        ("Dance Battle", 300),
        ("AI Workshop", 400),
        ("Photography Walk", 200),
        ("Gaming Tournament", 350),
        ("Music Night", 250),
        ("Treasure Hunt", 150),
        ("Stand-up Comedy", 300),
        ("Robo Race", 450),
    ]
    
    # Insert all events in one batch operation
    db.executemany("INSERT INTO events (name, fee) VALUES (?, ?)", events)
    db.commit()
    
    print("✅ Events inserted successfully!")
finally:
    db.close()