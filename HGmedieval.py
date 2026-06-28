import sys
import time
import random

# ==================== ATRIBUTOS GLOBAIS ====================
vida = 100          # 0 = morte
estresse = 0        # 100 = loucura
ouro = 0            # Riqueza acumulada (moedas)
itens = []          # Mochila de itens especiais
lian_vivo = True    # Aliado opcional
lian_confia = True  # Lealdade do aliado (pode ser abalada)

# Flags de rastro para finais
matou_dragao = False
fez_alianca = False
traiu_aliado = False
roubou_vila = False

# ==================== FUNÇÕES UTILITÁRIAS ====================
def pausa():
    input("\n🕯️ Pressione Enter para continuar...")

def mostrar_status():
    print(f"\n❤️ Vida: {vida}  |  🧠 Estresse: {estresse}  |  💰 Ouro: {ouro}")
    if itens:
        print(f"🎒 Itens: {', '.join(itens)}")
    if 'Lian' in itens:
        print("👥 Lian está com você.")

def morte(motivo=""):
    print(f"\n💀 {motivo}")
    print("Sua jornada termina na escuridão, sem glória e sem retorno.")
    print("F I M   D E   J O G O")
    sys.exit()

def loucura():
    print("\n🌀 As vozes e visões tomaram sua mente por completo.")
    print("Você vagueia pelas montanhas para sempre, sussurrando sobre dragões e traições.")
    print("FIM – Final: Loucura")
    sys.exit()

def ajustar_estresse(valor):
    global estresse
    estresse = max(0, min(100, estresse + valor))
    if estresse >= 100:
        loucura()

def curar(valor):
    global vida
    vida = min(100, vida + valor)

def ferir(valor, mensagem=None):
    global vida
    vida -= valor
    if mensagem:
        print(mensagem)
    if vida <= 0:
        morte("Seu corpo não resistiu aos ferimentos...")

def adicionar_item(item):
    if item not in itens:
        itens.append(item)
        print(f"📦 Adquirido: {item}")

def remover_item(item):
    if item in itens:
        itens.remove(item)

# ==================== CENAS ====================

def introducao():
    print("\n" + "="*50)
    print("   O  O U R O  D O  R E I  D R A G Ã O")
    print("="*50)
    print("\nO ano é sombrio. A praga cinzenta devora Corvália.")
    print("Sua irmã, Elara, está entre os enfermos, tossindo pétalas negras.")
    print("O conselho fala de uma única salvação: o ouro ígneo do Rei Dragão,")
    print("escondido na Montanha da Chama Eterna. Você, Arion, decide partir.")
    print("\nNa véspera da jornada, seu amigo Lian aparece à porta.")
    print("Ele insiste em acompanhá-lo. Lian é leal, mas frágil.")
    escolha = input("\nPermitir que Lian o acompanhe? (s/n): ").lower()
    if escolha == "s":
        adicionar_item("Lian")
        print("Lian sorri, aliviado. 'Não vou deixar você enfrentar isso sozinho.'")
    else:
        global lian_vivo
        lian_vivo = False
        print("Lian abaixa a cabeça. 'Entendo. Volte vivo, Arion.'")
    pausa()
    estrada_para_montanha()

