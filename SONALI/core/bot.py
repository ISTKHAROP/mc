from pyrogram import Client, errors
from pyrogram.enums import ChatMemberStatus
import config
from ..logging import LOGGER


class RAUSHAN(Client):
    def __init__(self):
        LOGGER(__name__).info("Starting Bot...")
        super().__init__(
            name="SONALI",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=config.BOT_TOKEN,
            in_memory=True,
            max_concurrent_transmissions=7,
        )

    async def start(self):
        await super().start()

        # Basic bot info
        self.id = self.me.id
        self.name = self.me.first_name + (" " + self.me.last_name if self.me.last_name else "")
        self.username = self.me.username
        self.mention = self.me.mention

        # Send startup message to log group/channel
        try:
            await self.send_message(
                chat_id= "@zenitsu_xsupport",
                text=(
                    f"<u><b>» {self.mention} ʙᴏᴛ sᴛᴀʀᴛᴇᴅ :</b></u>\n\n"
                    f"🆔 ID : <code>{self.id}</code>\n"
                    f"👤 Name : {self.name}\n"
                    f"🔗 Username : @{self.username}"
                ),
            )
            LOGGER(__name__).info("Startup message sent successfully.")
        except (errors.ChannelInvalid, errors.PeerIdInvalid):
            LOGGER(__name__).error(
                "Bot failed to access the log group/channel. "
                "Make sure you've added your bot to the log group/channel."
            )
        except Exception as ex:
            LOGGER(__name__).error(
                f"Bot failed to access the log group/channel.\nReason: {type(ex).__name__} - {ex}"
            )

        # Verify admin rights in the log channel/group (optional check)
        try:
            chat_member = await self.get_chat_member(int(config.LOGGER_ID), self.id)
            if chat_member.status != ChatMemberStatus.ADMINISTRATOR:
                LOGGER(__name__).error(
                    "Please promote your bot as an admin in your log group/channel."
                )
        except errors.ChatAdminRequired:
            LOGGER(__name__).error("Bot is not admin in the log channel/group.")
        except errors.ChatWriteForbidden:
            LOGGER(__name__).error("Bot cannot send messages to the log channel/group.")
        except Exception as e:
            LOGGER(__name__).warning(f"Logger check skipped: {e}")

        LOGGER(__name__).info(f"Music Bot Started as {self.name} (@{self.username})")

    async def stop(self):
        await super().stop()
        LOGGER(__name__).info("Bot stopped successfully.")
