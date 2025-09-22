# English - Telegram Channel Backup Bot

## Project Overview
The Telegram Channel Backup Bot is a Python-based automation tool designed to backup and mirror content from one Telegram channel to another. Using the Pyrogram library, it efficiently copies messages, media, and posts from a source channel to a target channel with intelligent batch processing and state management. The bot supports multilingual output in English, Persian, Chinese, and Russian, making it accessible to a global audience. It features automatic resume functionality and configurable batch delays to respect Telegram's rate limits.

## Features
- **Automated Channel Backup**: Continuously monitors and copies new messages from source to target channel.
- **Batch Processing**: Sends messages in configurable batches to optimize performance and avoid rate limits.
- **State Management**: Automatically saves and resumes from the last processed message ID using JSON state file.
- **Multilingual Support**: Console output in English, Persian, Chinese, and Russian languages.
- **Rate Limit Compliance**: Configurable delays between batches to respect Telegram API limits.
- **Error Handling**: Robust error management with detailed multilingual error messages.
- **Session Management**: Uses Pyrogram's built-in session handling for persistent authentication.

## Prerequisites
- Python 3.8 or higher
- Required libraries:
  - `pyrogram`
  - `TgCrypto` (recommended for better performance)
- Telegram API credentials (API ID and API Hash)
- Admin access to the target channel
- Read access to the source channel

## Installation and Setup
1. Download the repository.
2. Install the required libraries:
   ```bash
   pip install pyrogram TgCrypto
   ```
3. Configure the API credentials:
   - Replace `API_ID` with your Telegram API ID
   - Replace `API_HASH` with your Telegram API Hash
4. Set channel usernames:
   - `SOURCE_CHANNEL`: Source channel username (without @)
   - `TARGET_CHANNEL`: Target channel username (without @) - requires admin access
5. Configure batch settings:
   - `BATCH_SIZE`: Number of messages per batch (default: 100)
   - `DELAY_BETWEEN_BATCH`: Delay between batches in seconds (default: 3600 = 1 hour)
6. Run the backup bot:
   ```bash
   python telegram_channel_backup.py
   ```

## Configuration Options

| Parameter | Description | Default Value | Notes |
|-----------|-------------|---------------|-------|
| `API_ID` | Telegram API ID | 12345678 | Required - Get from my.telegram.org |
| `API_HASH` | Telegram API Hash | "your_api_hash" | Required - Get from my.telegram.org |
| `SESSION_NAME` | Session file name | "my_session" | Customizable |
| `SOURCE_CHANNEL` | Source channel username | "MangatoHub" | Without @ symbol |
| `TARGET_CHANNEL` | Target channel username | "BackupMangato" | Requires admin access |
| `BATCH_SIZE` | Messages per batch | 100 | Adjust based on needs |
| `DELAY_BETWEEN_BATCH` | Delay between batches (seconds) | 3600 | 1 hour - Do not change |
| `STATE_FILE` | State persistence file | "state.json" | Auto-created |

## Usage
1. **Initial Setup**: Run the script for the first time to create the session and authenticate with your Telegram account.
2. **Automatic Backup**: The bot will continuously monitor the source channel for new messages.
3. **Batch Processing**: Messages are processed in batches with configurable delays between each batch.
4. **State Persistence**: If the bot stops, it will automatically resume from the last processed message.
5. **Monitoring**: Console output shows progress in multiple languages with detailed status updates.

## Example Output
```
Bot started, last sent post: 12345
ارسال Batch 1 با 50 پست...
Post 12346 sent
50 posts sent. Waiting 3600 seconds for next batch...
```

## Developer
Developed by Hamid Yarali  
- GitHub: https://github.com/HamidYaraliOfficial  
- Instagram: https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==  
- Telegram: @Hamid_Yarali  

## License
This project is licensed under the MIT License.

---

# فارسی - ربات پشتیبان‌گیری کانال تلگرام

## معرفی پروژه
ربات پشتیبان‌گیری کانال تلگرام یک ابزار خودکار مبتنی بر پایتون است که برای پشتیبان‌گیری و آینه‌سازی محتوا از یک کانال تلگرام به کانال دیگر طراحی شده است. با استفاده از کتابخانه Pyrogram، این ربات به‌طور کارآمد پیام‌ها، رسانه‌ها و پست‌ها را از کانال مبدا به کانال مقصد کپی می‌کند و از پردازش دسته‌ای هوشمند و مدیریت حالت استفاده می‌کند. ربات از خروجی چندزبانه در زبان‌های فارسی، انگلیسی، چینی و روسی پشتیبانی می‌کند و برای مخاطبان جهانی قابل دسترس است. این ربات دارای قابلیت از سرگیری خودکار و تأخیرهای قابل تنظیم دسته‌ها برای رعایت محدودیت‌های نرخ تلگرام است.

