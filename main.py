
import discord
from discord.ext import commands
import os

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

class Formulario(discord.ui.Modal, title="Recrutamento PMESP"):
    nick = discord.ui.TextInput(
        label="Nick no jogo",
        placeholder="Digite seu nick"
    )

    rg = discord.ui.TextInput(
        label="RG do jogo",
        placeholder="Digite seu RG"
    )

    genero = discord.ui.TextInput(
        label="Gênero",
        placeholder="Masculino ou feminino"
    )

    idade = discord.ui.TextInput(
        label="Idade",
        placeholder="Digite sua idade"
    )

    level = discord.ui.TextInput(
        label="Level",
        placeholder="Digite seu level"
    )

    async def on_submit(self, interaction):
        embed = discord.Embed(
            title="🚔 NOVA CANDIDATURA",
            color=discord.Color.dark_blue()
        )

        embed.add_field(name="Nick", value=self.nick.value)
        embed.add_field(name="RG", value=self.rg.value)
        embed.add_field(name="Gênero", value=self.genero.value)
        embed.add_field(name="Idade", value=self.idade.value)
        embed.add_field(name="Level", value=self.level.value)

        await interaction.response.send_message(
            "Sua primeira etapa foi registrada!",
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
        description=(
            "**CENTRAL DE RECRUTAMENTO**\n\n"
            "Deseja ingressar na Força Tática?\n"
            "Clique abaixo e inicie sua candidatura."
        ),
        color=discord.Color.dark_blue()
    )

    embed.set_footer(text="FORÇA TÁTICA • PMESP")

    await interaction.response.send_message(
        embed=embed,
        view=Painel()
    )

token = os.getenv("DISCORD_TOKEN")

if token:
    bot.run(token)
else:
    print("Configure o DISCORD_TOKEN para iniciar o bot.")

