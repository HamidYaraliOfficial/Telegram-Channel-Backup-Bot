import json
import time
from pyrogram import Client

# ====================== Configuration Settings ====================== | Developed by Hamid Yarali
# GitHub: https://github.com/HamidYaraliOfficial
# Instagram: https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==
# Telegram: @Hamid_Yarali

API_ID = 12345678 # Replace with your API ID / با API ID خود جایگزین کنید / 用您的 API ID 替换 / Замените на ваш API ID
API_HASH = "your_api_hash" # Replace with your API HASH / با API HASH خود جایگزین کنید / 用您的 API HASH 替换 / Замените на ваш API HASH
SESSION_NAME = "my_session" # Session name / نام سشن / 会话名称 / Имя сессии

SOURCE_CHANNEL = "MangatoHub" # Source channel username without @ / یوزرنیم چنل مبدا بدون @ / 源频道用户名不带 @ / Имя исходного канала без @
TARGET_CHANNEL = "BackupMangato" # Target channel username without @ - requires admin access / یوزرنیم چنل مقصد بدون @ - نیازمند دسترسی ادمین / 目标频道用户名不带 @ - 需要管理员权限 / Имя целевого канала без @ - требуется доступ администратора

BATCH_SIZE = 100 # Number of messages sent in each time interval / تعداد فایل ارسالی در هر بازه زمانی / 每次时间间隔发送的消息数量 / Количество сообщений, отправляемых в каждом временном интервале
DELAY_BETWEEN_BATCH = 3600  # One hour = 3600 seconds | Do not change / یک ساعت = 3600 ثانیه | دست نزنید / 一小时 = 3600 秒 | Не изменяйте
STATE_FILE = "state.json" # If the code stops, it will continue from here / در صورت متوقف شدن کد به کمک این فایل از ادامه شروع میشه کپی شدن / 如果代码停止，将从这里继续 / Если код остановится, продолжение с этого файла
# ================================================================ | Developed by Hamid Yarali

app = Client(SESSION_NAME, api_id=API_ID, api_hash=API_HASH)

def load_state():
    """
    Load the last sent post / بارگذاری آخرین پست ارسال شده / 加载最后发送的帖子 / Загрузить последний отправленный пост
    """
    try:
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    except:
        # If state.json doesn't exist, start from first message / اگر state.json موجود نباشد، از اولین پیام شروع کن / 如果 state.json 不存在，从第一条消息开始 / Если state.json не существует, начать с первого сообщения
        return {"last_id": 0}

def save_state(state):
    """
    Save the last sent post / ذخیره آخرین پست ارسال شده / 保存最后发送的帖子 / Сохранить последний отправленный пост
    """
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def get_new_messages(last_id):
    """
    Read new posts from source channel / خواندن پست‌های جدید از کانال مبدا / 从源频道读取新帖子 / Чтение новых постов из исходного канала
    """
    msgs = []
    for m in app.get_chat_history(SOURCE_CHANNEL, limit=None):  # ← limit=None for all messages / limit=None برای همه پیام‌ها / limit=None 获取所有消息 / limit=None для всех сообщений
        if m.id > last_id:
            msgs.append(m)
    msgs.sort(key=lambda x: x.id)
    return msgs

# Multi-language print function
def print_multilang(*args, **kwargs):
    """
    Print messages in multiple languages / چاپ پیام‌ها به زبان‌های مختلف / 以多种语言打印消息 / Печать сообщений на нескольких языках
    """
    message = " ".join(map(str, args))
    print(f"""
{message}
پیام: {message}
消息: {message}
Сообщение: {message}
    """.strip())

with app:
    state = load_state()
    print_multilang("بوت شروع شد، آخرین پست ارسال شده:", state["last_id"])
    print_multilang("Bot started, last sent post:", state["last_id"])
    print_multilang("机器人启动，最后发送的帖子:", state["last_id"])
    print_multilang("Бот запущен, последний отправленный пост:", state["last_id"])
    
    while True:
        messages = get_new_messages(state["last_id"])
        if not messages:
            print_multilang("هیچ پست جدیدی نیست، منتظر ۳۰ دقیقه بعد...")
            print_multilang("No new posts, waiting 30 minutes...")
            print_multilang("没有新帖子，等待 30 分钟...")
            print_multilang("Нет новых постов, ожидание 30 минут...")
            time.sleep(1800)  # 30 minutes wait / ۳۰ دقیقه صبر / 等待 30 分钟 / Ожидание 30 минут
            continue

        # Send in batches / ارسال به صورت Batch / 批量发送 / Отправка пакетами
        for i in range(0, len(messages), BATCH_SIZE):
            batch = messages[i:i+BATCH_SIZE]
            batch_num = i//BATCH_SIZE + 1
            print_multilang(f"ارسال Batch {batch_num} با {len(batch)} پست...")
            print_multilang(f"Sending Batch {batch_num} with {len(batch)} posts...")
            print_multilang(f"发送批次 {batch_num}，包含 {len(batch)} 条帖子...")
            print_multilang(f"Отправка пакета {batch_num} с {len(batch)} постами...")
            
            for msg in batch:
                try:
                    app.copy_message(
                        chat_id=TARGET_CHANNEL,
                        from_chat_id=SOURCE_CHANNEL,
                        message_id=msg.id
                    )
                    state["last_id"] = msg.id
                    print_multilang(f"پست {msg.id} ارسال شد")
                    print_multilang(f"Post {msg.id} sent")
                    print_multilang(f"帖子 {msg.id} 已发送")
                    print_multilang(f"Пост {msg.id} отправлен")
                except Exception as e:
                    print_multilang(f"خطا در ارسال پست {msg.id}: {e}")
                    print_multilang(f"Error sending post {msg.id}: {e}")
                    print_multilang(f"发送帖子 {msg.id} 时出错: {e}")
                    print_multilang(f"Ошибка при отправке поста {msg.id}: {e}")
            
            save_state(state)
            print_multilang(f"{len(batch)} پست ارسال شد. منتظر {DELAY_BETWEEN_BATCH} ثانیه بعدی...")
            print_multilang(f"{len(batch)} posts sent. Waiting {DELAY_BETWEEN_BATCH} seconds for next batch...")
            print_multilang(f"{len(batch)} 条帖子已发送。等待 {DELAY_BETWEEN_BATCH} 秒执行下一批...")
            print_multilang(f"{len(batch)} постов отправлено. Ожидание {DELAY_BETWEEN_BATCH} секунд до следующей партии...")
            time.sleep(DELAY_BETWEEN_BATCH)

# Footer: Developer information
print("""
============================================================
Developed by Hamid Yarali | توسط حمید یارعلی توسعه یافته
GitHub: https://github.com/HamidYaraliOfficial
Instagram: https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==
Telegram: @Hamid_Yarali

Multi-language support:
English, Persian (فارسی), Chinese (中文), Russian (Русский)
============================================================
""")