from apscheduler.schedulers.asyncio import AsyncIOScheduler

async def send_daily_reminder(context: ContextTypes.DEFAULT_TYPE):
    users = get_all_users()
    for user in users:
        await context.bot.send_message(
            chat_id=user.telegram_id,
            text="Не забывайте о тренировке сегодня! 💪"
        )

async def congratulate_progress(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    sessions = get_user_sessions(user_id)
    if len(sessions) % 5 == 0:
        await update.message.reply_text(
            f"Поздравляем с {len(sessions)} тренировками! Вы прекрасны! 🌟"
        )