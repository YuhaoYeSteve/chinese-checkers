/**
 * 六角跳棋棋子
 */

class Piece {
    constructor(position, playerId, color) {
        this.position = position;
        this.playerId = playerId;
        this.color = color;
    }

    get q() { return this.position[0]; }
    get r() { return this.position[1]; }

    moveTo(newPosition) {
        this.position = newPosition;
    }

    equals(other) {
        return this.position[0] === other.position[0] &&
               this.position[1] === other.position[1] &&
               this.playerId === other.playerId;
    }
}

window.Piece = Piece;
