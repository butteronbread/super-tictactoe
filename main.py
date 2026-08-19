import pygame, random
from copy import deepcopy as copy

pygame.init()

width = 720

screen = pygame.display.set_mode((width,width))

clock = pygame.time.Clock()

pygame.display.set_caption("SUPER TIC TAC TOE")

def checkWins():
    global board, bigBoard, stage, winner, nextAreaFixed
    for y1 in range(3):
        for x1 in range(3):
            # small wins
            if board[y1][x1][0][0] == board[y1][x1][0][1] == board[y1][x1][0][2] != "":
                bigBoard[y1][x1] = board[y1][x1][0][0]

            if board[y1][x1][1][0] == board[y1][x1][1][1] == board[y1][x1][1][2] != "":
                bigBoard[y1][x1] = board[y1][x1][1][0]

            if board[y1][x1][2][0] == board[y1][x1][2][1] == board[y1][x1][2][2] != "":
                bigBoard[y1][x1] = board[y1][x1][2][0]

            if board[y1][x1][0][0] == board[y1][x1][1][0] == board[y1][x1][2][0] != "":
                bigBoard[y1][x1] = board[y1][x1][0][0]

            if board[y1][x1][0][1] == board[y1][x1][1][1] == board[y1][x1][2][1] != "":
                bigBoard[y1][x1] = board[y1][x1][0][1]

            if board[y1][x1][0][2] == board[y1][x1][1][2] == board[y1][x1][2][2] != "":
                bigBoard[y1][x1] = board[y1][x1][0][2]

            if board[y1][x1][0][0] == board[y1][x1][1][1] == board[y1][x1][2][2] != "":
                bigBoard[y1][x1] = board[y1][x1][0][0]
                
            if board[y1][x1][2][0] == board[y1][x1][1][1] == board[y1][x1][0][2] != "":
                bigBoard[y1][x1] = board[y1][x1][2][0]
        
    # big wins
    if bigBoard[0][0] == bigBoard[0][1] == bigBoard[0][2] != "":
        winner = bigBoard[0][0] + " WINS!"
        stage = "end"
        nextAreaFixed = False

    if bigBoard[1][0] == bigBoard[1][1] == bigBoard[1][2] != "":
        winner = bigBoard[1][0] + " WINS!"
        stage = "end"
        nextAreaFixed = False

    if bigBoard[2][0] == bigBoard[2][1] == bigBoard[2][2] != "":
        winner = bigBoard[2][0] + " WINS!"
        stage = "end"
        nextAreaFixed = False

    if bigBoard[0][0] == bigBoard[1][0] == bigBoard[2][0] != "":
        winner = bigBoard[0][0] + " WINS!"
        stage = "end"
        nextAreaFixed = False

    if bigBoard[0][1] == bigBoard[1][1] == bigBoard[2][1] != "":
        winner = bigBoard[0][1] + " WINS!"
        stage = "end"
        nextAreaFixed = False

    if bigBoard[0][2] == bigBoard[1][2] == bigBoard[2][2] != "":
        winner = bigBoard[0][2] + " WINS!"
        stage = "end"
        nextAreaFixed = False

    if bigBoard[0][0] == bigBoard[1][1] == bigBoard[2][2] != "":
        winner = bigBoard[0][0] + " WINS!"
        stage = "end"
        nextAreaFixed = False
        
    if bigBoard[2][0] == bigBoard[1][1] == bigBoard[0][2] != "":
        winner = bigBoard[2][0] + " WINS!"
        stage = "end"
        nextAreaFixed = False
    
    if bigBoard[0][0] == bigBoard[0][1] == bigBoard[0][2] == bigBoard[1][0] == bigBoard[1][1] == bigBoard[1][2] == bigBoard[2][0] == bigBoard[2][1] == bigBoard[2][2] != "":
        winner = "TIE!"
        stage = "end"
        nextAreaFixed = False