def estrada_para_montanha():
    global vida, estresse
    mostrar_status()
    print("\nA Montanha da Chama Eterna se ergue ao longe. Três caminhos:")
    print("1) O Brejo dos Murmúrios – trilha antiga, evita guardas, mas mexe com a mente.")
    print("2) A Estrada do Rei – patrulhada por mercenários, porém mais rápida.")
    print("3) As Catacumbas Proibidas – túneis sob a montanha, dizem guardar segredos.")
    escolha = input("\nSua escolha (1/2/3): ")
    if escolha == "1":
        print("\nO brejo é coberto por névoa. Sussurros revelam seus medos mais profundos.")
        ajustar_estresse(20)
        if "Lian" in itens:
            print("Lian segura seu ombro. 'Continue, estou aqui.'")
        else:
            print("Você está sozinho. Os sussurros o chamam de fracassado.")
        print("Após horas de tormento, encontram uma flor luminescente que restaura 15 de vida.")
        curar(15)
        pausa()
        entrada_fortaleza()
    elif escolha == "2":
        print("\nA estrada é ladeada por carvalhos retorcidos. À frente, dois mercenários.")
        print("Eles exigem pagamento ou sangue.")
        print("1) Lutar")
        print("2) Pagar 30 moedas de ouro (você ainda não tem ouro, mas pode prometer)")
        print("3) Tentar negociar (exige carisma)")
        sub = input("Decisão (1/2/3): ")
        if sub == "1":
            print("Você enfrenta os mercenários. A luta é brutal.")
            ferir(25, "Você sofre cortes profundos (-25 vida).")
            if "Lian" in itens:
                print("Lian o ajuda a derrotá-los, mas se machuca.")
                ferir(10, "Lian perde 10 de vida.")
            ajustar_estresse(10)
            global matou_guardas
            matou_guardas = True
        elif sub == "2":
            print("Você promete pagamento futuro. Os mercenários riem, mas aceitam.")
            print("Deverá cumprir a promessa... ou não.")
            itens.append("dívida_mercenarios")
            ajustar_estresse(5)
        else:
            print("Você tenta argumentar que a praga ameaça todo o reino.")
            if random.random() < 0.5:
                print("Os mercenários se comovem e deixam você passar.")
            else:
                print("Eles não se importam. Você precisa lutar.")
                ferir(15, "Consegue escapar, mas não sem ferimentos (-15 vida).")
                ajustar_estresse(15)
        pausa()
        entrada_fortaleza()
    elif escolha == "3":
        print("\nAs catacumbas cheiram a morte antiga. Símbolos dracônicos cobrem as paredes.")
        print("Você encontra uma adaga de ébano com runas que brilham fracamente.")
        adicionar_item("adaga_runica")
        ajustar_estresse(10)
        print("No fundo, um afresco mostra o dragão e humanos em aliança ancestral.")
        print("Isso abala suas certezas: talvez o dragão não seja apenas um monstro.")
        pausa()
        entrada_fortaleza()
    else:
        print("Escolha inválida.")
        estrada_para_montanha()

def entrada_fortaleza():
    mostrar_status()
    print("\nA fortaleza do dragão é uma cicatriz negra na montanha.")
    print("A entrada principal é guardada por dois elementais de lava.")
    print("1) Usar furtividade para passar por uma fenda lateral.")
    print("2) Criar uma distração com os explosivos que você carrega (apenas se tiver 'polvora').")
    print("3) Atacar diretamente os guardiões.")
    if "adaga_runica" in itens:
        print("4) Sentir a adaga rúnica reagir – talvez ela possa acalmá-los.")
    escolha = input("\nComo proceder? ")
    if escolha == "1":
        print("Você se esgueira pelas sombras. A fenda é estreita, mas passa.")
        ferir(5, "Raspões na pedra (-5 vida).")
        pausa()
        corredores()
    elif escolha == "2":
        if "polvora" in itens:
            remover_item("polvora")
            print("Você arma uma explosão controlada. Os guardiões correm para o lado oposto.")
            pausa()
            corredores()
        else:
            print("Você não tem pólvora! A tentativa falha e os guardiões o veem.")
            print("Eles atacam com jatos de magma.")
            ferir(40, "Queimaduras graves (-40 vida). Você mal consegue entrar.")
            ajustar_estresse(20)
            pausa()
            corredores()
    elif escolha == "3":
        print("Você ergue sua espada contra criaturas de rocha viva.")
        ferir(30, "A luta é árdua (-30 vida).")
        if "Lian" in itens:
            print("Lian golpeia um ponto fraco e derruba um deles.")
            ferir(10, "Mas o amigo leva um golpe (-10 vida).")
        adicionar_item("essencia_igneja")  # Drop do elemental
        ajustar_estresse(15)
        pausa()
        corredores()
    elif escolha == "4" and "adaga_runica" in itens:
        print("A adaga vibra e emite uma melodia suave. Os elementais parecem confusos,")
        print("como se reconhecessem um artefato do seu mestre. Eles o deixam passar.")
        ajustar_estresse(-10)  # Alívio
        pausa()
        corredores()
    else:
        print("Opção inválida.")
        entrada_fortaleza()

