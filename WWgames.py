import time
import random
from WWdictionaries import locDictionary, locChoices, itemDictionary, actionDictionary

global drunk
drunk = False

dictList = [locDictionary, locChoices, itemDictionary, actionDictionary]



def slowType(string, speed=0.002): 

    # probably the best thing i have ever made
    
    if drunk == True:
        #for changing drunk speech
        slurredLetters = ['s', 'r', 'l']
        vowels = ['a', 'e', 'i', 'o', 'u']

        #for easier indexing
        stringDup = ''
        prevLet = ''
        
        for letter in string.lower():
            stringDup += letter

            #will stop drunk text from affecting option letters like [A]
            if len(stringDup) > 3:
                #second last letter because the last letter is the one getting added
                prevLet = stringDup[-2]
            elif string[0] == '[':
                prevLet = '['
            if prevLet == '[':
                letter = letter.upper()   
            else:
                
                #if the first letter isn't a bracket then proceed
                #affecting the letters themselves
                randNum = random.randint(1, 100)
                #randomly caps letters
                if randNum <= 18:
                    letter = letter.upper()
                
                #randomly adds some extra letters for slurring
                if letter in slurredLetters:
                    if randNum <= 60:
                        letter += letter
                    if randNum <= 40:
                        letter += letter
                    if randNum <= 10:
                        letter += letter

                #randomly removes some vowels
                if letter in vowels:
                    if randNum < 30:
                        letter = ''

            #typing speed
            randSpeed = random.randint(1, 100)
            #really small chance, but very long pause, for hiccups
            if randSpeed < 4:
                textSpeed = random.randint(10, 100)
                time.sleep(textSpeed/200)
                print(letter, end='')

            #around normal speed
            elif randSpeed > 15:
                textSpeed = random.randint(1, 10)
                time.sleep(textSpeed/1000)
                print(letter, end='')

            #more slow speed for the wonky effect
            else:
                textSpeed = random.randint(1, 150)
                time.sleep((textSpeed/750))
                print(letter, end='')


                
    #boring normal slow type
    else:
        for letter in string:
            print(letter, end='')
            time.sleep(speed)





def drunkMode():
    slowType("\nYou are extremely drunk\n", speed=0.05)
    global drunk
    drunk = True


