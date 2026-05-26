/**
 * 六角跳棋游戏状态管理
 */

class GameState {
    constructor(playerCount = 2) {
        if (![2, 3, 4, 6].includes(playerCount)) {
            throw new Error(`不支持 ${playerCount} 人对局，仅支持 2/3/4/6 人`);
        }

        this.playerCount = playerCount;
        this.board = new Board();
        this.rules = new Rules(this.board);
        this.players = [];
        this.currentPlayerId = 0;
        this.gameOver = false;
        this.winners = [];
        this.moveHistory = [];

        this._initPlayers();
    }

    _initPlayers() {
        for (let i = 0; i < this.playerCount; i++) {
            const color = PLAYER_COLORS[i];
            const player = new Player(i, color, `玩家 ${i + 1}`);
            const startPositions = Board.getStartPositions(this.playerCount, i);
            for (const pos of startPositions) {
                const piece = new Piece(pos, i, color);
                player.addPiece(piece);
            }
            this.players.push(player);
        }
    }

    get current_player() {
        return this.players[this.currentPlayerId];
    }

    getOccupiedPositions() {
        const occupied = new Set();
        for (const player of this.players) {
            for (const piece of player.pieces) {
                occupied.add(Board.posKey(piece.position));
            }
        }
        return occupied;
    }

    getPieceAt(pos) {
        for (const player of this.players) {
            const piece = player.getPieceAt(pos);
            if (piece) return piece;
        }
        return null;
    }

    getValidMovesForPiece(piece) {
        const occupied = this.getOccupiedPositions();
        occupied.delete(Board.posKey(piece.position));
        return this.rules.getAllValidMoves(piece.position, occupied);
    }

    isValidMove(piece, target) {
        if (piece.playerId !== this.currentPlayerId) return false;
        const occupied = this.getOccupiedPositions();
        occupied.delete(Board.posKey(piece.position));
        return this.rules.isValidMove(piece.position, target, occupied);
    }

    movePiece(piece, target) {
        if (!this.isValidMove(piece, target)) return false;

        const fromPos = piece.position.slice();
        piece.moveTo(target);

        this.moveHistory.push({
            playerId: piece.playerId,
            from: fromPos,
            to: target.slice(),
        });

        this._checkWin(piece.playerId);
        return true;
    }

    nextTurn() {
        if (this.gameOver) return;

        for (let i = 0; i < this.playerCount; i++) {
            this.currentPlayerId = (this.currentPlayerId + 1) % this.playerCount;
            if (!this.winners.includes(this.currentPlayerId)) {
                break;
            }
        }

        if (this.winners.length >= Math.max(1, this.playerCount - 1)) {
            this.gameOver = true;
        }
    }

    _checkWin(playerId) {
        if (this.winners.includes(playerId)) return;
        const player = this.players[playerId];
        const targetPositions = Board.getTargetPositions(this.playerCount, playerId);
        if (player.hasWon(targetPositions)) {
            this.winners.push(playerId);
            if (this.winners.length >= Math.max(1, this.playerCount - 1)) {
                this.gameOver = true;
            }
        }
    }

    reset() {
        this.currentPlayerId = 0;
        this.gameOver = false;
        this.winners = [];
        this.moveHistory = [];
        this.players = [];
        this._initPlayers();
    }
}

window.GameState = GameState;