def corredores():
    global lian_confia, lian_vivo
    mostrar_status()
    print("\nDentro da fortaleza, os corredores são um labirinto de tochas azuis.")
    print("Você ouve um choro abafado vindo de uma cela à esquerda.")
    print("À direita, uma escadaria desce para o que parece ser uma forja antiga.")
    print("1) Investigar a cela.")
    print("2) Descer para a forja.")
    print("3) Continuar direto para o grande salão.")
    escolha = input("Escolha: ")
    if escolha == "1":
        print("\nNa cela, uma figura encapuzada se encolhe. É um velho prisioneiro.")
        print("Ele diz ser um estudioso dos dragões e revela que o Rei Dragão, Vulkar,")
        print("já foi protetor dos homens, mas enlouqueceu após a morte de sua prole.")
        print("'Seu coração está partido. A chave de obsidiana pode abrir a câmara, mas")
        print("apenas um ato de compaixão verdadeira quebrará sua fúria.'")
        adicionar_item("chave_obsidiana")
        if "Lian" in itens:
            print("\nLian sussurra: 'Arion, ele parece sincero. Talvez não precisemos matá-lo.'")
            print("1) Libertar o estudioso (ele pode ajudar, mas gasta tempo).")
            print("2) Agradecer e seguir em frente.")
            sub = input("Decisão: ")
            if sub == "1":
                print("Você solta o velho. Ele entrega um amuleto de proteção draconiana.")
                adicionar_item("amuleto_draconico")
                print("'Que Vulkar veja sua bondade.' O velho foge pelos túneis.")
                ajustar_estresse(-15)
            else:
                print("Você agradece e parte. O velho fica para trás, resignado.")
        pausa()
        salao_tesouro()
    elif escolha == "2":
        print("\nA forja ancestral ainda emana calor. Sobre a bigorna, uma espada curta")
        print("forjada com escamas de dragão repousa. Ao lado, um bilhete:")
        print("'Para meus filhos que virão depois.'")
        print("Você pode pegar a espada, mas sente que está profanando um túmulo.")
        print("1) Pegar a espada (aumenta força, mas aumenta estresse).")
        print("2) Deixá-la em respeito (ganha clareza mental).")
        sub = input("Decisão: ")
        if sub == "1":
            adicionar_item("espada_draconica")
            ajustar_estresse(25)
            print("A espada é leve e mortal. Mas você sente um peso na consciência.")
        else:
            print("Você deixa a espada. Uma brisa quente passa, como um agradecimento.")
            ajustar_estresse(-20)
        pausa()
        salao_tesouro()
    elif escolha == "3":
        ajustar_estresse(10)
        print("Você segue direto, mas a ansiedade aumenta por não saber o que há nas outras salas.")
        pausa()
        salao_tesouro()
    else:
        print("Inválido.")
        corredores()

