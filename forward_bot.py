#!/usr/bin/env python3
"""
📡 Alfa Public → Alfa Pro Forward Botu
@thealfatraders kanalındaki mesajları
@alfatraderspro'nun Crypto Charts konusuna iletir.
"""

import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# ─── YAPILANDIRMA ────────────────────────────────────────────────────────────
BOT_TOKEN      = "8413268670:AAFbs2fHV5VRHdUltcy7ra7PVxPovdrV62A"
SOURCE_CHAT_ID = -1003435401440   # @thealfatraders
TARGET_CHAT_ID = -1003316062040   # @alfatraderspro
TARGET_TOPIC   = 490              # Crypto Charts

# ─── LOG ─────────────────────────────────────────────────────────────────────
logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)

# ─── FORWARD ─────────────────────────────────────────────────────────────────
async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.channel_post or update.message
    if not msg:
        return

    try:
        await context.bot.forward_message(
            chat_id=TARGET_CHAT_ID,
            from_chat_id=SOURCE_CHAT_ID,
            message_id=msg.message_id,
            message_thread_id=TARGET_TOPIC,
        )
        log.info(f"İletildi: mesaj #{msg.message_id}")
    except Exception as e:
        log.error(f"İletilemedi: {e}")

# ─── BAŞLAT ──────────────────────────────────────────────────────────────────
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(
        filters.Chat(SOURCE_CHAT_ID),
        forward_message
    ))
    log.info("Forward botu başladı ✅")
    app.run_polling(allowed_updates=["message", "channel_post"])

if __name__ == "__main__":
    main()
