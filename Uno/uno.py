'''
This is my version of UNO. This is going to be text based.
Rules are mostly the same. And this is going to be single player with AI.

Order of events:
1) Make the deck
2) Shuffle the deck
3) Give the players their cards
4) Main Loop, runs untill everyone has atleast 1 card
	1) Player's turn
		#Check if the player is able to play a card, if not ask to draw a card.
		#if we are able to play a card then ask to play a card
	2) AI's turn
	3) Check for uno's and special Card Effects like draw 2, skips, etc
5) Declare the winner
'''

def makeDeck(colors, cards, blackCards):
	'''
	Makes the deck
	Parameters: colors:list; cards:list; blackCards:list
	Return: deck:list 
	'''
	deck = []
	for color in colors:
		for card in cards:
			deck.append(f"{color} {card}")
			if card != '0': deck.append(f"{color} {card}")
	for i in range(4):
		deck.append(blackCards[0])
		deck.append(blackCards[1])
	return deck

def shuffleDeck(deck, extraShuffle=False):
	'''
	Shuffle the deck
	Parameters: deck:list; 
		Optional: extraShuffle:Boolean, default: False
	Return: None
	'''
	from random import randrange as rr
	for i in range(len(deck)):
		randomCard = rr(0, len(deck))
		deck[i], deck[randomCard] = deck[randomCard], deck[i]
	if extraShuffle:
		for i in range(len(deck)):
			cardPos1 = rr(0, len(deck))
			cardPos2 = rr(0, len(deck))
			deck[cardPos1], deck[cardPos2] = deck[cardPos2], deck[cardPos1]

def drawCards(deck, numOfCards, hand):
	'''
	Draws the requested number of cards from the deck
	Parameters: deck:list; numOfCards:integer; hand:list
	Return: None
	'''
	for i in range(numOfCards):hand.append(deck.pop(0))

def playerInput():
	'''
	Takes the input of the Player.
	Parameters: None
	Return: x:integer
	'''
	while True:
		try:x = int(input(f"Which Card will you play(1-{len(playerHand)}): "))
		except ValueError:print("Invalid Entry. Enter a number only!!!")
		else:
			if x > 0 and x <= len(playerHand):
				if isValidCard(playerHand[x-1]):
					break
			else: print(f"Invalid number. Enter a Number between 1 - {len(playerHand)}")
	return x-1

def ableToPlayCard(hand):
	'''
	Checks if atleast 1 card can be played
	Parameters: hand:list
	Return: boolean
	'''
	for card in hand:
		if "Wild" in card:return True
		elif playingColor in card: return True
		elif "Wild" not in discardPile[-1]:
			topCardVal = discardPile[-1].split(' ', 1)[1]
			if topCardVal in card:return True
	return False

def isValidCard(card):
	'''
	Checks if the cards chosen is allowed to play
	Parameters: card: string
	Return: boolean
	'''
	if "Wild" in card: return True
	else:
		topCard = discardPile[-1]
		x = topCard.split(' ', 1)
		color = x[0]
		if "Wild" not in x: cardVal = x[1]
		if color in card: return True
		elif "Wild" not in x and cardVal in card: return True
		else: return False

def returnSpecialString(card):
	if "Reverse" in card:return "Reverse"
	elif "Skip" in card: return "Skip"
	elif "Draw Two" in card: return "Skip Draw Two"
	elif "Draw Four" in card: return "Skip Wild Draw Four" 
	elif "Wild" in card: return "Wild"
	else:return "Nothing"

def playersTurn():
	global playingColor
	while True:
		if ableToPlayCard(allPlayers[turn]):
			if turn == 0:card = allPlayers[turn].pop(playerInput())
			else:
				for cardPos in range(len(allPlayers[turn])):
					if cardPos < len(allPlayers[turn]) and isValidCard(allPlayers[turn][cardPos]):
						card = allPlayers[turn].pop(cardPos)
			discardPile.append(card)
			playingColor = card.split(' ', 1)[1]
			if turn == 0:print(f"You have played a {card}")
			else: print(f"AI{turn} has played a {card}")
			return returnSpecialString(card)
		else:
			if turn == 0: x = input("You don't any anything to play. Do you want to draw: ")
			drawCards(deck, 1, allPlayers[turn])
			if turn == 0: print(f"You have draw a {allPlayers[0][-1]}")
			else: print(f"AI{turn} doesn't have anything to play.\n AI{turn} has drawn a {allPlayers[turn][-1]}")
	

