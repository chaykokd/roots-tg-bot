import os
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

MAIN_KEYBOARD = ReplyKeyboardMarkup(
    [
        ["Анализы / check-up"],
        ["Хочу на эфир", "Хочу менеджера"],
    ],
    resize_keyboard=True,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Здравствуйте! Я бот Roots.\n\n"
        "Я помогу быстро сориентироваться, какой следующий шаг может подойти: "
        "чек-лист, эфир с Еленой, check-up, работа с запросом или разговор с менеджером.\n\n"
        "Это не медицинская консультация и не диагностика. "
        "Я задам несколько коротких вопросов, чтобы команда Roots лучше поняла ваш запрос."
    )

    await update.message.reply_text(text, reply_markup=MAIN_KEYBOARD)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    if user_text == "Анализы / check-up":
        await update.message.reply_text(
            "Отлично. Эта навигация поможет понять, что вам ближе: "
            "разбор уже имеющихся анализов, check-up, эфир с Еленой или индивидуальная работа с Roots.\n\n"
            "Сейчас я задам 4 коротких вопроса."
        )
    elif user_text == "Хочу на эфир":
        await update.message.reply_text(
            "Хорошо, я отмечу, что вам интересен эфир с Еленой. "
            "Позже здесь можно будет оставить контакт для напоминания."
        )
    elif user_text == "Хочу менеджера":
        await update.message.reply_text(
            "Хорошо. Менеджер Roots сможет помочь сориентироваться по формату.\n\n"
            "Пока напишите, пожалуйста, коротко: какой у вас запрос?"
        )
    else:
        await update.message.reply_text(
            "Выберите, пожалуйста, один из вариантов ниже.",
            reply_markup=MAIN_KEYBOARD,
        )

def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN не найден. Проверь файл .env")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