def checkPotentialCPUWins(potentialBoards:list, potentialBigBoards:list):
    points = 0

    for y1 in range(3):
        for x1 in range(3):
            # small wins
            if potentialBoards[y1][x1][0][0] == potentialBoards[y1][x1][0][1] == potentialBoards[y1][x1][0][2] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][0]
                points += 1

            if potentialBoards[y1][x1][1][0] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][1][2] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][1][0]
                points += 1

            if potentialBoards[y1][x1][2][0] == potentialBoards[y1][x1][2][1] == potentialBoards[y1][x1][2][2] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][2][0]
                points += 1

            if potentialBoards[y1][x1][0][0] == potentialBoards[y1][x1][1][0] == potentialBoards[y1][x1][2][0] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][0]
                points += 1

            if potentialBoards[y1][x1][0][1] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][2][1] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][1]
                points += 1

            if potentialBoards[y1][x1][0][2] == potentialBoards[y1][x1][1][2] == potentialBoards[y1][x1][2][2] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][2]
                points += 1

            if potentialBoards[y1][x1][0][0] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][2][2] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][0]
                points += 1
                
            if potentialBoards[y1][x1][2][0] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][0][2] == "X":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][2][0]
                points += 1
        
    # big wins
    if potentialBigBoards[0][0] == potentialBigBoards[0][1] == potentialBigBoards[0][2] == "X":
        points += 10

    if potentialBigBoards[1][0] == potentialBigBoards[1][1] == potentialBigBoards[1][2] == "X":
        points += 10

    if potentialBigBoards[2][0] == potentialBigBoards[2][1] == potentialBigBoards[2][2] == "X":
        points += 10

    if potentialBigBoards[0][0] == potentialBigBoards[1][0] == potentialBigBoards[2][0] == "X":
        points += 10

    if potentialBigBoards[0][1] == potentialBigBoards[1][1] == potentialBigBoards[2][1] == "X":
        points += 10

    if potentialBigBoards[0][2] == potentialBigBoards[1][2] == potentialBigBoards[2][2] == "X":
        points += 10

    if potentialBigBoards[0][0] == potentialBigBoards[1][1] == potentialBigBoards[2][2] == "X":
        points += 10
        
    if potentialBigBoards[2][0] == potentialBigBoards[1][1] == potentialBigBoards[0][2] == "X":
        points += 10
    
    for y1 in range(3):
        for x1 in range(3):
            # small wins
            if potentialBoards[y1][x1][0][0] == potentialBoards[y1][x1][0][1] == potentialBoards[y1][x1][0][2] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][0]
                points -= 1

            if potentialBoards[y1][x1][1][0] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][1][2] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][1][0]
                points -= 1

            if potentialBoards[y1][x1][2][0] == potentialBoards[y1][x1][2][1] == potentialBoards[y1][x1][2][2] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][2][0]
                points -= 1

            if potentialBoards[y1][x1][0][0] == potentialBoards[y1][x1][1][0] == potentialBoards[y1][x1][2][0] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][0]
                points -= 1

            if potentialBoards[y1][x1][0][1] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][2][1] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][1]
                points -= 1

            if potentialBoards[y1][x1][0][2] == potentialBoards[y1][x1][1][2] == potentialBoards[y1][x1][2][2] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][2]
                points -= 1

            if potentialBoards[y1][x1][0][0] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][2][2] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][0][0]
                points -= 1
                
            if potentialBoards[y1][x1][2][0] == potentialBoards[y1][x1][1][1] == potentialBoards[y1][x1][0][2] == "O":
                potentialBigBoards[y1][x1] = potentialBoards[y1][x1][2][0]
                points -= 1
        
    # big wins
    if potentialBigBoards[0][0] == potentialBigBoards[0][1] == potentialBigBoards[0][2] == "O":
        points -= 10

    if potentialBigBoards[1][0] == potentialBigBoards[1][1] == potentialBigBoards[1][2] == "O":
        points -= 10

    if potentialBigBoards[2][0] == potentialBigBoards[2][1] == potentialBigBoards[2][2] == "O":
        points -= 10

    if potentialBigBoards[0][0] == potentialBigBoards[1][0] == potentialBigBoards[2][0] == "O":
        points -= 10

    if potentialBigBoards[0][1] == potentialBigBoards[1][1] == potentialBigBoards[2][1] == "O":
        points -= 10

    if potentialBigBoards[0][2] == potentialBigBoards[1][2] == potentialBigBoards[2][2] == "O":
        points -= 10

    if potentialBigBoards[0][0] == potentialBigBoards[1][1] == potentialBigBoards[2][2] == "O":
        points -= 10
        
    if potentialBigBoards[2][0] == potentialBigBoards[1][1] == potentialBigBoards[0][2] == "O":
        points -= 10
    
    return [points,potentialBigBoards]
    
