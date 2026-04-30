# ... (начало файла то же) ...

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "books_sample.csv")

def load_data():
    print(f" Загрузка данных из: {DATA_PATH}")  # <-- Лог для отладки
    if not os.path.exists(DATA_PATH):
        print(f" ФАЙЛ НЕ НАЙДЕН: {DATA_PATH}")
        raise FileNotFoundError(f"Файл не найден: {DATA_PATH}")
    
    df = pd.read_csv(DATA_PATH)
    print(f" Загружено {len(df)} строк. Колонки: {list(df.columns)}")  # <-- Лог
    
    required_cols = {"title", "price", "rating"}
    missing = required_cols - set(df.columns)
    if missing:
        print(f" Отсутствуют колонки: {missing}")
        raise ValueError(f"В CSV отсутствуют колонки: {missing}")
    
    # Безопасная очистка цены
    df["price_num"] = (
        df["price"]
        .astype(str)
        .str.replace("£", "", regex=False)
        .str.strip()
        .replace({"": None, "nan": None})
    )
    # Проверка, что всё конвертировалось
    if df["price_num"].isna().any():
        print(f" Не удалось преобразовать некоторые цены: {df[df['price_num'].isna()]['price'].tolist()}")
    
    df["price_num"] = df["price_num"].astype(float)
    return df

# ... (остальной код без изменений, но добавь принты в get_books) ...