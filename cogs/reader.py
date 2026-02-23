import discord
from discord.ext import commands
from config.loader import Config


class RoleTracker(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        config = Config()

        self.tracked_roles = [
            int(role_id.strip())
            for role_id in config.tracked_roles.split(",")
        ]

        self.log_channel_id = int(config.log_channel)

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return

        # Si le bot est mentionné
        if self.bot.user in message.mentions:
            await message.reply(
                "Miaou !",
                mention_author=False
            )

        # Vérification des rôles trackés
        mentioned_role_ids = [role.id for role in message.role_mentions]

        for role_id in self.tracked_roles:
            if role_id in mentioned_role_ids:
                log_channel = self.bot.get_channel(self.log_channel_id)

                if log_channel:
                    embed = discord.Embed(
                        title="🔔 Rôle mentionné",
                        color=discord.Color.orange()
                    )

                    embed.add_field(
                        name="Rôle",
                        value=f"<@&{role_id}>",
                        inline=False
                    )
                    embed.add_field(
                        name="Auteur",
                        value=message.author.mention,
                        inline=True
                    )
                    embed.add_field(
                        name="Salon",
                        value=message.channel.mention,
                        inline=True
                    )
                    embed.add_field(
                        name="Message",
                        value=message.content,
                        inline=False
                    )

                    await log_channel.send(embed=embed)

                break


async def setup(bot: commands.Bot):
    await bot.add_cog(RoleTracker(bot))
