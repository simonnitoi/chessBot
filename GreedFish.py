import chess
import random
import time

pieceValues = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def getBoardValue(board):

    if board.is_checkmate():
        if board.turn == chess.BLACK:
            return 9999
        if board.turn == chess.WHITE:
            return -9999
    
    if board.is_game_over():
        return 0

    boardValue = 0
    map = board.piece_map()
    for square, piece in map.items():
        pieceValue = pieceValues[piece.piece_type]
        if piece.color == chess.WHITE:
            boardValue += pieceValue
        else:
            boardValue -= pieceValue
    return boardValue

def quietSearch(board,qDepth,startTime,timeLimit,alpha=-9999,beta=9999):
    if time.perf_counter()-startTime > timeLimit:
        return "aborted"

    captures = [move for move in board.legal_moves if board.is_capture(move)]

    if len(captures) == 0 or qDepth == 0:
        return getBoardValue(board)
    
    if board.turn == chess.WHITE:
        maxEval = getBoardValue(board)

        if maxEval >= beta:
            return maxEval

        alpha = max(alpha,maxEval)

        for capture in captures:
            board.push(capture)
            eval = quietSearch(board, qDepth-1,startTime,timeLimit, alpha,beta)
            board.pop()

            if eval == "aborted" or eval == 9999:
                return eval

            maxEval = max(maxEval,eval)
            alpha = max(alpha,eval)
            if beta <= alpha:
                break
        return maxEval
    
    if board.turn == chess.BLACK:
        minEval = getBoardValue(board)

        if minEval <= alpha:
            return minEval

        beta = min(beta,minEval)

        for capture in captures:
            board.push(capture)
            eval = quietSearch(board, qDepth-1,startTime,timeLimit, alpha,beta)
            board.pop()

            if eval == "aborted" or eval == -9999:
                return eval

            minEval = min(minEval,eval)
            beta = min(beta,eval)
            if beta <= alpha:
                break
        return minEval

def minimax(board,depth,qDepth,alpha,beta,startTime,timeLimit):
    if time.perf_counter()-startTime > timeLimit:
        return "aborted"

    if board.is_game_over():
        return getBoardValue(board)

    if depth == 0:
        return quietSearch(board,qDepth,startTime,timeLimit,alpha,beta)
    
    if board.turn == chess.WHITE:
        maxEval = -9999
        moves = list(board.legal_moves)
        moves.sort(key=lambda move: board.is_capture(move), reverse=True)
        for move in moves:
            board.push(move)
            eval = minimax(board, depth-1, qDepth, alpha,beta,startTime,timeLimit)
            board.pop()

            if eval == "aborted" or eval == 9999:
                return eval

            maxEval = max(maxEval,eval)
            alpha = max(alpha,eval)
            if beta <= alpha:
                break
        return maxEval
    
    if board.turn == chess.BLACK:
        minEval = 9999
        moves = list(board.legal_moves)
        moves.sort(key=lambda move: board.is_capture(move), reverse=True)
        for move in moves:
            board.push(move)
            eval = minimax(board, depth-1, qDepth, alpha,beta,startTime,timeLimit)
            board.pop()

            if eval == "aborted" or eval == -9999:
                return eval

            minEval = min(minEval,eval)
            beta = min(beta,eval)
            if beta <= alpha:
                break
        return minEval

def getMove(board,timeLimit):

    startTime = time.perf_counter()

    moves = list(board.legal_moves)
    random.shuffle(moves)
    moves.sort(key=lambda move: board.is_capture(move), reverse=True)

    currentDepth = 0
    bestMoveSoFar = moves[0]

    while True:
        currentDepth += 1
        alpha=-9999
        beta=9999

        qDepth = (currentDepth + 1) // 2 + 1

        if board.turn == chess.WHITE:
            bestMove = moves[0]
            for move in moves:
                board.push(move)
                eval = minimax(board,currentDepth-1,qDepth,alpha,beta,startTime,timeLimit)
                board.pop()

                if eval == "aborted":
                    break

                if eval == 9999:
                    return move

                if eval > alpha:
                    bestMove = move
                    alpha = eval
        
        if board.turn == chess.BLACK:
            bestMove = moves[0]
            for move in moves:
                board.push(move)
                eval = minimax(board,currentDepth-1,qDepth,alpha,beta,startTime,timeLimit)
                board.pop()

                if eval == "aborted":
                    break

                if eval == -9999:
                    return move

                if eval < beta:
                    bestMove = move
                    beta = eval

        if eval == "aborted":
            break
        
        bestMoveSoFar = bestMove

        moves.remove(bestMoveSoFar)
        moves.insert(0, bestMoveSoFar)

    print(f"CALCULATIONS -> depth<{currentDepth-1}> qDepth<{currentDepth // 2 + 1}>")
    return bestMoveSoFar