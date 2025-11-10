import time
from WWgames import Tavern, slowType
tavernGames = Tavern()
from WWdictionaries import locDictionary, locChoices, locChoicesResults, itemDictionary, actionDictionary

#nice list of every location
listOfLoc = list(locDictionary.keys())
listOfItems = list(itemDictionary.keys())
listOfActions = list(actionDictionary.keys())

#will be used to store items
playerInvent = []

#base class for entire game
class storytellingBot:
    #used for switching locations
    def startGame(self, location="chooseFaction"):

        #concatenates all locational choices in a single string
        ChoiceStr = ""
        for choice in locChoices[location]:
            ChoiceStr = ChoiceStr + str(choice)

        self.locationChoiceStr = ChoiceStr
        slowType("\n" + locDictionary[location])
        self.playerChoice(location=location)
    
    def playerChoice(self, location="chooseFaction"): 
        try:
            #gets players choice
            slowType("\nWhat do you do?\n")
            slowType(self.locationChoiceStr)
            playerChoice = input("> ")
            
            # checking inventory
            if "invent" in playerChoice.lower().strip():
                slowType("\nYour Inventory:")
                slowType("\nYou have " + str(Tavern.gold) + " gold")
                for item in playerInvent:
                    slowType(item.capitalize())
                slowType("\n")
                self.startGame(location)
                return

            # scans the input for each result code, and calls the needed method

            # checks to see what action it should take for the result code
            if "move" in locChoicesResults[location][playerChoice.lower().strip()]:
                # retrieves the result code from the RESULTS dictionary
                resultCode = locChoicesResults[location][playerChoice.lower().strip()].replace("move", "")
                # iterates through the list of locations to find the correct one
                for loc in listOfLoc:             
                    # if the location fits the result code
                    if loc == resultCode:
                        # execute the correct method with the correct location
                        self.moveLoc(loc)
                        return

                    
            if "pickup" in locChoicesResults[location][playerChoice.lower().strip()]:
                resultCode = locChoicesResults[location][playerChoice.lower().strip()].replace("pickup", "")
                for item in listOfItems:
                    if item == resultCode:
                        self.pickUp(item)
                        return
            if "action" in locChoicesResults[location][playerChoice.lower().strip()]:
                resultCode = locChoicesResults[location][playerChoice.lower().strip()].replace("action", "")
                for action in listOfActions:
                    if action == resultCode:
                        self.action(action, location)
                        return
        except:
            slowType("Invalid syntax, please input the letter of your choice \n")
            return self.playerChoice(location)

    #just moves the location of player
    def moveLoc(self, desiredLocation):
        self.startGame(desiredLocation)

    #takes a item, and addes it to player inventory
    def pickUp(self, item, location):
        if item in playerInvent:
            slowType("\nYou have already picked up this item \n")
            self.startGame(location)
        else:
            playerInvent.append(item)
            slowType("\nYou picked up a " + item + "\n" + itemDictionary[item])
            slowType("\nType INVENTORY, to display your inventory")
            self.startGame(location)
        
    #executes an action
    def action(self, action, location):
        slowType(actionDictionary[action])

        if "Die" in action:
            self.replay()

        if "Drink" in action:
            tavernGames.getADrink()
            self.playerChoice(location="EnterTavern")

        if "BlackJack" in action:
            tavernGames.blackJack()
            self.playerChoice(location) 
            
        if "StealBard" in action:
            tavernGames.stealBard()
            self.playerChoice(location) 
            
        if "RatRaces" in action:
            tavernGames.ratRaces()
            self.startGame(location="EnterTavern")
        

    
    #THATCHER CODED
    def replay(self):
        slowType("\nWould you like to play again?")
        
        # gamer decides wehether to play again or not
        playerInput = input("\n> ")
        
        # takes the gamer's decision and changes it to lowercase, and removes any spaces
            # then has if statements for yes and no
        if playerInput.lower().strip() == "yes":
            # uses the start game function
            self.startGame()
        if playerInput.lower().strip() == "no":
            # exits the gamer out of game
            slowType("Thanks for playing!")
            return
        else:
            # else statement for if gamer doesn't have yes or no answer
            slowType("Please enter a Yes or a No answer")
            self.replay()


myBot = storytellingBot()
myBot.startGame()
