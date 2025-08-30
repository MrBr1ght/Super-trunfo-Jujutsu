import tkinter as tk
from PIL import Image, ImageTk, ImageEnhance, ImageSequence
import os
import random

# Lista de cartas atualizada para PNG
cartas = [
    {"name": "Satoru Gojo", "poder": 120, "energia": 120, "habilidade": 120, "coragem": 120, "potencial": 180, "imagem": "Imagens/gojo.png", "raro": True},
    {"name": "Sukuna", "poder": 118, "energia": 119, "habilidade": 115, "coragem": 110, "potencial": 200, "imagem": "Imagens/sukuna.png", "raro": True},
    {"name": "Yuji Itadori", "poder": 90, "energia": 85, "habilidade": 80, "coragem": 95, "potencial": 120, "imagem": "Imagens/yuji.png", "imagem_buff": "Imagens/yuji_buff.png", "raro": False},
    {"name": "Toji Fushiguro", "poder": 115, "energia": 100, "habilidade": 118, "coragem": 110, "imagem": "Imagens/toji.png", "raro": False},
    {"name": "Kinji Hakari", "poder": 112, "energia": 110, "habilidade": 115, "coragem": 108, "potencial": 135, "imagem": "Imagens/hakari.png", "raro": False},
    {"name": "Yuta Okkotsu", "poder": 110, "energia": 105, "habilidade": 108, "coragem": 115, "potencial": 145, "imagem": "Imagens/yuta.png", "raro": False},
    {"name": "Maki Zenin", "poder": 100, "energia": 95, "habilidade": 110, "coragem": 105, "imagem": "Imagens/maki.png", "raro": False},
    {"name": "Toge Inumaki", "poder": 92, "energia": 90, "habilidade": 100, "coragem": 98, "potencial": 125, "imagem": "Imagens/toge.png", "raro": False},
    {"name": "Panda", "poder": 88, "energia": 85, "habilidade": 95, "coragem": 90, "potencial": 120, "imagem": "Imagens/panda.png", "raro": False},
    {"name": "Kento Nanami", "poder": 105, "energia": 100, "habilidade": 108, "coragem": 102, "potencial": 128, "imagem": "Imagens/nanami.png", "raro": False},
    {"name": "Aoi Todo", "poder": 110, "energia": 100, "habilidade": 105, "coragem": 110, "potencial": 132, "imagem": "Imagens/todo.png", "raro": False}
]

atributos = ["poder", "energia", "habilidade", "coragem"]

def sortear_carta():
    # Gojo e Sukuna aparecem menos vezes
    comuns = [c for c in cartas if not c["raro"]]
    raros = [c for c in cartas if c["raro"]]
    # 80% chance de comum, 20% de raro
    if random.random() < 0.2:
        return random.choice(raros)
    else:
        return random.choice(comuns)

class SuperTrunfoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Super Trunfo Jujutsu - Duelo")
        self.root.configure(bg="#8B0000")
        self.frame = tk.Frame(root, padx=20, pady=20, relief=tk.RIDGE, borderwidth=2, bg="#8B0000")
        self.frame.pack(padx=30, pady=30)

        self.label_img = tk.Label(self.frame, bg="#8B0000")
        self.label_img.pack()
        self.label_info = tk.Label(self.frame, font=("Arial", 14), bg="#8B0000", fg="white")
        self.label_info.pack(pady=10)

        self.label_result = tk.Label(self.frame, font=("Arial", 14, "bold"), bg="#8B0000", fg="yellow")
        self.label_result.pack(pady=10)

        self.label_placar = tk.Label(self.frame, font=("Arial", 12, "bold"), bg="#8B0000", fg="white")
        self.label_placar.pack(pady=5)

        self.label_rodada = tk.Label(self.frame, font=("Arial", 12, "bold"), bg="#8B0000", fg="white")
        self.label_rodada.pack(pady=5)

        self.btn_sortear = tk.Button(self.frame, text="Sortear Minhas Cartas", font=("Arial", 12, "bold"), bg="#B22222", fg="white", command=self.sortear_cartas)
        self.btn_sortear.pack(pady=10)

        self.atributo_var = tk.StringVar()
        self.atributo_menu = tk.OptionMenu(self.frame, self.atributo_var, *atributos)
        self.atributo_menu.config(font=("Arial", 12), bg="#B22222", fg="white")
        self.atributo_menu.pack(pady=5)
        self.btn_jogar = tk.Button(self.frame, text="Jogar", font=("Arial", 12, "bold"), bg="#B22222", fg="white", command=self.jogar)
        self.btn_jogar.pack(pady=10)
        self.btn_jogar.config(state=tk.DISABLED)

        self.minha_carta = None
        self.carta_adversario = None
        self.placar_jogador = 0
        self.placar_adversario = 0
        self.rodada = 1
        self.max_rodadas = 5
        self.vitorias_necessarias = 3
        self.carta_anterior = None
        self.yuji_buff = False
        self.yuji_buff_ativa = False
        self.sortear_cartas()
        self.atualizar_placar()
        self.atualizar_rodada()

    def sortear_cartas(self):
        self.carta_anterior = self.minha_carta
        self.minha_carta = sortear_carta()
        # Efeito especial: se sortear a mesma carta seguida, aumenta todos os status para 120
        if self.carta_anterior and self.minha_carta['name'] == self.carta_anterior['name']:
            for atributo in atributos:
                self.minha_carta[atributo] = 120
            self.label_result.config(text="Efeito ativado! Todos os status da carta aumentaram para 120.")
            self.yuji_buff_ativa = False
        # Efeito Yuji: se perdeu uma rodada com Yuji, próximo Yuji vem buffado
        elif self.yuji_buff and self.minha_carta['name'] == "Yuji Itadori":
            def mostrar_buff():
                self.minha_carta['poder'] = 115
                self.minha_carta['energia'] = 115
                self.minha_carta['habilidade'] = 110
                self.minha_carta['coragem'] = 118
                self.yuji_buff_ativa = True
                self.label_result.config(text="Efeito especial: Yuji Itadori está buffado!")
                self.yuji_buff = False
                self.mostrar_minha_carta()
            self.mostrar_gif_yuji_buff("Imagens/yuji_buff.gif", mostrar_buff)
            return
        else:
            self.label_result.config(text="")
            self.yuji_buff_ativa = False
        # Garante que a carta do adversário seja diferente
        while True:
            self.carta_adversario = sortear_carta()
            if self.carta_adversario != self.minha_carta:
                break
        self.mostrar_minha_carta()
        # Rodada especial: desabilita menu e força atributo
        if self.rodada == self.max_rodadas:
            self.atributo_var.set("potencial")
            self.atributo_menu.config(state="disabled")
            self.label_result.config(text="🌌 Ápice da batalha, o momento final chegou! 🌌\nRodada Especial: Potencial Liberado!\nAtributo em disputa: POTENCIAL LIBERADO", fg="#00BFFF")
        else:
            self.atributo_var.set("")
            self.atributo_menu.config(state="normal")
        self.btn_jogar.config(state=tk.NORMAL)
        self.atualizar_rodada()
        self.btn_sortear.config(state=tk.DISABLED)

    def mostrar_minha_carta(self):
        carta = self.minha_carta
        # Se Yuji estiver buffado, mostra imagem especial
        if carta['name'] == "Yuji Itadori" and self.yuji_buff_ativa and 'imagem_buff' in carta:
            imagem_path = carta['imagem_buff']
        else:
            imagem_path = carta['imagem']
        if os.path.exists(imagem_path):
            img = Image.open(imagem_path)
            if img.mode == "P":
                img = img.convert("RGB")
            img = img.resize((150, 150), Image.LANCZOS)
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(2.0)
            photo = ImageTk.PhotoImage(img)
            self.label_img.configure(image=photo)
            self.label_img.image = photo
            self.label_img.configure(text="")
        else:
            self.label_img.configure(image="", text=f"Imagem não encontrada: {os.path.abspath(imagem_path)}")
        info = f"Sua carta:\nNome: {carta['name']}\nPoder: {carta['poder']}\nEnergia: {carta['energia']}\nHabilidade: {carta['habilidade']}\nCoragem: {carta['coragem']}"
        self.label_info.config(text=info)

    def mostrar_gif_especial(self, gif_path, callback, gojo_vazio_roxo=False):
        self.gif_window = tk.Toplevel(self.root)
        self.gif_window.overrideredirect(True)
        self.gif_window.configure(bg="#000000")
        self.gif_window.geometry(f"400x300+{self.root.winfo_x()+100}+{self.root.winfo_y()+100}")
        self.gif_label = tk.Label(self.gif_window, bg="#000000")
        self.gif_label.pack(expand=True)
        if gojo_vazio_roxo:
            self.vazio_roxo_label = tk.Label(self.gif_window, text="Habilidade: Vazio Roxo!", font=("Arial", 22, "bold"), fg="#9400D3", bg="#000000")
            self.vazio_roxo_label.pack(pady=10)
        gif = Image.open(gif_path)
        frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA").resize((400,300))) for frame in ImageSequence.Iterator(gif)]
        def animate(idx=0):
            if idx < len(frames):
                self.gif_label.config(image=frames[idx])
                self.gif_window.after(60, animate, idx+1)
            else:
                self.gif_window.destroy()
                callback()
        animate()

    def mostrar_gif_yuji_buff(self, gif_path, callback):
        self.gif_window = tk.Toplevel(self.root)
        self.gif_window.overrideredirect(True)
        self.gif_window.configure(bg="#000000")
        self.gif_window.geometry(f"400x300+{self.root.winfo_x()+100}+{self.root.winfo_y()+100}")
        self.gif_label = tk.Label(self.gif_window, bg="#000000")
        self.gif_label.pack(expand=True)
        gif = Image.open(gif_path)
        frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA").resize((400,300))) for frame in ImageSequence.Iterator(gif)]
        def animate(idx=0):
            if idx < len(frames):
                self.gif_label.config(image=frames[idx])
                self.gif_window.after(60, animate, idx+1)
            else:
                self.gif_window.destroy()
                callback()
        animate()

    def mostrar_gif_gojo_vs_sukuna(self, gif_path, callback):
        self.gif_window = tk.Toplevel(self.root)
        self.gif_window.overrideredirect(True)
        self.gif_window.configure(bg="#000000")
        self.gif_window.geometry(f"400x300+{self.root.winfo_x()+100}+{self.root.winfo_y()+100}")
        self.gif_label = tk.Label(self.gif_window, bg="#000000")
        self.gif_label.pack(expand=True)
        gif = Image.open(gif_path)
        frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA").resize((400,300))) for frame in ImageSequence.Iterator(gif)]
        def animate(idx=0):
            if idx < len(frames):
                self.gif_label.config(image=frames[idx])
                self.gif_window.after(60, animate, idx+1)
            else:
                self.gif_window.destroy()
                callback()
        animate()

    def jogar(self):
        atributo = self.atributo_var.get()
        rodada_especial = (self.rodada == self.max_rodadas)
        gojo_vazio_roxo = (self.minha_carta['name'] == "Satoru Gojo" or self.carta_adversario['name'] == "Satoru Gojo")
        gojo_vs_sukuna = (self.minha_carta['name'] in ["Satoru Gojo", "Sukuna"] and self.carta_adversario['name'] in ["Satoru Gojo", "Sukuna"])
        def continuar_jogo():
            # ...código normal da rodada e especial...
            if rodada_especial:
                def mostrar_resultado():
                    # ...código do resultado especial...
                    nomes_especiais = ["Yuta Okkotsu", "Yuji Itadori", "Satoru Gojo", "Sukuna"]
                    nome_jogador = self.minha_carta['name']
                    nome_adv = self.carta_adversario['name']
                    valor_minha = self.minha_carta.get("potencial", None)
                    valor_adv = self.carta_adversario.get("potencial", None)
                    resultado_msg = "🌌 Ápice da batalha, o momento final chegou! 🌌\nRodada Especial: Potencial Liberado!\nAtributo em disputa: POTENCIAL LIBERADO\n"
                    if gojo_vazio_roxo:
                        resultado_msg += "\nHabilidade: Vazio Roxo!\n"
                    resultado = resultado_msg + f"Adversário: {nome_adv}\nAtributo escolhido: Potencial\n"
                    if nome_jogador in ["Toji Fushiguro", "Maki Zenin"] and nome_adv not in nomes_especiais:
                        resultado += "💥 Potencial Liberado! Você venceu todos com sua força bruta! 💥"
                        self.label_result.config(fg="#00FF00")
                        self.placar_jogador += 1
                    elif nome_adv in ["Toji Fushiguro", "Maki Zenin"] and nome_jogador not in nomes_especiais:
                        resultado += "💢 O adversário ativou Potencial Liberado e venceu todos! 💢"
                        self.label_result.config(fg="#FF3333")
                        self.placar_adversario += 1
                    elif nome_jogador == "Yuji Itadori" and nome_adv == "Sukuna":
                        resultado += "✨ Pela lógica do anime, Yuji Itadori vence Sukuna no Potencial Liberado! ✨"
                        self.label_result.config(fg="#00FF00")
                        self.placar_jogador += 1
                    elif valor_minha is not None and valor_adv is not None:
                        resultado += f"Seu valor: {valor_minha}\nValor do adversário: {valor_adv}\n"
                        if valor_minha > valor_adv:
                            resultado += "🔥 Você detonou o adversário nessa rodada! Parabéns! 🔥"
                            self.label_result.config(fg="#00FF00")
                            self.placar_jogador += 1
                        elif valor_minha < valor_adv:
                            resultado += "💢 O adversário foi superior nessa rodada! Não desista! 💢"
                            self.label_result.config(fg="#FF3333")
                            self.placar_adversario += 1
                            if nome_jogador == "Yuji Itadori":
                                self.yuji_buff = True
                        else:
                            resultado += "⚡ Empate eletrizante! Ambos mostraram força! ⚡"
                            self.label_result.config(fg="#FFD700")
                    else:
                        resultado += "Erro: Potencial Liberado não definido para um dos personagens."
                    self.label_result.config(text=resultado)
                    self.btn_jogar.config(state=tk.DISABLED)
                    self.atualizar_placar()
                    self.rodada += 1
                    self.verificar_fim_jogo()
                gif_path = "Imagens/gojo_vazio_roxo.gif" if gojo_vazio_roxo else "Imagens/efeito.gif"
                self.mostrar_gif_especial(gif_path, mostrar_resultado, gojo_vazio_roxo)
            else:
                valor_minha = self.minha_carta[atributo]
                valor_adv = self.carta_adversario[atributo]
                resultado = f"Adversário: {self.carta_adversario['name']}\nAtributo escolhido: {atributo.capitalize()}\nSeu valor: {valor_minha}\nValor do adversário: {valor_adv}\n"
                if valor_minha > valor_adv:
                    resultado += "🔥 Você detonou o adversário nessa rodada! Parabéns! 🔥"
                    self.label_result.config(fg="#00FF00")
                    self.placar_jogador += 1
                elif valor_minha < valor_adv:
                    resultado += "💢 O adversário foi superior nessa rodada! Não desista! 💢"
                    self.label_result.config(fg="#FF3333")
                    self.placar_adversario += 1
                    if self.minha_carta['name'] == "Yuji Itadori":
                        self.yuji_buff = True
                else:
                    resultado += "⚡ Empate eletrizante! Ambos mostraram força! ⚡"
                    self.label_result.config(fg="#FFD700")
                self.label_result.config(text=resultado)
                self.btn_jogar.config(state=tk.DISABLED)
                self.atualizar_placar()
                self.rodada += 1
                self.verificar_fim_jogo()
        # Se for Gojo vs Sukuna, mostra GIF antes de continuar
        if gojo_vs_sukuna:
            self.mostrar_gif_gojo_vs_sukuna("Imagens/gojo_vs_sukuna.gif", continuar_jogo)
        else:
            continuar_jogo()

    def atualizar_placar(self):
        self.label_placar.config(text=f"Placar: Você {self.placar_jogador} x {self.placar_adversario} Adversário")

    def atualizar_rodada(self):
        self.label_rodada.config(text=f"Rodada {self.rodada} de {self.max_rodadas}")

    def verificar_fim_jogo(self):
        # Se alguém atingir 3 vitórias, encerra imediatamente
        if self.placar_jogador >= self.vitorias_necessarias:
            self.label_result.config(text="🎉 INCRÍVEL! VOCÊ É O CAMPEÃO DO SUPER TRUNFO JUJUTSU! 🏆\nParabéns, sua estratégia foi lendária!", fg="#00FF00")
            self.root.after(1500, self.reiniciar_jogo)
            return
        elif self.placar_adversario >= self.vitorias_necessarias:
            self.label_result.config(text="💥 O ADVERSÁRIO VENCEU! 😱\nNão desista, tente novamente para mostrar seu poder!", fg="#FF3333")
            self.root.after(1500, self.reiniciar_jogo)
            return
        elif self.rodada > self.max_rodadas:
            if self.placar_jogador > self.placar_adversario:
                self.label_result.config(text="🎉 INCRÍVEL! VOCÊ É O CAMPEÃO DO SUPER TRUNFO JUJUTSU! 🏆\nParabéns, sua estratégia foi lendária!", fg="#00FF00")
            elif self.placar_jogador < self.placar_adversario:
                self.label_result.config(text="💥 O ADVERSÁRIO VENCEU! 😱\nNão desista, tente novamente para mostrar seu poder!", fg="#FF3333")
            else:
                self.label_result.config(text="⚡ EMPATE! Que duelo eletrizante! ⚡\nAmbos mostraram grande força!")
            self.root.after(1500, self.reiniciar_jogo)
            return
        else:
            self.btn_sortear.config(state=tk.NORMAL)

    def reiniciar_jogo(self):
        self.btn_jogar.config(state=tk.DISABLED)
        self.btn_sortear.config(state=tk.NORMAL)
        self.placar_jogador = 0
        self.placar_adversario = 0
        self.rodada = 1
        self.carta_anterior = None
        self.yuji_buff = False
        self.yuji_buff_ativa = False
        self.atributo_menu.config(state="normal")
        self.atualizar_placar()
        self.atualizar_rodada()

if __name__ == "__main__":
    root = tk.Tk()
    app = SuperTrunfoApp(root)
    root.mainloop()
