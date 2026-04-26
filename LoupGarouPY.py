import random

# Variables utiles plus tard :

choix = ""
loup_garou = "Aucun"
loup_garou_blanc = "Aucun"
sorciere_victime = "Aucun"

# INTRO :

while choix != "QUITTER" :
    print("LOUP-GAROU REMIX\n\nBienvenue, joueur, maître du jeu !\n\nMenu :\n | CARTES | JOUER | QUITTER |\n")
    choix = input("Saisir le nom du menu : \n").upper()

# Menu cartes :

    carte = 50
    if choix == "CARTES" :
        print("\n | CARTES | \n\n | 1.MAIRE | \n | 2.PETITE-FILLE | \n | 3.VILLAGEOIS | \n | 4.VILLAGEOIS RÉSISTANT | \n | 5.CHASSEUR | \n | 6.LOUP-GAROU-BAVARD | \n | 7.DICTATEUR | \n | 8.LOUP-GAROU |\n | 9.ANGE | \n | 10.HÉRITIER | \n | 11.KAMIKAZE  | \n | 12.CUPIDON  | \n | 13.CHAPERON-ROSE  | \n | 14.VOLEUR  | \n | 15.ANCIEN-DU-VILLAGE | \n | 16.LOUP-GAROU-NOIR  | \n | 17.ENFANT-SAUVAGE| \n | 18.CHIEN-LOUP  | \n | 19.VOYANTE-D'AURA  | \n | 20.VOYANTE | \n | 21.SORCIÈRE  | \n | 22.LOUP-GAROU-VOYANT  | \n | 23.LOUP-GAROU-BLANC  | \n | 24.LOUP-GAROU-INFECT  | \n | 25.GARDE | \n | 26.NÉCROMANCIEN | \n | 0.MENU |")
        while carte != 0 :
            try:
                carte = int(input("\n\nChoisir la valeur de la carte pour avoir des informations ou resaisir un menu : "))
            except ValueError:
                print(" | ERREUR | Veuillez saisir un nombre.")
                continue
    
