import preprocessor

# Path to your exported WhatsApp chat
chat_path = r"C:\DAV\PBL\_chat.txt"

# Read raw chat data
with open(chat_path, "r", encoding="utf-8") as f:
    data = f.read()

# Preprocess into DataFrame
df = preprocessor.preprocess(data)

# Show first 10 rows
print("\n--- Preprocessed DataFrame (first 10 rows) ---")
print(df.head(10))

# Show total number of rows
print("\nTotal rows:", len(df))

# Show all columns created
print("\nColumns in DataFrame:", df.columns.tolist())