class Tavern:
    
    isPlayerHand = True
    dealerHandScore = 0
    handScore = 0
    drinkCount = 0
    gold = 4
    caughtStealing = False


    # SAM CODED #
    def getADrink(self):
        slowType("\nType the name of the drink you want")
        # takes player text # 
        drinkChoice = input("\n> ")
        
        # sees how many drinks you had #
        if self.drinkCount == 1:
            slowType("\nYou have already had a drink")

        # lines for drinking stuff #
        slowType("\nThe bartender hands you a glass, 'Here is your " + str(drinkChoice) + "', enjoy")
        slowType("\nYou drink the bland, acidic liquid.\n")

        # if more than 3 past drinks than activate drunk mode #
        # drunk mode just changes the text a bit to simulate being drunk #
        if self.drinkCount > 3:
            global drunk
            drunk = True

        # warns the player about drinking too much #
        if self.drinkCount > 1:
            slowType("\nYou have had " + str(self.drinkCount) + " drinks, be careful, too many more and you could get hurt")

        # adds drinks to drink count #
        self.drinkCount += 1

            
    def blackJack(self):  
        #resets both of the handScores
        self.handScore = 0
        self.dealerHandScore = 0

        dealerStay = False
        playerStay = False

        #will be used to repeat the Hit or Stay section of black jack
        gameResolved = False
        playerTurnResolved = False
        dealerTurnResolved = False

        #the hands of cards for both players
        hand = []
        dealerHand = []

        #sets up the card deck with all 52 cards
        cardDeck = []
        suits = {1: "Spades", 2:"Clubs", 3:"Diamonds", 4:"Hearts"}
        numValue = ["Ace", 2, 3, 4, 5, 6, 7, 8, 9, "Jack", "Queen", "King"]
        for value in suits.values():
            for num in numValue:
                cardValue = num
                cardDeck.append([str(num) + " of " + value, cardValue])

        #sees if you can pay for a round
        if self.gold > 0:
            self.gold -= 1
            slowType("\nThey charged you a piece of gold")
            slowType("\nYou now have " + str(self.gold) + " gold\n")
            slowType("\nThe dealer starts to explain\n'Rules of black jack is simple'\n'You draw cards to get closer to 21 than me, but you lose if you go over.'")
            slowType("\nAces can be 1 or 11, face cards are all 10, and other cards are their own value")

            #randomly selects two cards from cardDeck, and appends them to the player's hand, while popping them from cardDeck
            card1 = cardDeck[random.randint(0, len(cardDeck)-1)]
            cardDeck.pop(cardDeck.index(card1))
            hand.append(card1)
            
            card2 = cardDeck[random.randint(0, len(cardDeck)-1)]
            cardDeck.pop(cardDeck.index(card2))            
            hand.append(card2)

            slowType("\n\nYour hand has the " + card1[0] + " and the " + card2[0] + "\n")

            #detemines the players handScore from a different method
            for card in hand:
                self.isPlayerHand = True
                self.blackJackCardValue(card)

            #randomly selects two cards from cardDeck, and appends them to the dealer's hand, while popping them from cardDeck
            card1 = cardDeck[random.randint(0, len(cardDeck)-1)]
            cardDeck.pop(cardDeck.index(card1))
            dealerHand.append(card1)
            self.dealerHiddenCard = cardDeck[random.randint(0, len(cardDeck)-1)]
            cardDeck.pop(cardDeck.index(self.dealerHiddenCard))
            dealerHand.append(self.dealerHiddenCard)
            
            slowType("\nThe dealer has the " + card1[0] + " along with a unknown card below that\n")

            #determines the players handScore from a different method
            for card in dealerHand:
                self.isPlayerHand = False
                self.blackJackCardValue(card)

            #runs the players turn then dealers turn
            while gameResolved != True:
                while playerTurnResolved != True:
                    playerActionResolved = False
                    if self.handScore > 21:
                        slowType("Your hand value is " + str(self.handScore))
                        slowType("\n'Looks like you went over 21, apparently it's not your day.'\n")
                        playerTurnResolved = True
                        return
                
                    elif self.handScore == 21:
                        slowType("Your hand value is exactly 21")
                        slowType("\n\n'Congrats you won, here is your gold' the dealer hands you 3 gold coins")
                        self.gold += 3
                        slowType("\nYou now have " + str(self.gold) + " gold")
                        playerTurnResolved = True
                        return
                    
                    elif self.handScore < 21:
                        slowType("\nWould you like to hit, or stay?\n[A] Draw another card\n[B] Stay with your current hand")
                        choice = input("\n> ")

                        #hit
                        while playerActionResolved != True:
                            if choice.lower().strip() == "a":
                                card = cardDeck[random.randint(0, len(cardDeck)-1)]
                                cardDeck.pop(cardDeck.index(card))
                                hand.append(card)

                                slowType("You drew the " + card[0] + "\n")
                                
                                self.isPlayerHand = True
                                self.blackJackCardValue(card)
                                playerActionResolved = True
                                
                            #stay
                            elif choice.lower().strip() == "b":
                                playerActionResolved = True
                                playerTurnResolved = True
                                playerStay = True

                while dealerTurnResolved != True:
                    dealerActionResolved = False
                    if self.dealerHandScore > 21:
                        slowType("\nThe dealer reveals his hidden card, it's the " + str(self.dealerHiddenCard[0]))
                        slowType("\nThe dealers hand value is " + str(self.dealerHandScore) + "\n")
                        slowType("\n'Looks like you won, guess you got lucky'")
                        self.gold += 3
                        slowType("\nYou now have " + str(self.gold) + " gold")
                        dealerTurnResolved = True
                        return
                    
                    elif self.dealerHandScore == 21:
                        slowType("\nThe dealer reveals his hidden card, it's the " + str(self.dealerHiddenCard[0]))
                        slowType("\nThe dealers hand value is exactly 21")
                        slowType("\n'Looks like I won, guess it's not your lucky day'")
                        dealerTurnResolved = True
                        return
                    
                    elif self.dealerHandScore < 21:
                        #hit
                        while dealerActionResolved != True:
                            if self.dealerHandScore <= 17:
                                card = cardDeck[random.randint(0, len(cardDeck)-1)]
                                cardDeck.pop(cardDeck.index(card))
                                hand.append(card)

                                slowType("The dealer drew the " + card[0] + "\n")
                                
                                self.isPlayerHand = False
                                self.blackJackCardValue(card)
                                dealerActionResolved = True
                                
                            #stay
                            elif self.dealerHandScore > 17:
                                dealerActionResolved = True
                                dealerTurnResolved = True
                                dealerStay = True
                                
                    if playerStay and dealerStay:
                        if self.handScore > self.dealerHandScore:
                            slowType("\nYour hand value was " + str(self.handScore))
                            slowType("\nThe dealer reveals his hidden card, it's the " + str(self.dealerHiddenCard[0]))
                            slowType("\nThe dealer's hand value was " + str(self.dealerHandScore))
                            slowType("\n\n'Congrats you won, here is your gold' the dealer hands you 3 gold coins")
                            self.gold += 3
                            slowType("\nYou now have " + str(self.gold) + " gold")
                            gameResolved = True
                            return
                        
                        else:
                            slowType("\nYour hand value was " + str(self.handScore))
                            slowType("\nThe dealer reveals his hidden card, it's the " + str(self.dealerHiddenCard[0]))
                            slowType("\nThe dealer's hand value was " + str(self.dealerHandScore))
                            slowType("\n'Looks like I won, guess it's not your lucky day'\n")
                            gameResolved = True
                            return
                        
        #if you don't have enough money
        else:
            slowType("\n'Sorry buddy, you ain't got enough gold\nGo see the bard, bet you could snag a couple coins'\n")



    def blackJackCardValue(self, card):
        #gets the value of the randomly selected card
        value = card[1]
        Resolved = False
        
        #adds value to handScore if it's an Ace
        if value == "Ace":
            if self.isPlayerHand == True:
                #slowType("\nWould you like your Ace to be counted as 1, or 11?")
                #choice = input("\n> ")
                while Resolved != True:
                    slowType("\nWould you like your Ace to be counted as 1, or 11?")
                    choice = input("\n> ")
                    if choice.strip() == "1" or choice.strip() == "11":
                        self.handScore += int(choice.strip())
                        Resolved = True
                    else:
                        slowType("\nPlease enter a 1, or a 11")
            elif self.isPlayerHand == False:
                if self.dealerHandScore <= 10:
                    value = 11
                    self.dealerHandScore += value
                else:
                    value = 1
                    self.dealerHandScore += value
                    
        #adds value for Jack
        elif value == "Jack":
            value = 10
            if self.isPlayerHand == False:
                self.dealerHandScore += value
            else:
                self.handScore += value

        #adds value for Queen
        elif value == "Queen":
            value = 10
            if self.isPlayerHand == False:
                self.dealerHandScore += value
            else:
                self.handScore += value

        #adds value for King
        elif value == "King":
            value = 10
            if self.isPlayerHand == False:
                self.dealerHandScore += value
            else:
                self.handScore += value

        #if not ace or face card, just add regular value
        else:
            if self.isPlayerHand == False:
                self.dealerHandScore += value
            else:
                self.handScore += value



        
    def stealBard(self):
        if self.caughtStealing == False:
            num = random.randint(0, 10)
            if num < 3:
                slowType("\nThe bard quickly catches you, and slaps your hand away")
                self.caughtStealing = True
                return
            num = random.randint(0, 10)
            if num > 3:
                    slowType("\nYou find a shiny gold coin in the hat, and you slip it into your pocket")
                    self.gold += 1
                    slowType("\nYou now have " + str(self.gold) + " gold\n")
                    return
            else:
                slowType("\nYou don't find anything in the hat, maybe come back later")
                return
        else:
            slowType("\nThe bard quickly scolds you, and kicks your hand away")
            self.caughtStealing = True
            return

    def ratRaces(self):
        choiceResolved = False
        betResolved = False
        ratNames = ["Gibby", "Grog", "Gregory", "Gorge"]
        
        while choiceResolved == False:
            slowType("\nWhich rat do you wanna bet on?")
            slowType("\n[A] Gibby\n[B] Grog\n[C] Gregory\n[D] Gorge")
            choice = input("\n> ")
            if choice.lower().strip() == "a":
                ratName = ratNames[0]
                winSent = "Gibby wins by somersaulting the entire way"
                loseSent = "Gibby sits for the entire race"
                choiceResolved = True
            elif choice.lower().strip() == "b":
                ratName = ratNames[1]
                winSent = "Grog simply walks his way to victory"
                loseSent = "Grog was simply too slow"
                choiceResolved = True
            elif choice.lower().strip() == "c":
                ratName = ratNames[2]
                winSent = "Gregory twitches, for the first half of the race, then violenty dashes to the other side"
                loseSent = "Gregory is having a spasm, in the corner of his column, you are scared for his health"
                choiceResolved = True
            elif choice.lower().strip() == "d":
                ratName= ratNames[3]
                winSent = "Gorge barrels through the race, denting the wooden planks"
                loseSent = "Gorge is too busy admiring his muscles, Gorge loses the race"
                choiceResolved = True
            else:
                slowType("\nInvalid input, please enter the letter of the option you desire")

            while betResolved == False:
                slowType("\nHow much do you want to bet on " + ratName)
                bet = input("\n> ")
                try:
                    if int(bet.strip()) > self.gold:
                        slowType("\nYou ain't got enough gold")
                    elif int(bet.strip()) <= self.gold:
                        betResolved = True
                        self.gold -= int(bet)
                        slowType("\nYou bet " + str(bet) + " gold on " + ratName)
                        slowType("\nYou now have " + str(self.gold) + " gold")
                except:
                    slowType("\nInvalid bet, please enter a number")

            winner = random.randint(1, 100)
            if winner <= 50:
                slowType("\n" + winSent)
                slowType("\n" + ratName + " wins\nYou win " + str(int(bet) * 2) + " gold")
                self.gold += int(bet) * 2
                slowType("\nYou now have " + str(self.gold) + " gold\n")
            else:
                slowType("\n" + loseSent)
                slowType("\n" + ratName + " loses\nYou lose your bet")
                slowType("\nYou now have " + str(self.gold) + " gold\n")