# Wiki Cartes :
    
            if carte == 1 :
                print("\n\n | MAIRE |\n --> Rôle : Neutre  \nLa carte 'MAIRE' est attribuée lors du premier jour par un vote des habitants, la personne qui obtient ce rôle est alors élue, s'il y a égalité lors du passage des votes pour éliminer les loups, son devoir est alors de trancher l'issue du vote.")
            elif carte == 2 :
                print("\n\n | PETITE-FILLE |\n --> Rôle : Villageois  \nLa carte 'PETITE-FILLE' fait référence à une enfant qui serait insomniaque, elle se réveille donc (uniquement durant l'appel des loups) et observe discrètement les loups-garous. La petite-fille ne peut se faire passer pour un loup que si le loup-voyant est présent dans la partie, sinon, elle doit se faire discrète.")
            elif carte == 3 :
                print("\n\n | VILLAGEOIS |\n --> Rôle : Villageois  \nLa carte 'VILLAGEOIS' est la carte par défaut, elle n'a pas de pouvoir particulier mais son but est d'éliminer les loups, un rôle simple en apparence mais le manque d'information et de confiance nous pousse à devenir de réels détectives. Observer les réactions, écouter les bruits et analyser les comportements sont les clés du succès.")
            elif carte == 4 :
                print("\n\n | VILLAGEOIS-RÉSISTANT |\n --> Rôle : Villageois  \nLa carte 'VILLAGEOIS-RÉSISTANT' possède la particularité de pouvoir participer à un dernier vote à l'aide de ses gestes uniquement, les agonisants ne parlent pas, son but est d'éliminer les loups, un rôle simple en apparence mais le manque d'information et de confiance nous pousse à devenir de réels détectives. Observer les réactions, écouter les bruits et analyser les comportements sont les clés du succès.")
            elif carte == 5 :
                print("\n\n | CHASSEUR |\n --> Rôle : Villageois  \nLa carte 'CHASSEUR' possède la particularité lors de son élimination de pouvoir utiliser la dernière balle dans son fusil pour tirer sur quelqu'un de son choix et l'emporter avec lui dans sa tombe, son but est d'éliminer les loups, un rôle simple en apparence mais le manque d'information et de confiance nous pousse à devenir de réels détectives. Observer les réactions, écouter les bruits et analyser les comportements sont les clés du succès.")
            elif carte == 6 :
                print("\n\n | LOUP-GAROU-BAVARD |\n --> Rôle : Loup-garou  \nLa carte 'LOUP-GAROU-BAVARD' : son but est d'éliminer les villageois, hélas ce loup est lié à une malédiction, à l'aube des jours, un mot simple sera prononcé par le maître du jeu, s'il veut survivre il devra prononcer ce mot avant la tombée de la nuit. Pour ne pas se faire démasquer il est conseillé de camoufler les mots dans d'autres : 'loup' -> 'loupé', cependant, il faut que le maître du jeu puisse clairement l'entendre, car sinon, en cas d'hésitation, c'est la mort.")
            elif carte == 7 :
                print("\n\n | DICTATEUR |\n --> Rôle : Villageois  \nLa carte 'DICTATEUR' possède la particularité d'être folle du pouvoir, elle veut devenir maire, mais le jeu ne semble pas le favoriser pour le vote, lui il le pense autrement, il peut décider de prendre les devants une fois dans la partie et de prendre le contrôle du vote du village et de tuer une personne, s'il a raison, il s'empare donc du rôle de maire, mais s'il s'avère avoir tort, il se tire sa propre balle et meurt frustré d'avoir gâché un vote du village.")
            elif carte == 8 :
                print("\n\n | LOUP-GAROU |\n --> Rôle : Loup-Garou  \nLa carte 'LOUP-GAROU' est reconnue comme étant la plus connue de tous, l'ennemi n°1 ! Son but est d'éliminer les villageois, elle n'a aucun pouvoir spécial mis à part le fait de tuer la nuit avec ses confrères, il doit donc trouver les rôles spéciaux ainsi que les potentiels traîtres.")
            elif carte == 9 :
                print("\n\n | ANGE |\n --> Rôle : Villageois/Neutre  \nLa carte 'ANGE' possède la particularité de pouvoir terminer la partie en 1 tour, en effet, son but est de se faire éliminer par le vote du village le premier jour, s'il réussit, c'est alors la fin de la partie, sinon il devient alors un simple villageois pour les tours suivants.")
            elif carte == 10 :
                print("\n\n | HÉRITIER |\n --> Rôle : Villageois/Neutre/Loup-garou  \nLa carte 'HÉRITIER' se comporte tel un villageois jusqu'au premier mort, il prendra alors le rôle de cette première carte. (En cas de plusieurs premiers morts annoncés lors du premier tour, l'héritier prendra la première énumérée par le maître du jeu.)")
            elif carte == 11 :
                print("\n\n | KAMIKAZE |\n --> Rôle : Villageois  \nLa carte 'KAMIKAZE' possède la particularité de pouvoir révéler sa carte en plein jour, à tout le monde et de tuer quelqu'un en échange de sa vie, son sacrifice ne se comptabilise pas comme le vote du village, le village pourra donc éliminer une personne supplémentaire quand même.")
            elif carte == 12 :
                print("\n\n | CUPIDON |\n --> Rôle : Villageois  \nLa carte 'CUPIDON' possède le pouvoir unique de pouvoir lier deux personnes jusqu'à la fin de la partie avec un amour inconditionnel, si l'un se donne la mort l'autre se suicidera par chagrin, il peut gagner la partie avec les villageois ou si le couple survit, sinon il se comporte tel un villageois, un rôle simple en apparence mais le manque d'information et de confiance nous pousse à devenir de réels détectives. Observer les réactions, écouter les bruits, analyser les comportements et protéger votre couple sont les clés du succès.")
            elif carte == 13 :
                print("\n\n | CHAPERON-ROSE |\n --> Rôle : Villageois  \nLa carte 'CHAPERON-ROSE' est différente du conte du petit chaperon rouge, en effet comparé au conte, tant que le couple désigné par Cupidon est en vie, les loups ne peuvent pas la tuer, sinon elle agit tel un villageois, un rôle simple en apparence mais le manque d'information et de confiance nous pousse à devenir de réels détectives. Observer les réactions, écouter les bruits et analyser les comportements sont les clés du succès.")
            elif carte == 14 :
                print("\n\n | VOLEUR |\n --> Rôle : Villageois/Neutre/Loup-Garou  \nLa carte 'VOLEUR' est un peu comme un booster Pokémon, au début de la première nuit, le voleur vole la carte d'un de ses camarades imposant ainsi le rôle de villageois à celui-ci, le voleur récupère donc la carte du volé ainsi que son rôle, il faut donc porter attention à la réaction des joueurs lors de la lecture de leurs cartes pour ne pas être déçu.")
            elif carte == 15 :
                print("\n\n | ANCIEN-DU-VILLAGE |\n --> Rôle : Villageois  \nLa carte 'ANCIEN-DU-VILLAGE' possède la particularité de pouvoir résister à une attaque provenant des loups, mais cela n'affecte pas la potion meurtrière de la sorcière, le vote du village, etc. Il est amené à jouer tel un villageois, son but est d'éliminer les loups, un rôle simple en apparence mais le manque d'information et de confiance nous pousse à devenir de réels détectives. Observer les réactions, écouter les bruits et analyser les comportements sont les clés du succès.")
            elif carte == 16 :
                print("\n\n | LOUP-GAROU-NOIR |\n --> Rôle : Loup-Garou  \nLa carte 'LOUP-GAROU-NOIR' a la capacité de pouvoir transformer un villageois en loup la nuit après sa mort. Son but est d'éliminer les villageois.")
            elif carte == 17 :
                print("\n\n | ENFANT-SAUVAGE |\n --> Rôle : Neutre/Villageois/Loup-Garou  \nLa carte 'ENFANT-SAUVAGE' est un enfant rancunier qui agit par mimétisme, il choisit en début de partie de suivre un adulte qui influencera son équipe, si son partenaire est un loup, il devient alors loup (mais il ne se réveille pas avec eux la nuit), si son partenaire est villageois, alors il devient villageois (il ne bénéficie pas des rôles spéciaux de son partenaire), si son partenaire est neutre, il doit tout faire pour le faire gagner. Son but est donc d'influencer les votes en faveur de son parent le jour.")
            elif carte == 18 :
                print("\n\n | CHIEN-LOUP |\n --> Rôle : Loup-Garou/Villageois  \nLa carte 'CHIEN-LOUP' permet à son utilisateur de choisir s'il veut devenir villageois ou loup-garou, c'est à lui de choisir sa stratégie.")
            elif carte == 19 :
                print("\n\n | VOYANTE-D'AURA |\n --> Rôle : Villageois  \nLa carte 'VOYANTE-D'AURA' est la version plus stratégique de la voyante, la voyante a la capacité de pouvoir voir la carte d'un joueur choisi, mais la voyante d'aura ne peut voir que l'aura positive ou négative, les rôles uniquement villageois sont considérés comme positifs, mais les rôles pouvant être neutres ou loup-garous (même s'ils sont villageois) seront considérés comme aura négative. C'est un pouvoir puissant mais à double tranchant, cela a pour risque de voter l'ange ou encore le simple villageois ayant obtenu la carte du voleur.")
            elif carte == 20 :
                print("\n\n | VOYANTE |\n --> Rôle : Villageois  \nLa carte 'VOYANTE' a la capacité de pouvoir voir la carte d'un joueur choisi chaque nuit.")
            elif carte == 21 :
                print("\n\n | SORCIÈRE |\n --> Rôle : Villageois  \nLa carte 'SORCIÈRE' est un rôle à double tranchant, elle possède deux potions à usage unique, une potion de vie, et une potion de mort, ces potions peuvent être utilisées pendant la nuit, (utiliser les deux en une nuit reste possible) mais une fois utilisées on ne peut plus revenir en arrière, ces actions peuvent être décisives pour la partie.")
            elif carte == 22 :
                print("\n\n | LOUP-GAROU-VOYANT |\n --> Rôle : Loup-Garou  \nLa carte 'LOUP-GAROU-VOYANT' se comporte tel un loup-garou mais avec la possibilité de pouvoir regarder la carte d'un joueur une fois dans la partie, très utile pour détecter les traîtres.")
            elif carte == 23 :
                print("\n\n | LOUP-GAROU-BLANC |\n --> Rôle : Neutre  \nLa carte 'LOUP-GAROU-BLANC' est un loup-garou qui n'agit pas dans l'intérêt de ses confrères, son but est de finir la partie seul, pour cela, il possède la capacité de pouvoir tuer un loup chaque nuit, il doit donc manipuler les loups-garous pour arriver à ses fins et ainsi finir par les tuer. (Il est conseillé de ne pas tuer les loups-garous dès le début sous peine de se retrouver seul face aux villageois.)")
            elif carte == 24 :
                print("\n\n | LOUP-GAROU-INFECT |\n --> Rôle : Loup-Garou  \nLa carte 'LOUP-GAROU-INFECT' possède le pouvoir de pouvoir transformer la victime des loups en loup-garou une fois dans la partie, son but est d'éliminer les villageois.")
            elif carte == 25 :
                print("\n\n | GARDE |\n --> Rôle : Villageois  \nLa carte 'GARDE' est un villageois qui chaque nuit choisira une personne à protéger de l'attaque des loups, cependant, le garde ne peut pas choisir deux fois la même personne d'affilée, mais il peut se choisir lui-même.")
            elif carte == 26 :
                print("\n\n | NÉCROMANCIEN |\n --> Rôle : Villageois \nLa carte 'NÉCROMANCIEN' est un villageois qui possède un pouvoir hors du commun, il peut communiquer avec les morts, à partir de la nuit 2, il pourra communiquer à l'aide de gestes avec la dernière victime des loups. (Il faut se faire discret pour ne pas se faire entendre par les loups.)")
            elif carte == 0 :
                print("\n\nRetour au Menu.\n")
            else :
                print(" | ERREUR | ")
    
