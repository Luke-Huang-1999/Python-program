import random


class Deck:
    cards = []
    suits = ("spade", "heart", "diamond", "club")  # 黑桃、紅心、方塊、梅花
    ranks = (
        "14",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "11",
        "12",
        "13",
    )  # 點數

    def __init__(self):
        temp = []
        for suit in self.suits:
            for rank in self.ranks:
                temp.append((suit, rank))
        self.cards = temp
        self.draw_index = 0

    def show_cards(self):  # 返回現在牌組的狀態
        print(self.cards)
        # return self.cards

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

    def burn(self):  # 燒牌-時機Flop, Turn, River的發牌前
        if self.draw_index < len(self.cards):
            self.draw_index += 1
        else:
            return None

    def deal_flop_community_cards(self):  # 發出 3 張公共牌(Flop)
        community_cards = []
        for _ in range(0, 3):
            card = self.draw()
            if card is None:
                return None
            community_cards.append(card)

        return community_cards

    def deal_turn_river_community_card(self):  # 發出 1 張公共牌
        card = self.draw()
        return card


class Game:
    def __init__(self, player_cnts):
        self.players = {}  # 紀錄每位玩家手牌
        self.player_amount = player_cnts
        for i in range(1, player_cnts + 1):
            self.players[f"player{i}"] = []

        self.deck = Deck()  # 建立一個Duck類別的物件

        self.community_cards = []  # 紀錄公共牌

    def deal_pre_flop(self):  # 每位玩家發兩張牌(翻牌前)
        for i in range(0, 2):
            for j in range(1, len(self.players) + 1):
                player = f"player{j}"
                self.players[player].append(self.deck.draw())

    def deal_flop(self):  # 發出3張公共牌
        self.community_cards = self.deck.deal_flop_community_cards()

    def deal_turn_river(self):  # 發出1張公共牌
        self.community_cards.append(self.deck.deal_turn_river_community_card())

    def start_game(self):
        # 洗牌
        self.deck.shuffle()