def salao_tesouro():
    global vida, estresse, ouro, matou_dragao, fez_alianca, traiu_aliado
    mostrar_status()
    print("\nO salão principal é uma caverna colossal iluminada por rios de lava.")
    print("No centro, repousando sobre uma montanha de moedas e gemas, está Vulkar,")
    print("o Rei Dragão. Escamas rubras, olhos fechados, mas uma aura de tristeza")
    print("infinita emana dele. Ao lado, uma ninhada de ovos petrificados...")
    print("\nVocê sente que este é o momento decisivo.")
    print("1) Tentar pegar o ouro sorrateiramente (furtividade).")
    print("2) Atacar o dragão enquanto dorme (combate).")
    print("3) Acordá-lo e tentar dialogar (diplomacia).")
    if "amuleto_draconico" in itens:
        print("4) Usar o amuleto do estudioso para se aproximar de forma mística.")
    escolha = input("\nAção final: ")
    
    if escolha == "1":  # Furtividade
        if "espada_draconica" in itens or "adaga_runica" in itens:
            bonus = True
        else:
            bonus = False
        if bonus and "Lian" in itens:
            print("Com a ajuda de Lian e sua arma especial, você quase não faz barulho.")
            print("Enche sacos com 300 moedas de ouro encantado!")
            ouro = 300
        elif bonus:
            print("Você é silencioso, mas ao encher o saco, o metal range.")
            print("Vulkar abre um olho...")
            ferir(20, "Um sopro de fumaça ardente o queima (-20 vida).")
            ouro = 100
            ajustar_estresse(30)
        else:
            print("Você derruba um capacete de osso. O estrondo ecoa!")
            print("O dragão desperta furioso.")
            ferir(50, "A cauda o atinge violentamente (-50 vida).")
            ajustar_estresse(40)
            ouro = 50
        # Consequência: fuga sem resolver nada
        if vida > 0:
            print("Você consegue fugir do salão, ofegante, com o ouro que pôde carregar.")
            pausa()
            final_ladrao_maldito()
        else:
            morte("O dragão termina o serviço.")
    
    elif escolha == "2":  # Combate
        print("Você ergue sua arma e avança contra a fera adormecida.")
        if "espada_draconica" in itens:
            print("A espada draconica brilha! Você atinge o ponto fraco da garganta.")
            print("Vulkar urra de dor, mas contra-ataca com fúria.")
            ferir(40, "Chamas o envolvem (-40 vida).")
            if "amuleto_draconico" in itens:
                print("O amuleto cria um escudo que absorve parte do dano (+10 vida).")
                curar(10)
            print("Com um golpe final, você crava a espada no coração do dragão.")
            matou_dragao = True
            ouro = 500
            ajustar_estresse(50)
            if "Lian" in itens:
                print("Lian olha para você, horrorizado. 'Você o matou... ele estava sofrendo.'")
                lian_confia = False
        else:
            print("Sua arma comum mal arranha as escamas. Vulkar desperta totalmente.")
            ferir(70, "O sopro de fogo é devastador (-70 vida).")
            if vida <= 0:
                morte("Você é consumido pelas chamas.")
            # Sobrevive mas foge sem matar
            print("Gravemente ferido, você foge enquanto o dragão destrói o salão.")
            ouro = 20
            ajustar_estresse(60)
        pausa()
        final_heroi_tragico()
    
    elif escolha == "3":  # Diálogo
        print("Você se aproxima lentamente, de mãos abertas.")
        print("'Vulkar! Acorde, ó Rei das Chamas. Preciso falar.'")
        print("O dragão abre os olhos, pupilas verticais faiscando. 'Humano... ousa?'")
        print("1) Pedir o ouro em troca de ajudá-lo a lidar com a perda dos filhotes.")
        print("2) Implorar misericórdia, contando sobre a praga.")
        print("3) Exigir o ouro em nome da justiça (postura agressiva).")
        sub = input("Como argumentar? ")
        if sub == "1":
            print("Você se senta ao lado dos ovos petrificados e fala sobre perda.")
            if "adaga_runica" in itens or "chave_obsidiana" in itens:
                print("A adaga/chave rúnica brilha, sintonizando com a energia do dragão.")
                print("Vulkar baixa a cabeça. 'Nunca ninguém entendeu minha dor.'")
                print("Ele sopra uma chama azul sobre você, curando suas feridas.")
                curar(50)
                ajustar_estresse(-40)
                print("'Leve o ouro necessário. E volte para que eu não fique só.'")
                ouro = 400
                fez_alianca = True
            else:
                print("Sem um artefato que comprove sua ligação, Vulkar desconfia.")
                print("Ele permite que você leve um pouco de ouro, mas exige que vá embora.")
                ouro = 150
                ajustar_estresse(-10)
        elif sub == "2":
            print("Você conta sobre Elara e a praga. Lágrimas correm em seu rosto.")
            print("Vulkar fecha os olhos. 'Dor eu entendo. Leve 200 moedas. Não cure apenas sua irmã, cure seu povo.'")
            ouro = 200
            ajustar_estresse(-20)
            fez_alianca = True
        elif sub == "3":
            print("Você grita exigindo o tesouro. Vulkar ruge, ofendido.")
            ferir(60, "Um golpe de garra quase o parte ao meio (-60 vida).")
            if vida <= 0:
                morte("Sua arrogância foi seu fim.")
            print("Você foge humilhado, com apenas um punhado de moedas.")
            ouro = 30
            ajustar_estresse(40)
        else:
            print("Sua hesitação irrita o dragão. Ele ruge e você foge.")
            ouro = 10
            ajustar_estresse(30)
        pausa()
        final_redentor() if fez_alianca else final_ladrao_maldito()
    
    elif escolha == "4" and "amuleto_draconico" in itens:
        print("O amuleto projeta uma imagem de um dragão ancião saudando Vulkar.")
        print("Ele desperta pacificamente. 'Quem trouxe o símbolo de meu mentor?'")
        print("Você explica sua missão. Vulkar reconhece sua pureza.")
        print("Ele sopra uma chama curativa que enche seu corpo de vigor.")
        curar(100)
        ajustar_estresse(-50)
        print("'Leve o quanto precisar. E saiba que a verdadeira riqueza é a compaixão.'")
        ouro = 600
        fez_alianca = True
        pausa()
        final_redentor()
    else:
        print("Inválido.")
        salao_tesouro()

