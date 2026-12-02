from time import sleep
from random import choice, shuffle


class personagem:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    
    def receber_dano(self, dano):
        if self.vida > dano:
            self.vida -= dano
        else: 
            self.vida = 0

        print(f"{self.nome} recebeu {dano} de dano")
        sleep(0.3)
        print(f"vida restante do {self.nome}: {self.vida}")
        sleep(0.3)

    
    def ataca(self, alvo):
        print(f"{self.nome} atacou {alvo.nome}")
        sleep(0.3)
        alvo.receber_dano(self.ataque)


    def verifica_morte(self):
        if self.vida == 0:
            return True
        return False

#balanceia as estatística dos personagens 
soldado = personagem("soldado", 32, 6)
tank = personagem("tank", 45, 4)
assassino = personagem("assassino", 19, 12)
mago = personagem("mago", 15, 15)
atirador = personagem("atirador", 17, 10)

lista = [soldado,tank,assassino,mago,atirador]
shuffle(lista)                          #cria lista de personagens e embaralha a ordem de ataque

while True:
    for index, person in enumerate(lista):

        if len(lista) == 1:           #significa que só sobrou um personagem, ou seja, é o ganhador
            print(f"{person.nome} ganhou a batalha!!!")
            exit()

        lista.remove(person)         #retira da lista(para não correr o risco de atacar a si mesmo)

        random_enemy = choice(lista)        #escolhe um alvo aleatorio dentro da lista  
        
        lista.insert(index, person)       #devolve o personagem que foi retirado para a posição original dele

        person.ataca(random_enemy)     #faz o ataque ao inimigo e verifica se o inimigo morreu
        if random_enemy.verifica_morte() == True:
            print(f"{random_enemy.nome} morreu!!")
            lista.remove(random_enemy)
            break    #se morreu, precisamos reiniciar o for, pois um personagem foi retirado da lista e os indices foram deslocados para esquerda
                    #se o for continuasse rodando, além de acessar os elementos errados, no fim ele tentaria acessar um indice fora da lista
                   #reiniciando o for fazemos ele iterar agora sobre a nova lista que não contém o derrotado.
