from telegram import Update
from telegram.ext import ContextTypes
from services.workout_generator import generate_workout
from database.crud import get_user_injuries

async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    
    if "давай тренировку" in text:
        # Парсинг параметров из текста
        duration = 20  # извлечь из текста
        muscles = ["abs", "legs"]  # извлечь из текста
        
        injuries = get_user_injuries(update.effective_user.id)
        workout = generate_workout(duration, muscles, injuries=injuries)
        
        await update.message.reply_text(f"Ваша тренировка:\n{workout}")