def final_redentor():
    print("\n🌟 Você retorna a Corvália não apenas com ouro, mas com uma nova sabedoria.")
    print("A praga é curada. Elara corre para seus braços.")
    if "Lian" in itens and lian_confia:
        print("Lian sorri. 'Você fez a coisa certa, amigo.'")
    print("O Rei Dragão se torna um aliado silencioso, e a região prospera.")
    print("F I M  –  Final: O Pacificador")
    sys.exit()

def final_heroi_tragico():
    print("\n⚔️ Você volta para casa coberto de cinzas e sangue.")
    print("A vila recebe o ouro, mas sussurra sobre o preço pago.")
    if matou_dragao:
        print("Vulkar está morto. Você o matou, mas seu espírito atormenta seus sonhos.")
    if "Lian" in itens and not lian_confia:
        print("Lian se afasta de você. 'Não reconheço mais o amigo que partiu.'")
    print("Você salvou sua irmã, mas perdeu parte de si mesmo.")
    print("F I M  –  Final: O Herói Manchado")
    sys.exit()

def final_ladrao_maldito():
    global roubou_vila
    print("\n💰 Você tem o ouro, mas o modo como o obteve o corrói.")
    if ouro >= 200:
        print("Sua irmã é curada, porém você não consegue olhá-la nos olhos.")
    else:
        print("O ouro não é suficiente. Elara morre em seus braços enquanto você chora.")
        print("Desesperado, você abandona a vila e passa a roubar para sobreviver.")
        roubou_vila = True
    if estresse > 80:
        print("As vozes não o deixam em paz. Você se torna um ermitão amargurado.")
    print("F I M  –  Final: O Ladrão Amaldiçoado")
    sys.exit()

# ==================== INÍCIO DO JOGO ====================
if __name__ == "__main__":
    introducao()