# JOUER :
    
    elif choix == "JOUER":
        
# Variable de roles :
        
        QUITTER = 0 #0
        MAIRE = 0 #1
        PETITE_FILLE = 0 #2
        VILLAGEOIS = 0 #3
        VILLAGEOIS_RESISTANT = 0 #4
        CHASSEUR = 0 #5
        LOUP_GAROU_BAVARD = 0 #6
        DICTATEUR = 0 #7
        LOUP_GAROU = 0 #8
        ANGE = 0 #9
        HERITIER = 0 #10
        KAMIKAZE = 0 #11
        CUPIDON = 0 #12
        CHAPERON_ROSE = 0 #13
        VOLEUR = 0 #14
        ANCIEN_DU_VILLAGE = 0 #15
        LOUP_GAROU_NOIR = 0 #16
        ENFANT_SAUVAGE = 0 #17
        CHIEN_LOUP = 0 #18
        VOYANTE_D_AURA = 0 #19
        VOYANTE = 0 #20
        SORCIERE = 0 #21
        LOUP_GAROU_VOYANT = 0 #22
        LOUP_GAROU_BLANC = 0 #23
        LOUP_GAROU_INFECT = 0 #24
        GARDE = 0 #25
        NECROMANCIEN = 0 #26

# Variables de suivi
        ancien = "Aucun"
        garde = "Aucun"
        chaperon = "Aucun"
        pouvoir_loup_noir_actif = False 
        
