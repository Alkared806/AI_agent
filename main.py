from telegram.ext import Application, MessageHandler, filters
from handlers import text_handlers, video_handlers

def main():
    application = Application.builder().token('BOT_TOKEN').build()
    
    application.add_handler(MessageHandler(filters.TEXT, text_handlers.handle_text_message))
    application.add_handler(MessageHandler(filters.VIDEO, video_handlers.handle_video))
    
    application.run_polling()

if __name__ == "__main__":
    main()