## ویژگی‌ها
- **پشتیبان‌گیری خودکار کانال**: نظارت مداوم و کپی کردن پیام‌های جدید از کانال مبدا به کانال مقصد.
- **پردازش دسته‌ای**: ارسال پیام‌ها در دسته‌های قابل تنظیم برای بهینه‌سازی عملکرد و جلوگیری از محدودیت‌های نرخ.
- **مدیریت حالت**: ذخیره و از سرگیری خودکار از آخرین شناسه پیام پردازش‌شده با استفاده از فایل حالت JSON.
- **پشتیبانی چندزبانه**: خروجی کنسول به زبان‌های فارسی، انگلیسی، چینی و روسی.
- **رعایت محدودیت نرخ**: تأخیرهای قابل تنظیم بین دسته‌ها برای رعایت محدودیت‌های API تلگرام.
- **مدیریت خطا**: مدیریت خطاهای قوی با پیام‌های خطای چندزبانه دقیق.
- **مدیریت جلسه**: استفاده از مدیریت جلسه داخلی Pyrogram برای احراز هویت پایدار.

## پیش‌نیازها
- پایتون نسخه 3.8 یا بالاتر
- کتابخانه‌های مورد نیاز:
  - `pyrogram`
  - `TgCrypto` (توصیه شده برای عملکرد بهتر)
- اعتبار API تلگرام (API ID و API Hash)
- دسترسی ادمین به کانال مقصد
- دسترسی خواندن به کانال مبدا

## نصب و راه‌اندازی
1. مخزن را دانلود کنید.
2. کتابخانه‌های مورد نیاز را نصب کنید:
   ```bash
   pip install pyrogram TgCrypto
   ```
3. اعتبار API را پیکربندی کنید:
   - `API_ID` را با API ID تلگرام خود جایگزین کنید
   - `API_HASH` را با API Hash تلگرام خود جایگزین کنید
4. یوزرنیم کانال‌ها را تنظیم کنید:
   - `SOURCE_CHANNEL`: یوزرنیم کانال مبدا (بدون @)
   - `TARGET_CHANNEL`: یوزرنیم کانال مقصد (بدون @) - نیازمند دسترسی ادمین
5. تنظیمات دسته را پیکربندی کنید:
   - `BATCH_SIZE`: تعداد پیام‌ها در هر دسته (پیش‌فرض: 100)
   - `DELAY_BETWEEN_BATCH`: تأخیر بین دسته‌ها به ثانیه (پیش‌فرض: 3600 = 1 ساعت)
6. ربات پشتیبان‌گیری را اجرا کنید:
   ```bash
   python telegram_channel_backup.py
   ```

## گزینه‌های پیکربندی

| پارامتر | توضیح | مقدار پیش‌فرض | یادداشت |
|---------|-------|---------------|---------|
| `API_ID` | شناسه API تلگرام | 12345678 | الزامی - از my.telegram.org دریافت کنید |
| `API_HASH` | هش API تلگرام | "your_api_hash" | الزامی - از my.telegram.org دریافت کنید |
| `SESSION_NAME` | نام فایل جلسه | "my_session" | قابل تغییر |
| `SOURCE_CHANNEL` | یوزرنیم کانال مبدا | "MangatoHub" | بدون علامت @ |
| `TARGET_CHANNEL` | یوزرنیم کانال مقصد | "BackupMangato" | نیازمند دسترسی ادمین |
| `BATCH_SIZE` | پیام‌ها در هر دسته | 100 | بر اساس نیاز تنظیم کنید |
| `DELAY_BETWEEN_BATCH` | تأخیر بین دسته‌ها (ثانیه) | 3600 | 1 ساعت - تغییر ندهید |
| `STATE_FILE` | فایل پایداری حالت | "state.json" | خودکار ایجاد می‌شود |

## استفاده
1. **راه‌اندازی اولیه**: اسکریپت را برای اولین بار اجرا کنید تا جلسه ایجاد شود و با حساب تلگرام خود احراز هویت کنید.
2. **پشتیبان‌گیری خودکار**: ربات به‌طور مداوم کانال مبدا را برای پیام‌های جدید نظارت می‌کند.
3. **پردازش دسته‌ای**: پیام‌ها در دسته‌های قابل تنظیم با تأخیرهای قابل تنظیم بین هر دسته پردازش می‌شوند.
4. **پایداری حالت**: اگر ربات متوقف شود، به‌طور خودکار از آخرین پیام پردازش‌شده از سرگیری می‌کند.
5. **نظارت**: خروجی کنسول پیشرفت را به زبان‌های مختلف با به‌روزرسانی‌های وضعیت دقیق نشان می‌دهد.