# Choix des roles :
        
        start = "NON"
        while start == "NON" :
            try:
                nombre_joueur = int(input("Saisir le nombre de participants : "))
            except ValueError:
                print(" | ERREUR | Veuillez saisir un nombre.")
                continue
            print("\n | JOUER | \n\n | 2.PETITE-FILLE | \n | 3.VILLAGEOIS | \n | 4.VILLAGEOIS RÉSISTANT | \n | 5.CHASSEUR | \n | 6.LOUP-GAROU-BAVARD | \n | 7.DICTATEUR | \n | 8.LOUP-GAROU |\n | 9.ANGE | \n | 10.HÉRITIER | \n | 11.KAMIKAZE  | \n | 12.CUPIDON  | \n | 13.CHAPERON-ROSE  | \n | 14.VOLEUR  | \n | 15.ANCIEN-DU-VILLAGE | \n | 16.LOUP-GAROU-NOIR  | \n | 17.ENFANT-SAUVAGE| \n | 18.CHIEN-LOUP  | \n | 19.VOYANTE-D'AURA  | \n | 20.VOYANTE | \n | 21.SORCIÈRE  | \n | 22.LOUP-GAROU-VOYANT  | \n | 23.LOUP-GAROU-BLANC  | \n | 24.LOUP-GAROU-INFECT  | \n | 25.GARDE | \n | 26.NÉCROMANCIEN | \n | 0.QUITTER |")
            for i in range (nombre_joueur) :
                try:
                    role_inp = int(input(f"Saisir le rôle du joueur {i+1} : "))
                except ValueError:
                    print(" | ERREUR | Saisie invalide.")
                    role_inp = -1

# Attribution du role :
                
                if role_inp == 0:
                    break
                elif role_inp == 2: PETITE_FILLE += 1
                elif role_inp == 3: VILLAGEOIS += 1
                elif role_inp == 4: VILLAGEOIS_RESISTANT += 1
                elif role_inp == 5: CHASSEUR += 1
                elif role_inp == 6: LOUP_GAROU_BAVARD += 1
                elif role_inp == 7: DICTATEUR += 1
                elif role_inp == 8: LOUP_GAROU += 1
                elif role_inp == 9: ANGE += 1
                elif role_inp == 10: HERITIER += 1
                elif role_inp == 11: KAMIKAZE += 1
                elif role_inp == 12: CUPIDON += 1
                elif role_inp == 13: CHAPERON_ROSE += 1
                elif role_inp == 14: VOLEUR += 1
                elif role_inp == 15: ANCIEN_DU_VILLAGE += 1
                elif role_inp == 16: LOUP_GAROU_NOIR += 1
                elif role_inp == 17: ENFANT_SAUVAGE += 1
                elif role_inp == 18: CHIEN_LOUP += 1
                elif role_inp == 19: VOYANTE_D_AURA += 1
                elif role_inp == 20: VOYANTE += 1
                elif role_inp == 21: SORCIERE += 1
                elif role_inp == 22: LOUP_GAROU_VOYANT += 1
                elif role_inp == 23: LOUP_GAROU_BLANC += 1
                elif role_inp == 24: LOUP_GAROU_INFECT += 1
                elif role_inp == 25: GARDE += 1
                elif role_inp == 26: NECROMANCIEN += 1
                else :
                    print(" | ERREUR | ")
            
# Début de partie
            
            start = input("La partie peut commencer ? | OUI | NON | : ").upper()
            while start != "OUI" and start != "NON":
                start = input("Saisie incorrecte, veuillez saisir 'OUI' ou 'NON' : ").upper()
            if start == "NON" :
                break
            if start == "OUI" :
                print("\n | Début de la partie |\n\n | Synopsis | \n\nLa nuit tombe sur le paisible village de Thiercelieux… \nDepuis quelque temps, une menace plane sur ses habitants.\nParmi vous se cachent de terribles loups-garous, prêts à dévorer les villageois dès la nuit venue…\nMais les villageois ne comptent pas se laisser faire.\nChaque jour, ils tenteront de démasquer les monstres cachés parmi eux…\nQui survivra ? Qui sera dévoré ?\nLe village va bientôt connaître sa première nuit…")
                nuit = 1
            
                sorciere_vie = 1
                sorciere_mort = 1
                print(" \n| NUIT 1 |\n\nLe village s'endort...")
                a = input("\n   Suivant -->\n")
                
# VOLEUR :
                if VOLEUR != 0 :
                    print("Le voleur se réveille, choisit la personne avec qui il veut échanger sa carte.\nLe voleur regarde sa nouvelle carte et se rendort.\nLe maître du jeu va toucher la personne qui deviendra simple villageois.")
                    a = input("\n   Suivant -->\n")
                    
# ENFANT SAUVAGE :
                if ENFANT_SAUVAGE != 0 :
                    print("L'enfant sauvage se réveille, choisit la personne dont il veut suivre l'équipe.\nLe maître du jeu va toucher la personne choisie et elle pourra discrètement dévoiler son rôle à l'enfant. Les deux personnes se rendorment.")
                    a = input("\n   Suivant -->\n")
                    
# CHIEN-LOUP :
                if CHIEN_LOUP !=0 :
                    print("Le chien-loup se réveille et signale d'un pouce en l'air s'il est villageois ou d'un pouce en bas s'il est loup-garou.\nLe chien-loup s'endort...")
                    a = input("\n   Suivant -->\n")
                    
# CHAPERON ROSE :
                if CHAPERON_ROSE != 0 :
                    print("Le chaperon-rose se réveille, signale au maître du jeu son rôle et se rendort.")
                    chaperon = input("Saisir son nom : ")
                    a = input("\n   Suivant -->\n")
                    
