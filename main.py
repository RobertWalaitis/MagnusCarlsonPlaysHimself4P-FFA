#import
class normalGame:
    wP = ""
    bP = ""
    moves = []
def main():
    parseData()

def parseData():
    with ("Carlsen_Edited.txt","w") as newFile:
        games = []
        with open("Carlsen.pgn","r") as file:
            while file:
                pass
            #create key identifier for each game
            #remove unessecary data eg. opponent moves, elo, result