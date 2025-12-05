from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from SONALI import app
from config import BOT_USERNAME
from SONALI.utils.errors import capture_err
import httpx 
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

start_txt = """
◇ ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ʀᴇᴘᴏ ʜᴜʙ ◇

☆ ʀᴇᴘᴏ ɴᴀʜɪ ʜᴀɪ ʙʜᴀɪ ☆

❖ || @zeni_og ||
 
♡ 𝟸𝟺x𝟽 ɴᴏ ʟᴀɢ ᴀɴᴅ ᴀᴅᴅ ғʀᴇᴇ ᴍᴜsɪᴄ
 
"""




@app.on_message(filters.command("repo"))
async def start(_, msg):
    buttons = [
        [ 
          InlineKeyboardButton("𝗔ᴅᴅ ᴍᴇ 𝗠ᴀʙʏ", url=f"https://t.me/{BOT_USERNAME}?startgroup=true")
        ],
        [
          InlineKeyboardButton("ᴘғᴘ sᴛᴏʀᴇ", url="https://t.me/pfpstore1"),
          InlineKeyboardButton("ᴍʏ ᴍᴀsᴛᴇʀ", url="https://t.me/about_zenuu"),
          ],
               [
                InlineKeyboardButton("ʜxʜ ʙᴏᴛs", url=f"https://t.me/hxh_bot_support"),
],
[
InlineKeyboardButton("ᴍᴀɪɴ ʙᴏᴛ", url=f"https://t.me/zenitsu_music_xbot"),

        ]]
    
    reply_markup = InlineKeyboardMarkup(buttons)
    
    await msg.reply_photo(
        photo="https://files.catbox.moe/pid9tk.jpg",
        caption=start_txt,
        reply_markup=reply_markup
    )
