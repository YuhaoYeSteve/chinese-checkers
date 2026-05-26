/**
 * 六角跳棋玩家
 */

const PLAYER_COLORS = [
    "#ff0040",
    "#00ff80",
    "#ffff00",
    "#ff00ff",
    "#00ffff",
    "#ff8000",
];

const PLAYER_COLORS_RGB = [
    [255, 0, 64],
    [0, 255, 128],
    [255, 255, 0],
    [255, 0, 255],
    [0, 255, 255],
    [255, 128, 0],
];

class Player {
    constructor(playerId, color, name) {
        this.id = playerId;
        this.color = color;
        this.name = name || `玩家 ${playerId + 1}`;
        this._pieces = [];
    }

    get pieces() {
        return this._pieces.slice();
    }

    get pieceCount() {
        return this._pieces.length;
    }

    addPiece(piece) {
        this._pieces.push(piece);
    }

    getPieceAt(position) {
        return this._pieces.find(p =>
            p.position[0] === position[0] && p.position[1] === position[1]
        ) || null;
    }

    hasPieceAt(position) {
        return this.getPieceAt(position) !== null;
    }

    hasWon(targetPositions) {
        if (this._pieces.length === 0) return false;
        const targetSet = new Set(targetPositions.map(p => `${p[0]},${p[1]}`));
        return this._pieces.every(p => targetSet.has(`${p.position[0]},${p.position[1]}`));
    }
}

window.Player = Player;
window.PLAYER_COLORS = PLAYER_COLORS;
window.PLAYER_COLORS_RGB = PLAYER_COLORS_RGB;