def minimaxBot():
    global board, bigBoard, difficulty, player, darkenPos, nextAreaFixed

    lookAhead = 0 # how many moves the bot looks ahead
    if difficulty == "easy":
        lookAhead = 0
    if difficulty == "medium":
        lookAhead = 2
    if difficulty == "hard":
        lookAhead = 6
    
    potentialBoards = []
    potentialBigBoards = []

    pdps = []

    # m = move
    for m1y1 in range(3): # possibleY1
        for m1x1 in range(3):
            for m1y2 in range(3):
                for m1x2 in range(3):
                    if board[m1y1][m1x1][m1y2][m1x2] == "" and bigBoard[m1y1][m1x1] == "" and (darkenPos == (m1x1, m1y1) or not nextAreaFixed):
                        boardNo = len(potentialBoards)

                        temp = copy(board)
                        temp[m1y1][m1x1][m1y2][m1x2] = "X"
                        potentialBoards.append([temp])
                        potentialBigBoards.append([checkPotentialCPUWins(temp, bigBoard)[1]])

                        pdp = (m1x2, m1y2)
                        pdps.append((m1x2, m1y2))
                        move = 0

                        if move < lookAhead:
                            for m2y1 in range(3):
                                for m2x1 in range(3):
                                    for m2y2 in range(3):
                                        for m2x2 in range(3):
                                            move = 0
                                            pdp = (m2x2, m2y2)

                                            if potentialBoards[boardNo][move][m2y1][m2x1][m2y2][m2x2] == ""\
                                                and potentialBigBoards[boardNo][move][m2y1][m2x1] == ""\
                                                    and (pdp == (m2x2, m2y2) or not nextAreaFixed):
                                                boardNo = len(potentialBoards)-1

                                                potentialBoards.append(copy(potentialBoards[boardNo]))

                                                temp = copy(potentialBoards[boardNo][move])
                                                temp[m2y1][m2x1][m2y2][m2x2] = "O"
                                                potentialBoards[-1].append(temp)
                                                potentialBigBoards[-1].append(checkPotentialCPUWins(temp, bigBoard)[1])

                                                move = 1
                                                pdp = (m2x2, m2y2)

                                                if move < lookAhead:
                                                    for m3y1 in range(3):
                                                        for m3x1 in range(3):
                                                            for m3y2 in range(3):
                                                                for m3x2 in range(3):
                                                                    move = 1
                                                                    pdp = (m3x2, m3y2)

                                                                    if potentialBoards[boardNo][move][m3y1][m3x1][m3y2][m3x2] == ""\
                                                                        and potentialBigBoards[boardNo][move][m3y1][m3x1] == ""\
                                                                            and (pdp == (m3x1, m3y1) or not nextAreaFixed):
                                                                        boardNo = len(potentialBoards)-1

                                                                        potentialBoards.append(copy(potentialBoards[boardNo]))

                                                                        temp = copy(potentialBoards[boardNo][move])
                                                                        temp[m3y1][m3x1][m3y2][m3x2] = "X"
                                                                        potentialBoards[-1].append(temp)
                                                                        potentialBigBoards[-1].append(checkPotentialCPUWins(temp, bigBoard)[1])

                                                                        move = 2
                                                                        pdp = (m3x2, m3y2)
    
    allMoves = []
    for possibility in range(len(potentialBoards)):
        allMoves.append(checkPotentialCPUWins(potentialBoards[possibility][-1], 
                                              potentialBigBoards[possibility][-1])[0])

    bestMove = allMoves.index(max(allMoves))
    board = potentialBoards[bestMove][0]
    bigBoard = potentialBigBoards[bestMove][0]
    darkenPos = pdps[bestMove]
    player = "O"

    if bigBoard[darkenPos[1]][darkenPos[0]] != "":
        nextAreaFixed = False

