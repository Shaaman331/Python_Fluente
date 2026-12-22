#Implementacao de metodos especiais para a interacao com objetos

import collections
from random import choice #funcao para escolher um elemento aleatorio de uma sequencia

Card = collections.namedtuple('Card',['rank','suit'])

#criando a classe FrenchDeck que representa um baralho de cartas francesas
class FrenchDeck:
    ranks =[str(n) for n in range(2,11)] + list('JQKA')
    suits = 'spades diamonds clubs hearts'.split()

#criando metodo init para inicializar o baralho com todas as cartas
    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits
                      for rank in self.ranks]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, position):
        return self._cards[position]

#criando variavel beer_card que representa a carta 7 de ouros
beer_card = Card('7','diamonds')
print(beer_card)

#criando uma instancia da classe FrenchDeck
deck = FrenchDeck()
len(deck)

#acessando elementos do baralho
deck[0]
deck[-1]
deck[:3]
deck[12::13]
choice(deck)

#interando o baralho com for

for card in deck:
    print(card)

#interando de forma reversa

for card in reversed(deck):
    print(card) 


#Criando uma funcado que classifica as cartas de por ordem,depois por naipe, na ordem do mais baixo para o mais alto, e na ordem de ouros, copas, paus e espadas
suit_values = dict(spades=3, hearts=2, clubs=1, diamonds=0)

def spades_high(card):
    rank_value = FrenchDeck.ranks.index(card.rank)
    return rank_value * len(suit_values) + suit_values[card.suit]

#Dado Spade_High, podemos usar a funcao sorted para classificar as cartas do baralho por ordem crescente 

for card in sorted(deck, key=spades_high):  # type: ignore
    print(card)

    