def askColorChange():
	while True:
		if turn == 0:
			x = input("Which color do you want to change to (Red, Blue, Green, Yellow): ")
			if x in colors:break
			else:print("Invalid Color. Type the color name exactly!!!")
		else:
			amtOfColors = [0 for i in range(len(colors))]
			for card in allPlayers[turn]:
				if "Red" in card: amtOfColors[0] += 1
				elif "Green" in card: amtOfColors[1] += 1
				elif "Blue" in card: amtOfColors[2] += 1
				elif "Yellow" in card: amtOfColors[3] += 1
			x = colors[amtOfColors.index(max(amtOfColors))]
			break
	return x

def changeTurns(turn, direction):
	turn += 1 * direction
	if turn < 0: turn += len(allPlayers)
	elif turn > len(allPlayers) - 1: turn -= len(allPlayers)
	return turn

def getWinners():
	if [] in allPlayers: return allPlayers.index([])
	return None

def game():
	global turn, direction, playingColor
	specialText = playersTurn()
	# print(specialText)
	if specialText != "Nothing":
		if "Wild" in specialText: 
			playingColor = askColorChange()
			print(f"Color has be changed to: '{playingColor}' ")
		if "Reverse" in specialText:
			direction *= -1
			print("The direction has be Reversed.")
		if "Skip" in specialText:
			turn = changeTurns(turn, direction)
			if turn ==0: print("You skipped a turn.")
			else: print(f"AI{turn} has skipped a turn")
		if "Draw Two" in specialText:
			drawCards(deck, 2, allPlayers[turn])
			if turn ==0: print("You have drawn 2 cards.")
			else: print(f"AI{turn} has drawn 2 cards.")
		if "Draw Four" in specialText:
			drawCards(deck, 4, allPlayers[turn])
			if turn ==0: print("You have drawn 4 cards.")
			else: print(f"AI{turn} has drawn 4 cards.")
	turn = changeTurns(turn, direction)

colors = ["Red", "Green", "Blue", "Yellow"]
cards = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', "Reverse", "Skip", "Draw Two"]
wildCards = ["Wild", "Wild Draw Four"]
deck = makeDeck(colors, cards, wildCards)
shuffleDeck(deck)

while True:
	try:
		numPlayers = int(input("How many AI players do you want(1-3): "))
		if numPlayers > 0 and numPlayers < 4: break
		else: print("You can only Enter 1, 2 or 3 only!!!")
	except ValueError:
		print("Enter a number!!!")

playerHand = []
drawCards(deck, 7, playerHand)
ai1Hand = []
drawCards(deck, 7, ai1Hand)
allPlayers = [playerHand, ai1Hand]
if numPlayers >= 2: 
	ai2Hand = []
	drawCards(deck, 7, ai2Hand)
	allPlayers.append(ai2Hand)
if numPlayers == 3: 
	ai3Hand = []
	drawCards(deck, 7, ai3Hand)
	allPlayers.append(ai3Hand)
turn = 0
direction = 1

discardPile = []
drawCards(deck, 1, discardPile)

topCard = discardPile[0]
if "Wild" not in topCard: playingColor = topCard.split(' ',1)[0]
else:
	from random import randrange as rr
	x = rr(0, len(colors))
	playingColor = colors[x]

while True:
	if turn == 0:
		print("Your Cards are:")
		for i in range(len(allPlayers[0])):print(f"{i+1}) {allPlayers[0][i]}")
	print(f"The discarded Top Card is {discardPile[-1]}")
	if "Wild" not in discardPile[-1]:
		topCard = discardPile[0]
		playingColor = topCard.split(' ',1)[0]
	game()
	if getWinners():
		winner = getWinners()
		if winner == 0: print("Congrats!!! You have Won the Game!!!")
		else: print(f"AI{winner} has won the game!!! Try to win next time")
		break
	else: continue