board = [[
        [["","",""],
         ["","",""],
         ["","",""]],
         
        [["","",""],
         ["","",""],
         ["","",""]],
         
        [["","",""],
         ["","",""],
         ["","",""]]
        ],
         

        [
        [["","",""],
         ["","",""],
         ["","",""]],
         
        [["","",""],
         ["","",""],
         ["","",""]],
         
        [["","",""],
         ["","",""],
         ["","",""]]
        ],
         

        [
        [["","",""],
         ["","",""],
         ["","",""]],
         
        [["","",""],
         ["","",""],
         ["","",""]],
         
        [["","",""],
         ["","",""],
         ["","",""]]
        ]]

bigBoard = [["","",""],
            ["","",""],
            ["","",""]]

boardRects = []
for y1 in range(3):
    boardRects.append([])
    for x1 in range(3):
        boardRects[y1].append([])
        for y2 in range(3):
            boardRects[y1][x1].append([])
            for x2 in range(3):
                boardRects[y1][x1][y2].append(pygame.Rect(x1 * (width/3) + x2 * (width/9), y1 * (width/3) + y2 * (width/9), width/9, width/9))

smallFont = pygame.font.SysFont("Arial", 32)
bigFont = pygame.font.SysFont("Arial", 192)

darken = pygame.Surface((width/3, width/3), pygame.SRCALPHA)
darken.fill((0, 0, 0, 50))

endScreen = pygame.Surface((width, width), pygame.SRCALPHA)
endScreen.fill((0, 0, 0, 150))

startScreen = pygame.Surface((width, width), pygame.SRCALPHA)
startScreen.fill((0, 0, 0, 160))

yesButton = pygame.Rect(width*0.2 - width*0.2/2, width*0.7, width*0.3, width*0.15)
noButton = pygame.Rect(width*0.7 - width*0.2/2, width*0.7, width*0.3, width*0.15)

pvpButton = pygame.Rect(width*0.2 - width*0.2/2, width*0.7, width*0.3, width*0.15)
cpuButton = pygame.Rect(width*0.7 - width*0.2/2, width*0.7, width*0.3, width*0.15)

easyButton = pygame.Rect(width*0.2, width*0.53, width*0.6, width*0.1)
mediumButton = pygame.Rect(width*0.2, width*0.68, width*0.6, width*0.1)
hardButton = pygame.Rect(width*0.2, width*0.83, width*0.6, width*0.1)

darkenPos = (0,0)
nextAreaFixed = False # if the next area is determined by the previous move or not
darkenTimer = 0

if random.randint(1,2) == 1:
    player = "X"
else:
    player = "O"

winner = ""
stage = "start"

mouseDown = False

mode = ""