# ANCIEN DU VILLAGE :
                if ANCIEN_DU_VILLAGE != 0 :
                    print("L'ancien du village se réveille, signale au maître du jeu son rôle et se rendort.")
                    ancien = input("Saisir son nom : ")
                    a = input("\n   Suivant -->\n")
                    
# CUPIDON :
                if CUPIDON != 0 :
                    print("Cupidon se réveille, et pointe du doigt les deux personnes qui seront liées par l'amour toute la partie.\nAprès avoir confirmé les deux personnes avec le maître du jeu, Cupidon se rendort.\nLe maître du jeu touche les épaules des deux amoureux, ils se reconnaissent et peuvent s'endormir.")
                    a = input("\n   Suivant -->\n")
                    
# GARDE :
                if GARDE != 0 :
                    print("Le garde se réveille, signale au maître du jeu qui il veut protéger cette nuit.\nAprès confirmation le garde se rendort.")
                    garde = input("Saisir le nom du protégé : ")
                    a = input("\n   Suivant -->\n")
               
# LOUPS :
                if True :
                    print("Les loups se réveillent et procèdent à l'élimination de cette nuit.")
                    print("(Joueurs protégés cette nuit : ")
                    if ANCIEN_DU_VILLAGE != 0 : print(ancien)
                    if GARDE != 0 : print(garde)
                    if CHAPERON_ROSE != 0 : print(chaperon)
                    print(")")
                       
                    if PETITE_FILLE != 0 :
                        print("Mais attention, parmi ces victimes se cache la petite fille, qui est insomniaque.")
                    print("Après confirmation de la victime par le maître du jeu les loups se rendorment.")
                    loup_garou = input("Saisir la victime : ")
                    a = input("\n   Suivant -->\n")
                    
# LOUP INFECT :
                if LOUP_GAROU_INFECT != 0 :
                    print("Le loup infect se réveille, veut-il infecter la victime de ce soir ?\nLe loup infect peut se rendormir.")
                    loup_garou_infect = input("A-t-il utilisé son pouvoir ? | OUI | NON | : ").upper()
                    if loup_garou_infect == "OUI" :
                        loup_garou = "Aucun (Infecté)"
                        LOUP_GAROU_INFECT = LOUP_GAROU_INFECT - 1
                    a = input("\n   Suivant -->\n")
                    
# LOUP VOYANT :
                if LOUP_GAROU_VOYANT != 0 :
                    print("Le loup voyant se réveille, veut-il voir la carte d'un joueur ?\nLe loup voyant peut se rendormir.")
                    loup_garou_voyant = input("A-t-il utilisé son pouvoir ? | OUI | NON | : ").upper()
                    if loup_garou_voyant == "OUI" :
                        LOUP_GAROU_VOYANT = LOUP_GAROU_VOYANT - 1
                    a = input("\n   Suivant -->\n")
                    
# LOUP BLANC :
                if LOUP_GAROU_BLANC != 0 :
                    print("Le loup blanc se réveille, veut-il tuer un de ses confrères ?\nLe loup blanc peut se rendormir.")
                    loup_garou_blanc = input("Saisir la potentielle victime (sinon laisser vide) : ")
                    a = input("\n   Suivant -->\n")
                    
# VOYANTE :
                if VOYANTE != 0 :
                    print("La voyante se réveille, de qui veux-tu voir la carte ?\nDès que la voyante a vu la carte elle peut se rendormir.")
                    a = input("\n   Suivant -->\n")
                    
# VOYANTE AURA :
                if VOYANTE_D_AURA != 0 :
                    print("La voyante d'aura se réveille, de qui veux-tu voir l'aura de la carte ?\nLe maître du jeu regarde discrètement la carte et indique d'un pouce en l'air si l'aura est positive (villageois) ou d'un pouce en bas si l'aura est négative (neutre, loup-garou).\nLa voyante d'aura peut se rendormir.")
                    a = input("\n   Suivant -->\n")
                    
# SORCIERE
                if SORCIERE != 0 :
                    print("La sorcière se réveille.")
                    if sorciere_vie == 1 :
                        print(f"Cette personne a été tuée : {loup_garou} veux-tu la réanimer ?")
                        sorciere = input(" | OUI | NON | : ").upper()
                        if sorciere == "OUI" :
                            sorciere_vie = sorciere_vie - 1
                            loup_garou = "Aucune"
                    if sorciere_mort == 1 :
                        print("Veux-tu tuer quelqu'un ?")
                        sorciere = input(" | OUI | NON | : ").upper()
                        if sorciere == "OUI" :
                            sorciere_victime = input("Saisir la victime : ")
                            sorciere_mort = sorciere_mort - 1
               
                    if sorciere_vie == 0 and sorciere_mort == 0 :
                        SORCIERE = SORCIERE - 1
                    print("La sorcière peut se rendormir.")
                    a = input("\n   Suivant -->\n")
                
