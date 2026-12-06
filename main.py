import re

class normalGame:
    def __init__(self):
        self.id = "" # White, Black, Date, Event, and Round
        self.magnusColor = 0 # 0 for white 1 for black
        self.moves = ""
    def __str__(self):
        return (self.id + " --- Mag color: " + str(self.magnusColor) +" --- "+ self.moves)
    def __repr__(self):
        return (self.id + " --- Mag color: " + str(self.magnusColor) +" --- "+ self.moves)

def main():
    parseData()

def isEven(num):
    if num%2 == 1:
        return 0
    return 1

def parseData():
    games = []
    with open("Carlsen_Edited.txt","w") as newFile:
        with open("Carlsen.txt","r") as file:
            line = file.readline()
            while line and line[0] == "[":
                newGame = normalGame()
                #create key identifier for each game
                event = line[8:-3]
                file.readline()
                line = file.readline()
                date = line[7:-3]
                line = file.readline()
                roundNum = line[8:-3]
                line = file.readline()
                white = line[8:-3]
                line = file.readline()
                black = line[8:-3]
                if (black == "Carlsen,Magnus") or (black == "Carlsen,M"):
                    newGame.magnusColor = 1
                newGame.id = white + " vs. " + black + " " + date + " " + event + " Round " + roundNum
                line = file.readline()
                result = line[9:-3]
                resultlen = str.__len__(result)
                file.readline()
                file.readline()
                file.readline()
                file.readline()
                line = file.readline()
                moves = ""
                while line[((resultlen+1)*-1):-1] != result: #get moves
                    moves += " " + line.strip()
                    line = file.readline()
                moves += " " + line.strip()[:(resultlen*-1)]
                file.readline()
                line = file.readline()
                newGame.moves = moves
                games.append(newGame)
        for game in games:#parse moves to keep only magnus's
            moves = game.moves
            moveslist = re.split(r"[. ]", moves)
            moveslist.pop(0)
            newMoves = ""
            counter = 1
            if game.magnusColor:#if black
                counter = 0
            for move in moveslist:
                counter += 1
                if counter == 3:
                    counter = 0
                    newMoves += move + " "
            game.moves = newMoves[:-1]
            newFile.write(str(game) + "\n")


        #record only nessecary data  not eg. opponent moves, elo, result

if __name__ == "__main__":
    main()