difficulty = ""

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
    
    screen.fill((255,255,255))

    if nextAreaFixed == False:
        darkenTimer += 1
        if darkenTimer == 30:
            darkenTimer = 0
            if darkenPos[0] < 2:
                darkenPos = (darkenPos[0]+1, darkenPos[1])
            elif darkenPos[1] < 2:
                darkenPos = (0, darkenPos[1]+1)
            else:
                darkenPos = (0,0)

    screen.blit(darken, (darkenPos[0]*width/3, darkenPos[1]*width/3))
    
    # the lines
    for y1 in range(2):
        lineStart = (0, width/3 * (y1+1))
        lineEnd = (width, width/3 * (y1+1))
        pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 15)

    for x1 in range(2):
        lineStart = (width/3 * (x1+1), 0)
        lineEnd = (width/3 * (x1+1), width)
        pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 15)
    
    for y1 in range(3):
        for x1 in range(3):
            for y2 in range(2):
                lineStart = (width/3 * x1, width/3 * y1 + width/9 * (y2+1))
                lineEnd = (width/3 * (x1+1), width/3 * y1 + width/9 * (y2+1))
                pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 5)
                
            for x2 in range(2):
                lineStart = (width/3 * x1 + width/9 * (x2+1), width/3 * y1)
                lineEnd = (width/3 * x1 + width/9 * (x2+1), width/3 * (y1+1))
                pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 5)

    if stage == "start": # display screen :)
        screen.blit(startScreen, (0,0))

        text = pygame.font.SysFont("Arial", 128).render("SUPER", True, (255,255,255)) # TITLE
        textpos = text.get_rect(centerx=width/2, centery=width/3)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 96).render("TIC TAC TOE", True, (255,255,255)) # TITLE
        textpos = text.get_rect(centerx=width/2, centery=width/2)
        screen.blit(text, textpos)

        pygame.draw.rect(screen, (108, 157, 235), pvpButton, border_radius=20)
        pygame.draw.rect(screen, (0,255,0), cpuButton, border_radius=20)

        text = pygame.font.SysFont("Arial", 64).render("PvP", True, (0,0,0))
        textpos = text.get_rect(centerx=pvpButton.centerx, centery=pvpButton.centery)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 64).render("CPU", True, (0,0,0))
        textpos = text.get_rect(centerx=cpuButton.centerx, centery=cpuButton.centery)
        screen.blit(text, textpos)

        if pvpButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            mode = "pvp"
            stage = "playing"
            mouseDown = True
        elif cpuButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            mode = "cpu"
            stage = "difficulty"
            mouseDown = True
            player = "O"
    
    elif stage == "difficulty": # cpu choose difficulty
        screen.blit(startScreen, (0,0))

        text = pygame.font.SysFont("Arial", 100).render("DIFFICULTY", True, (255,255,255)) # TITLE
        textpos = text.get_rect(centerx=width/2, centery=width/4)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 82).render("SELECT", True, (255,255,255)) # TITLE
        textpos = text.get_rect(centerx=width/2, centery=width/2.5)
        screen.blit(text, textpos)

        pygame.draw.rect(screen, (0, 255, 0), easyButton, border_radius=20)
        pygame.draw.rect(screen, (255,128,0), mediumButton, border_radius=20)
        pygame.draw.rect(screen, (255, 0, 0), hardButton, border_radius=20)

        text = pygame.font.SysFont("Arial", 64).render("EASY", True, (0,0,0))
        textpos = text.get_rect(centerx=easyButton.centerx, centery=easyButton.centery)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 64).render("MEDIUM", True, (0,0,0))
        textpos = text.get_rect(centerx=mediumButton.centerx, centery=mediumButton.centery)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 64).render("HARD", True, (0,0,0))
        textpos = text.get_rect(centerx=hardButton.centerx, centery=hardButton.centery)
        screen.blit(text, textpos)

        if easyButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not mouseDown:
            difficulty = "easy"
            stage = "playing"
            mouseDown = True

        elif mediumButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not mouseDown:
            difficulty = "medium"
            stage = "playing"
            mouseDown = True
        
        elif hardButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not mouseDown:
            difficulty = "hard"
            stage = "playing"
            mouseDown = True

    elif stage == "playing":
        text = pygame.font.SysFont("Arial", 900).render(player, True, (200,200,200)) # whos turn is it
        textpos = text.get_rect(centerx=width/2, centery=width/2)
        screen.blit(text, textpos)

        for y1 in range(2):
            lineStart = (0, width/3 * (y1+1))
            lineEnd = (width, width/3 * (y1+1))
            pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 15)

        for x1 in range(2):
            lineStart = (width/3 * (x1+1), 0)
            lineEnd = (width/3 * (x1+1), width)
            pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 15)
        
        for y1 in range(3):
            for x1 in range(3):
                for y2 in range(2):
                    lineStart = (width/3 * x1, width/3 * y1 + width/9 * (y2+1))
                    lineEnd = (width/3 * (x1+1), width/3 * y1 + width/9 * (y2+1))
                    pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 5)
                    
                for x2 in range(2):
                    lineStart = (width/3 * x1 + width/9 * (x2+1), width/3 * y1)
                    lineEnd = (width/3 * x1 + width/9 * (x2+1), width/3 * (y1+1))
                    pygame.draw.line(screen, (0,0,0), lineStart, lineEnd, 5)
        
        if player == "X" and mode == "cpu":
            minimaxBot()

        # clicks
        for y1 in range(3):
            for x1 in range(3):
                for y2 in range(3):
                    for x2 in range(3):
                        if (not nextAreaFixed or darkenPos == (x1,y1)) and board[y1][x1][y2][x2] == "" and bigBoard[y1][x1] == "":
                            if boardRects[y1][x1][y2][x2].collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not mouseDown and ((player == "O" and mode == "cpu") or mode == "pvp"): # make variable for bot's choice and add or botChoice == (y1,x1,y2,x2)
                                board[y1][x1][y2][x2] = player
                                if player == "X":
                                    player = "O"
                                else:
                                    player = "X"

                                if bigBoard[y2][x2] == "":
                                    nextAreaFixed = True
                                    darkenPos = (x2,y2)
                                else:
                                    nextAreaFixed = False

                        # after click
                        text = smallFont.render(board[y1][x1][y2][x2], True, (0,0,0))
                        textpos = text.get_rect(centerx=x1 * (width/3) + x2 * (width/9) + width/18, centery=y1 * (width/3) + y2 * (width/9) + width/18)
                        screen.blit(text, textpos)
                
                text = bigFont.render(bigBoard[y1][x1], True, (0,0,0))
                textpos = text.get_rect(centerx=x1 * (width/3) + width/6, centery=y1 * (width/3) + width/6)
                screen.blit(text, textpos)
                
                checkWins()

                if bigBoard[y1][x1] != "" and darkenPos == (x1,y1):
                    nextAreaFixed = False
    
    else: # someone won
        # play again whatever stuff
        screen.blit(endScreen, (0,0))

        text = pygame.font.SysFont("Arial", 128).render(winner, True, (255,255,255))
        textpos = text.get_rect(centerx=width/2, y=width*0.2)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 64).render("Play again?", True, (255,255,255))
        textpos = text.get_rect(centerx=width/2, y=width*0.45)
        screen.blit(text, textpos)

        pygame.draw.rect(screen, (10, 150, 0), yesButton, border_radius=20)
        pygame.draw.rect(screen, (150, 0, 0), noButton, border_radius=20)

        text = pygame.font.SysFont("Arial", 64).render("Yes", True, (255,255,255))
        textpos = text.get_rect(centerx=yesButton.x + yesButton.w/2, centery=yesButton.y + yesButton.h/2)
        screen.blit(text, textpos)

        text = pygame.font.SysFont("Arial", 64).render("No", True, (255,255,255))
        textpos = text.get_rect(centerx=noButton.x + noButton.w/2, centery=noButton.y + noButton.h/2)
        screen.blit(text, textpos)

        if yesButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            stage = "playing"

            if random.randint(1,2) == 1:
                player = "X"
            else:
                player = "O"

            mouseDown = True

            board = [[
                    [["","",""],
                    ["","",""],
                    ["","",""]],
                    
                    [["","",""],
                    ["","",""],
                    ["","",""]],
                    
                    [["","",""],
                    ["","",""],
                    ["","",""]]
                    ],
                    

                    [
                    [["","",""],
                    ["","",""],
                    ["","",""]],
                    
                    [["","",""],
                    ["","",""],
                    ["","",""]],
                    
                    [["","",""],
                    ["","",""],
                    ["","",""]]
                    ],
                    

                    [
                    [["","",""],
                    ["","",""],
                    ["","",""]],
                    
                    [["","",""],
                    ["","",""],
                    ["","",""]],
                    
                    [["","",""],
                    ["","",""],
                    ["","",""]]
                    ]]

            bigBoard = [["","",""],
                        ["","",""],
                        ["","",""]]

            boardRects = []
            for y1 in range(3):
                boardRects.append([])
                for x1 in range(3):
                    boardRects[y1].append([])
                    for y2 in range(3):
                        boardRects[y1][x1].append([])
                        for x2 in range(3):
                            boardRects[y1][x1][y2].append(pygame.Rect(x1 * (width/3) + x2 * (width/9), y1 * (width/3) + y2 * (width/9), width/9, width/9))

            darkenPos = (0,0)
            nextAreaFixed = False # if the next area is determined by the previous move or not
            darkenTimer = 0

            winner = ""
        
        if noButton.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            pygame.quit()
            raise SystemExit
    
    # for the play again :)
    if not pygame.mouse.get_pressed()[0]:
        mouseDown = False

    pygame.display.flip()  # Refresh on-screen display
    clock.tick(60)         # wait until next frame (at 60 FPS)