# JOUR 1
                loup_garou_bavard_mot = ["loup", "village", "nuit", "jour", "suspect", "vote", "accuser","défendre", "silence", "parler", "ombre", "lumière", "peur","cri", "mystère", "secret", "indice", "mensonge", "vérité","attaque", "protéger", "survivre", "éliminer", "observer","rapide", "lent", "regarder", "écouter", "douter", "croire","ami", "ennemi", "cacher", "trahir", "choisir", "penser","deviner", "sur"]
                print("\n | JOUR 1 | \n\n Le jour se lève dans le village de Thiercelieux !\n")
                
                if LOUP_GAROU_BAVARD != 0 :
                    mot_aleatoire = random.choice(loup_garou_bavard_mot)
                    print("Le loup bavard devra prononcer : ", mot_aleatoire , " pour rester en vie.\n")
                    a = input("\n Suivant --> \n")
                    
                print("\nLes victimes de cette nuit sont : \nLoup-garou : ", loup_garou ,"\nLoup-blanc : ", loup_garou_blanc , "\nSorcière : ", sorciere_victime )
                if NECROMANCIEN != 0 :
                    print("\n! ", loup_garou ," sera tenu de jouer au jeu pour le passage du nécromancien !")
                
                try:
                    nmbr_victim = int(input("\nSaisir le nombre de victimes : "))
                except ValueError: nmbr_victim = 0
             
                for i in range(nmbr_victim) :
                    try:
                        role_day = int(input(f"\nSaisir le numéro du {i+1} rôle éliminé : "))
                    except ValueError: continue
                                  
                    if role_day == 16: # LOUP GAROU NOIR
                        LOUP_GAROU_NOIR -= 1
                        pouvoir_loup_noir_actif = True
                        print("Le loup-garou noir restera avec nous cette nuit pour maudire quelqu'un avant de partir.")
                    elif role_day == 2: PETITE_FILLE -= 1
                    elif role_day == 3: VILLAGEOIS -= 1
                    elif role_day == 4: VILLAGEOIS_RESISTANT -= 1
                    elif role_day == 5: CHASSEUR -= 1
                    elif role_day == 6: LOUP_GAROU_BAVARD -= 1
                    elif role_day == 7: DICTATEUR -= 1
                    elif role_day == 8: LOUP_GAROU -= 1
                    elif role_day == 9: ANGE -= 1
                    elif role_day == 10: HERITIER -= 1
                    elif role_day == 11: KAMIKAZE -= 1
                    elif role_day == 12: CUPIDON -= 1
                    elif role_day == 13: CHAPERON_ROSE -= 1
                    elif role_day == 14: VOLEUR -= 1
                    elif role_day == 15: ANCIEN_DU_VILLAGE -= 1
                    elif role_day == 17: ENFANT_SAUVAGE -= 1
                    elif role_day == 18: CHIEN_LOUP -= 1
                    elif role_day == 19: VOYANTE_D_AURA -= 1
                    elif role_day == 20: VOYANTE -= 1
                    elif role_day == 21: SORCIERE -= 1
                    elif role_day == 22: LOUP_GAROU_VOYANT -= 1
                    elif role_day == 23: LOUP_GAROU_BLANC -= 1
                    elif role_day == 24: LOUP_GAROU_INFECT -= 1
                    elif role_day == 25: GARDE -= 1
                    elif role_day == 26: NECROMANCIEN -= 1
                         
                print("\nL'heure du débat a sonné, chers villageois, veuillez débattre de qui éliminer !")
                a = input("\n   Suivant -->\n")
                
                try:
                    nmbr_victim = int(input("Saisir le nombre de victimes du vote : "))
                except ValueError: nmbr_victim = 0
                
                for i in range(nmbr_victim) :
                    try:
                        role_day = int(input(f"\nSaisir le numéro du {i+1} rôle éliminé par le vote : "))
                    except ValueError: continue
                                  
                    if role_day == 16: # LOUP GAROU NOIR
                        LOUP_GAROU_NOIR -= 1
                        pouvoir_loup_noir_actif = True
                        print("Le loup-garou noir restera avec nous cette nuit pour maudire quelqu'un avant de partir.")
                    elif role_day == 2: PETITE_FILLE -= 1
                    elif role_day == 3: VILLAGEOIS -= 1
                    elif role_day == 4: VILLAGEOIS_RESISTANT -= 1
                    elif role_day == 5: CHASSEUR -= 1
                    elif role_day == 6: LOUP_GAROU_BAVARD -= 1
                    elif role_day == 7: DICTATEUR -= 1
                    elif role_day == 8: LOUP_GAROU -= 1
                    elif role_day == 9: ANGE -= 1
                    elif role_day == 10: HERITIER -= 1
                    elif role_day == 11: KAMIKAZE -= 1
                    elif role_day == 12: CUPIDON -= 1
                    elif role_day == 13: CHAPERON_ROSE -= 1
                    elif role_day == 14: VOLEUR -= 1
                    elif role_day == 15: ANCIEN_DU_VILLAGE -= 1
                    elif role_day == 17: ENFANT_SAUVAGE -= 1
                    elif role_day == 18: CHIEN_LOUP -= 1
                    elif role_day == 19: VOYANTE_D_AURA -= 1
                    elif role_day == 20: VOYANTE -= 1
                    elif role_day == 21: SORCIERE -= 1
                    elif role_day == 22: LOUP_GAROU_VOYANT -= 1
                    elif role_day == 23: LOUP_GAROU_BLANC -= 1
                    elif role_day == 24: LOUP_GAROU_INFECT -= 1
                    elif role_day == 25: GARDE -= 1
                    elif role_day == 26: NECROMANCIEN -= 1
                        
                partie = input("\nLa partie continue ? \n | OUI | NON | : ").upper()
                while partie != "OUI" and partie != "NON" :
                    partie = input("\nLa partie continue ? \n | OUI | NON | : ").upper()
                