## نمونه خروجی
```
بوت شروع شد، آخرین پست ارسال شده: 12345
ارسال Batch 1 با 50 پست...
پست 12346 ارسال شد
50 پست ارسال شد. منتظر 3600 ثانیه برای دسته بعدی...
```

## توسعه‌دهنده
توسعه داده شده توسط حمید یارعلی  
- GitHub: https://github.com/HamidYaraliOfficial  
- Instagram: https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==  
- Telegram: @Hamid_Yarali  

## لایسنس
این پروژه تحت مجوز MIT منتشر شده است.

---

# 中文 - Telegram 频道备份机器人

## 项目概述
Telegram 频道备份机器人是一个基于 Python 的自动化工具，旨在从一个 Telegram 频道备份和镜像内容到另一个频道。使用 Pyrogram 库，它高效地从源频道复制消息、媒体和帖子到目标频道，具有智能批处理和状态管理。该机器人支持英语、波斯语、中文和俄语的多语言输出，使其可访问全球受众。它具有自动恢复功能和可配置的批处理延迟，以尊重 Telegram 的速率限制。

## 功能
- **自动频道备份**：持续监控源频道并将新消息复制到目标频道。
- **批处理**：以可配置批次发送消息，以优化性能并避免速率限制。
- **状态管理**：使用 JSON 状态文件自动保存和从最后一个处理的消息 ID 恢复。
- **多语言支持**：控制台输出支持英语、波斯语、中文和俄语。
- **速率限制合规**：批次之间可配置延迟以尊重 Telegram API 限制。
- **错误处理**：具有详细多语言错误消息的稳健错误管理。
- **会话管理**：使用 Pyrogram 的内置会话处理进行持久认证。

## 先决条件
- Python 3.8 或更高版本
- 所需库：
  - `pyrogram`
  - `TgCrypto`（推荐用于更好性能）
- Telegram API 凭据（API ID 和 API Hash）
- 目标频道管理员访问权限
- 源频道读取访问权限

## 安装和设置
1. 下载仓库。
2. 安装所需库：
   ```bash
   pip install pyrogram TgCrypto
   ```
3. 配置 API 凭据：
   - 用您的 Telegram API ID 替换 `API_ID`
   - 用您的 Telegram API Hash 替换 `API_HASH`
4. 设置频道用户名：
   - `SOURCE_CHANNEL`：源频道用户名（不带 @）
   - `TARGET_CHANNEL`：目标频道用户名（不带 @）- 需要管理员访问
5. 配置批处理设置：
   - `BATCH_SIZE`：每个批次的消息数（默认：100）
   - `DELAY_BETWEEN_BATCH`：批次之间的延迟（秒）（默认：3600 = 1 小时）
6. 运行备份机器人：
   ```bash
   python telegram_channel_backup.py
   ```

## 配置选项

| 参数 | 描述 | 默认值 | 说明 |
|------|------|--------|------|
| `API_ID` | Telegram API ID | 12345678 | 必需 - 从 my.telegram.org 获取 |
| `API_HASH` | Telegram API Hash | "your_api_hash" | 必需 - 从 my.telegram.org 获取 |
| `SESSION_NAME` | 会话文件名 | "my_session" | 可自定义 |
| `SOURCE_CHANNEL` | 源频道用户名 | "MangatoHub" | 不带 @ 符号 |
| `TARGET_CHANNEL` | 目标频道用户名 | "BackupMangato" | 需要管理员访问 |
| `BATCH_SIZE` | 每个批次的消息数 | 100 | 根据需要调整 |
| `DELAY_BETWEEN_BATCH` | 批次间延迟（秒） | 3600 | 1 小时 - 不要更改 |
| `STATE_FILE` | 状态持久化文件 | "state.json" | 自动创建 |

## 使用方法
1. **初始设置**：首次运行脚本以创建会话并使用您的 Telegram 帐户进行身份验证。
2. **自动备份**：机器人将持续监控源频道的新消息。
3. **批处理**：消息以可配置批次处理，每个批次之间有可配置延迟。
4. **状态持久性**：如果机器人停止，它将自动从最后一个处理的消息恢复。
5. **监控**：控制台输出以多种语言显示进度和详细状态更新。

## 示例输出
```
机器人启动，最后发送的帖子：12345
发送批次 1，包含 50 条帖子...
帖子 12346 已发送
50 条帖子已发送。等待 3600 秒执行下一批...
```

## 开发者
由 Hamid Yarali 开发  
- GitHub: https://github.com/HamidYaraliOfficial  
- Instagram: https://www.instagram.com/hamidyaraliofficial?igsh=MWpxZjhhMHZuNnlpYQ==  
- Telegram: @Hamid_Yarali  

## 许可证
本项目采用 MIT 许可证发布。