class Evaluator:
    def __init__(self):
        # 類別名稱存取 Class Attributes
        self.suits = Deck.suits
        self.ranks = Deck.ranks

    def evaluator(self, five_cards):  # 判斷五張牌的牌型及強度
        # 測試用5張牌
        # cards = [("heart", "2"), ("spade", "3"), ("diamond", "13"), ("club", "4"), ("club", "14")]
        cards = five_cards
        score_list = [0 for _ in range(0, 6)]
        # 建立花色與點數的集合
        suits = set()
        ranks = set()
        for suit, rank in cards:
            suits.add(suit)
            ranks.add(rank)
        # 相同點數最高重複張數
        rank_max = 0
        for i in range(0, len(cards)):
            tmp = 0
            for j in range(0, len(cards)):
                if cards[i][1] == cards[j][1]:
                    tmp += 1

            if rank_max < tmp:
                rank_max = tmp

        # rank_list = sorted(ranks)
        rank_list = sorted([int(cards[i][1]) for i in range(0, 5)])

        # 判斷有無連續
        is_straight = True
        for i in range(0, len(rank_list) - 1):
            if int(rank_list[i + 1]) - int(rank_list[i]) != 1:
                is_straight = False
        if rank_list[0] == 2 and rank_list[4] == 14:
            is_straight = False

        # 皇家同花順
        Royal_Flush = ("14", "13", "12", "11", "10")
        if len(suits) == 1 and ranks == set(Royal_Flush):  # 花色相同且點數符合Royal_Flush
            # print(f"皇家同花順")
            score_list[0] = 10

        # 同花順 2,3,4,5,14||2,3,4,5,6
        elif len(suits) == 1 and len(ranks) == 5 and is_straight == True:
            # print(f"同花順")
            score_list[0] = 9
            if rank_list[0] == 2 and rank_list[4] == 14:  # 2,3,4,5,14
                score_list[1] = rank_list[3]
            else:
                score_list[1] = max(rank_list)

        # 四條
        elif len(suits) == 4 and len(ranks) == 2 and rank_max == 4:
            # print(f"四條")
            score_list[0] = 8
            if rank_list[0] != rank_list[1]:
                tmp = rank_list[2]
            else:
                tmp = rank_list[0]
            score_list[1] = tmp

        # 葫蘆
        elif len(ranks) == 2 and rank_max == 3:
            # print(f"葫蘆")
            score_list[0] = 7

            # 尋找重複最高的點數
            if rank_list[2] == rank_list[1]:
                tmp = rank_list[2]
            else:
                tmp = rank_list[3]
            score_list[1] = tmp

        # 同花
        elif len(suits) == 1 and rank_max == 1:
            # print(f"同花")
            score_list[0] = 6
            rank_list.sort(reverse=True)
            for i in range(0, len(rank_list)):
                score_list[i + 1] = rank_list[i]

        # 順子
        elif len(ranks) == 5 and is_straight == True and rank_max == 1:
            # print(f"順子")
            score_list[0] = 5
            if rank_list[0] == 2 and rank_list[4] == 14:  # 2,3,4,5,14
                score_list[1] = rank_list[0]

            else:
                score_list[1] = max(rank_list)

        # 三條
        elif len((ranks)) == 3 and rank_max == 3:
            # print(f"三條")
            score_list[0] = 4
            # 尋找重複最高的點數
            if rank_list[2] == rank_list[3]:
                tmp = rank_list[2]
            else:
                tmp = rank_list[1]
            score_list[1] = tmp

        # 兩對
        elif len((ranks)) == 3 and rank_max == 2:
            # print(f"兩對")
            score_list[0] = 3
            tmp = []
            tmp.append(rank_list[3])
            tmp.append(rank_list[1])
            tmp.sort(reverse=True)

            if rank_list[1] == rank_list[2]:
                tmp.append(rank_list[0])
            elif rank_list[2] == rank_list[3]:
                tmp.append(rank_list[4])
            else:
                tmp.append(rank_list[2])

            for i in range(0, len(tmp)):
                score_list[i + 1] = tmp[i]

        # 一對
        elif len((ranks)) == 4 and rank_max == 2:
            # print(f"一對")
            score_list[0] = 2
            for i in range(0, len(rank_list) - 1):
                if rank_list[i] == rank_list[i + 1]:
                    index = i
                    break
            score_list[1] = rank_list[index]
            tmp = []
            for i in rank_list:
                if i != rank_list[index]:
                    tmp.append(i)  # 3個點數
            tmp.sort(reverse=True)
            for i in range(0, 3):
                score_list[i + 2] = tmp[i]
        # 高牌
        else:
            # print("高牌")
            score_list[0] = 1
            rank_list.sort(reverse=True)
            for i in range(0, len(rank_list)):
                score_list[i + 1] = rank_list[i]

        # print("判斷完成")
        return score_list

    def find_best_hand(self):  # 從七張牌中找出最佳五張牌。
        seven_cards = [
            ("spade", "8"),
            ("heart", "8"),
            ("diamond", "8"),
            ("club", "8"),
            ("heart", "13"),
            ("spade", "11"),
            ("diamond", "3"),
        ]

        best_five_data = [0 for _ in range(6)]
        for i in range(0, len(seven_cards)):
            for j in range(i + 1, len(seven_cards)):
                five_cards = []
                for k in range(0, len(seven_cards)):
                    if k != i and k != j:
                        five_cards.append(seven_cards[k])
                change = False
                best_five_data, change = self.compare_two_list(self.evaluator(five_cards), best_five_data)
                if change == True:
                    best_five_cards = five_cards

        print(f"best_five_data = {best_five_data}")
        print(f"best_five_cards = {best_five_cards}")

    def compare_two_list(self, new_list, old_list):
        for i in range(0, len(new_list)):
            if new_list[i] > old_list[i]:
                return new_list, True
            elif new_list[i] < old_list[i]:
                return old_list, False
            elif i == (len(new_list) - 1):
                return old_list, False

    def compare_hands(self):  # 比較玩家的評估結果。
        pass


# 模擬比賽開始---------------------------------------------------------
# 建立Game物件-建立玩家、公共牌、比賽用撲克牌組
G1 = Game(5)

# 初始化牌局-洗牌、初始化抽牌索引值
G1.start_game()

# Pre_flop
# 每位玩家2張手牌
G1.deal_pre_flop()
# 下注
# pass

# Flop
# 燒牌
G1.deck.burn()
# 發出3張公共牌
G1.deal_flop()
# 下注
# pass

# Turn
# 燒牌
G1.deck.burn()
# 發出第四張公共牌
G1.deal_turn_river()

# River
# 燒牌
G1.deck.burn()
# 發出第 5 張公共牌
G1.deal_turn_river()
ev = Evaluator()
ev.find_best_hand()

# Show down
# 比較牌型
# 決定獲勝者
# 分配底池

# End
# 結算玩家籌碼
# 準備下一局

# G1.deck.show_cards()