# BOUCLES NUITS 2+ :
                cpt = 1
                while partie == "OUI" :
                    cpt = cpt + 1
                    loup_garou = "Aucun"
                    loup_garou_blanc = "Aucun"
                    sorciere_victime = "Aucun"

                    print(f" \n| NUIT {cpt} |\n\nLe village s'endort...")
                    a = input("\n   Suivant -->\n")
                    
# LOUP-GAROU NOIR (Pouvoir après sa mort - AVANT NECROMANCIEN)
                    if pouvoir_loup_noir_actif :
                        print("Le loup-garou noir se réveille et choisit qui il maudira.\nLe loup noir peut partir en paix et le maître du jeu touchera la personne qui a été infectée, elle devient alors un loup.")
                        pouvoir_loup_noir_actif = False 
                        a = input("\n   Suivant -->\n")

                    if NECROMANCIEN != 0 :
                        print("Le nécromancien se réveille, et communique en toute discrétion avec la dernière victime du loup.\nLe nécromancien se rendort et la victime part et se tait à jamais.")
                        a = input("\n   Suivant -->\n")
                    
# CHAPERON ROSE :

                    if CHAPERON_ROSE != 0 :
                        print("Le couple est-il mort ?")
                        if input(" | OUI | NON | : ").upper() == "OUI" :
                            pass 
                        a = input("\n   Suivant -->\n")
                        
# ANCIEN DU VILLAGE :

                    if ANCIEN_DU_VILLAGE != 0 :
                        print("L'ancien du village a-t-il été attaqué par les loups ?")
                        if input(" | OUI | NON | : ").upper() == "OUI" :
                            pass
                        a = input("\n   Suivant -->\n")

# GARDE :
                    if GARDE != 0 :
                        print("Le garde se réveille, signale au maître du jeu qui il veut protéger cette nuit.\nAprès confirmation le garde se rendort.")
                        garde = input("Saisir le nom du protégé : ")
                        a = input("\n   Suivant -->\n")
               
# LOUPS :
                    if True :
                        print("Les loups se réveillent et procèdent à l'élimination de cette nuit.")
                        print("(Joueurs protégés cette nuit : ")
                        if ANCIEN_DU_VILLAGE != 0 : print(ancien)
                        if GARDE != 0 : print(garde)
                        if CHAPERON_ROSE != 0 : print(chaperon)
                        print(")")
                        if PETITE_FILLE != 0 : print("Mais attention, parmi ces victimes se cache la petite fille, qui est insomniaque.")
                        print("Après confirmation de la victime par le maître du jeu les loups se rendorment.")
                        loup_garou = input("Saisir la victime : ")
                        a = input("\n   Suivant -->\n")
                        
# LOUP INFECT :
                    if LOUP_GAROU_INFECT != 0 :
                        print("Le loup infect se réveille, veut-il infecter la victime de ce soir ?\nLe loup infect peut se rendormir.")
                        if input("A-t-il utilisé son pouvoir ? | OUI | NON | : ").upper() == "OUI" :
                            loup_garou = "Aucun (Infecté)"
                            LOUP_GAROU_INFECT -= 1
                        a = input("\n   Suivant -->\n")
                        
# LOUP VOYANT :
                    if LOUP_GAROU_VOYANT != 0 :
                        print("Le loup voyant se réveille, veut-il voir la carte d'un joueur ?\nLe loup voyant peut se rendormir.")
                        if input("A-t-il utilisé son pouvoir ? | OUI | NON | : ").upper() == "OUI" :
                            LOUP_GAROU_VOYANT -= 1
                        a = input("\n   Suivant -->\n")
                        
# LOUP BLANC :
                    if LOUP_GAROU_BLANC != 0 :
                        print("Le loup blanc se réveille, veut-il tuer un de ses confrères ?\nLe loup blanc peut se rendormir.")
                        loup_garou_blanc = input("Saisir la potentielle victime (sinon laisser vide) : ")
                        a = input("\n   Suivant -->\n")
                        
# VOYANTE / VOYANTE AURA :
                    if VOYANTE != 0 :
                        print("La voyante se réveille, de qui veux-tu voir la carte ?\nDès que la voyante a vu la carte elle peut se rendormir.")
                        a = input("\n   Suivant -->\n")
                    if VOYANTE_D_AURA != 0 :
                        print("La voyante d'aura se réveille, de qui veux-tu voir l'aura de la carte ?\nLe maître du jeu regarde discrètement la carte et indique d'un pouce en l'air si l'aura est positive (villageois) ou d'un pouce en bas si l'aura est négative (neutre, loup-garou).\nLa voyante d'aura peut se rendormir.")
                        a = input("\n   Suivant -->\n")
                        
# SORCIERE :
                    if SORCIERE != 0 :
                        print("La sorcière se réveille.")
                        if sorciere_vie == 1 :
                            print(f"Cette personne a été tuée : {loup_garou} veux-tu la réanimer ?")
                            if input(" | OUI | NON | : ").upper() == "OUI" :
                                sorciere_vie -= 1
                                loup_garou = "Aucune"
                        if sorciere_mort == 1 :
                            print("Veux-tu tuer quelqu'un ?")
                            if input(" | OUI | NON | : ").upper() == "OUI" :
                                sorciere_victime = input("Saisir la victime : ")
                                sorciere_mort -= 1
                        if sorciere_vie == 0 and sorciere_mort == 0 : SORCIERE -= 1
                        print("La sorcière peut se rendormir.")
                        a = input("\n   Suivant -->\n")

