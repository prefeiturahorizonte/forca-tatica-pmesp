import os
import threading
from flask import Flask
import discord
from discord.ext import commands

app = Flask(__name__)

@app.route("/")
def home():
    return "FORÇA TÁTICA PMESP - BOT ONLINE", 200

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

CANAL_RECRUTAMENTO = 1576226684846477334

class Formulario(discord.ui.Modal, title="Recrutamento PMESP"):
    nick = discord.ui.TextInput(label="Nick no jogo")
    rg = discord.ui.TextInput(label="RG do jogo")
    genero = discord.ui.TextInput(label="Gênero")
    idade = discord.ui.TextInput(label="Idade")
    level = discord.ui.TextInput(label="Level")

    async def on_submit(self, interaction):
        embed = discord.Embed(
            title="🚔 NOVA CANDIDATURA",
            color=discord.Color.dark_blue()
        )
        for nome, resposta in [
            ("Nick", self.nick.value),
            ("RG", self.rg.value),
            ("Gênero", self.genero.value),
            ("Idade", self.idade.value),
            ("Level", self.level.value)
        ]:
            embed.add_field(name=nome, value=resposta, inline=False)

        canal = interaction.client.get_channel(CANAL_RECRUTAMENTO)
        if canal is None:
            try:
                canal = await interaction.client.fetch_channel(CANAL_RECRUTAMENTO)
            except discord.NotFound:
                await interaction.response.send_message(
                    "Erro: canal de recrutamento não encontrado.",
                    ephemeral=True
                )
                return
            except discord.Forbidden:
                await interaction.response.send_message(
                    "Erro: permissão insuficiente para enviar ao canal.",
                    ephemeral=True
                )
                return
            except discord.HTTPException:
                await interaction.response.send_message(
                    "Erro ao enviar inscrição. Tente novamente.",
                    ephemeral=True
                )
                return

        try:
            await canal.send(embed=embed)
        except discord.Forbidden:
            await interaction.response.send_message(
                "Erro: permissão insuficiente para enviar ao canal.",
                ephemeral=True
            )
            return
        except discord.HTTPException:
            await interaction.response.send_message(
                "Erro ao enviar inscrição. Tente novamente.",
                ephemeral=True
            )
            return

        await interaction.response.send_message(
            "Sua inscrição foi recebida!",
            ephemeral=True
        )

class Painel(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="INICIAR RECRUTAMENTO",
        emoji="📋",
        style=discord.ButtonStyle.primary,
        custom_id="iniciar_recrutamento"
    )
    async def iniciar(self, interaction, button):
        await interaction.response.send_modal(Formulario())

@bot.event
async def on_ready():
    bot.add_view(Painel())
    await bot.tree.sync()
    print(f"Bot conectado: {bot.user}")

@bot.tree.command(
    name="recrutamento",
    description="Publica o painel de recrutamento"
)
async def recrutamento(interaction):
    embed = discord.Embed(
        title="🚔 FORÇA TÁTICA PMESP",
        description="Clique abaixo para iniciar sua candidatura.",
        color=discord.Color.dark_blue()
    )
    await interaction.response.send_message(
        embed=embed,
        view=Painel()
    )

def iniciar_bot():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN não configurado")
    bot.run(token)

threading.Thread(target=iniciar_bot, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
