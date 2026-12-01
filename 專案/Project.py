import random


class Deck:
    cards = []
    suits = ("spade", "heart", "diamond", "club")  # 黑桃、紅心、方塊、梅花
    ranks = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")  # 點數

    def __init__(self):
        temp = []
        for suit in self.suits:
            for rank in self.ranks:
                temp.append((suit, rank))
        self.cards = temp
        self.draw_index = 0

    def show_cards(self):  # 返回現在牌組的狀態
        return self.cards

    def shuffle(self):  # 洗牌
        random.shuffle(self.cards)
        self.draw_index = 0

    def draw(self):  # 抽牌，呼叫一次抽一張
        if self.draw_index < len(self.cards):
            card = self.cards[self.draw_index]
            self.draw_index += 1
            return card
        else:
            return None


class Game:
    def __init__(self, player_cnts):
        self.players = {}
        self.player_amout = player_cnts
        for i in range(1, player_cnts + 1):
            self.players[f"player{i}"] = []

        self.deck = Deck()  # 建立一個Duck類別的物件

    def deal_pre_flop(self):  # 每位玩家發兩張牌(翻牌前)
        for i in range(0, 2):
            for player in self.players:
                self.players[player].append(self.deck.draw())
        


game = Game(4)
game.deck.shuffle()
print(game.deck.show_cards())
game.deal_pre_flop()
print(game.players)