# JOUR SUIVANT :
                    print(f"\n | JOUR {cpt} | \n\n Le jour se lève dans le village de Thiercelieux !\n")
                    if LOUP_GAROU_BAVARD != 0 :
                        mot_aleatoire = random.choice(loup_garou_bavard_mot)
                        print("Le loup bavard devra prononcer : ", mot_aleatoire , " pour rester en vie.\n")
                        a = input("\n Suivant --> \n")
                    print("\nLes victimes de cette nuit sont : \nLoup-garou : ", loup_garou ,"\nLoup-blanc : ", loup_garou_blanc , "\nSorcière : ", sorciere_victime )
                    if NECROMANCIEN != 0 : print(f"\n! {loup_garou} sera tenu de jouer au jeu pour le passage du nécromancien !")
                    
                    try: nmbr_victim = int(input("\nSaisir le nombre de victimes : "))
                    except ValueError: nmbr_victim = 0
                    for i in range(nmbr_victim) :
                        try: role_day = int(input(f"\nSaisir le numéro du {i+1} rôle éliminé : "))
                        except ValueError: continue
                        if role_day == 16:
                            LOUP_GAROU_NOIR -= 1
                            pouvoir_loup_noir_actif = True
                            print("Le loup-garou noir restera avec nous cette nuit pour maudire quelqu'un avant de partir.")
                        elif role_day == 2: PETITE_FILLE -= 1
                        elif role_day == 3: VILLAGEOIS -= 1
                        elif role_day == 4: VILLAGEOIS_RESISTANT -= 1
                        elif role_day == 5: CHASSEUR -= 1
                        elif role_day == 6: LOUP_GAROU_BAVARD -= 1
                        elif role_day == 7: DICTATEUR -= 1
                        elif role_day == 8: LOUP_GAROU -= 1
                        elif role_day == 9: ANGE -= 1
                        elif role_day == 10: HERITIER -= 1
                        elif role_day == 11: KAMIKAZE -= 1
                        elif role_day == 12: CUPIDON -= 1
                        elif role_day == 13: CHAPERON_ROSE -= 1
                        elif role_day == 14: VOLEUR -= 1
                        elif role_day == 15: ANCIEN_DU_VILLAGE -= 1
                        elif role_day == 17: ENFANT_SAUVAGE -= 1
                        elif role_day == 18: CHIEN_LOUP -= 1
                        elif role_day == 19: VOYANTE_D_AURA -= 1
                        elif role_day == 20: VOYANTE -= 1
                        elif role_day == 21: SORCIERE -= 1
                        elif role_day == 22: LOUP_GAROU_VOYANT -= 1
                        elif role_day == 23: LOUP_GAROU_BLANC -= 1
                        elif role_day == 24: LOUP_GAROU_INFECT -= 1
                        elif role_day == 25: GARDE -= 1
                        elif role_day == 26: NECROMANCIEN -= 1
                             
                    print("\nL'heure du débat a sonné, chers villageois, veuillez débattre de qui éliminer !")
                    a = input("\n   Suivant -->\n")
                    try: nmbr_victim = int(input("Saisir le nombre de victimes du vote : "))
                    except ValueError: nmbr_victim = 0
                    for i in range(nmbr_victim) :
                        try: role_day = int(input(f"\nSaisir le numéro du {i+1} rôle éliminé par le vote : "))
                        except ValueError: continue
                        if role_day == 16:
                            LOUP_GAROU_NOIR -= 1
                            pouvoir_loup_noir_actif = True
                            print("Le loup-garou noir restera avec nous cette nuit pour maudire quelqu'un avant de partir.")
                        elif role_day == 2: PETITE_FILLE -= 1
                        elif role_day == 3: VILLAGEOIS -= 1
                        elif role_day == 4: VILLAGEOIS_RESISTANT -= 1
                        elif role_day == 5: CHASSEUR -= 1
                        elif role_day == 6: LOUP_GAROU_BAVARD -= 1
                        elif role_day == 7: DICTATEUR -= 1
                        elif role_day == 8: LOUP_GAROU -= 1
                        elif role_day == 9: ANGE -= 1
                        elif role_day == 10: HERITIER -= 1
                        elif role_day == 11: KAMIKAZE -= 1
                        elif role_day == 12: CUPIDON -= 1
                        elif role_day == 13: CHAPERON_ROSE -= 1
                        elif role_day == 14: VOLEUR -= 1
                        elif role_day == 15: ANCIEN_DU_VILLAGE -= 1
                        elif role_day == 17: ENFANT_SAUVAGE -= 1
                        elif role_day == 18: CHIEN_LOUP -= 1
                        elif role_day == 19: VOYANTE_D_AURA -= 1
                        elif role_day == 20: VOYANTE -= 1
                        elif role_day == 21: SORCIERE -= 1
                        elif role_day == 22: LOUP_GAROU_VOYANT -= 1
                        elif role_day == 23: LOUP_GAROU_BLANC -= 1
                        elif role_day == 24: LOUP_GAROU_INFECT -= 1
                        elif role_day == 25: GARDE -= 1
                        elif role_day == 26: NECROMANCIEN -= 1
                    partie = input("\nLa partie continue ? \n | OUI | NON | : ").upper()
                
    elif choix == "QUITTER" :
        print("Merci d'avoir joué !\n")
    else :
        print(" | ERREUR | \n")
