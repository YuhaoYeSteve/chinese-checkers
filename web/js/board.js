/**
 * 六角跳棋棋盘数据模型
 */

const DIRECTIONS = [
    [1, 0],
    [1, -1],
    [0, -1],
    [-1, 0],
    [-1, 1],
    [0, 1],
];

const NORTH_TRIANGLE = new Set([
    "4,-8", "3,-7", "4,-7", "2,-6", "3,-6", "4,-6", "1,-5", "2,-5", "3,-5", "4,-5",
]);

const NORTH_EAST_TRIANGLE = new Set([
    "8,-4", "7,-4", "7,-3", "6,-4", "6,-3", "6,-2", "5,-4", "5,-3", "5,-2", "5,-1",
]);

const SOUTH_EAST_TRIANGLE = new Set([
    "4,4", "4,3", "3,4", "4,2", "3,3", "2,4", "4,1", "3,2", "2,3", "1,4",
]);

const SOUTH_TRIANGLE = new Set([
    "-4,8", "-3,7", "-4,7", "-2,6", "-3,6", "-4,6", "-1,5", "-2,5", "-3,5", "-4,5",
]);

const SOUTH_WEST_TRIANGLE = new Set([
    "-8,4", "-7,4", "-7,3", "-6,4", "-6,3", "-6,2", "-5,4", "-5,3", "-5,2", "-5,1",
]);

const NORTH_WEST_TRIANGLE = new Set([
    "-4,-4", "-4,-3", "-3,-4", "-4,-2", "-3,-3", "-2,-4", "-4,-1", "-3,-2", "-2,-3", "-1,-4",
]);

const CORNER_TRIANGLES = [
    NORTH_TRIANGLE,
    NORTH_EAST_TRIANGLE,
    SOUTH_EAST_TRIANGLE,
    SOUTH_TRIANGLE,
    SOUTH_WEST_TRIANGLE,
    NORTH_WEST_TRIANGLE,
];

const LAYOUTS = {
    2: [0, 3],
    3: [0, 2, 4],
    4: [0, 1, 3, 4],
    6: [0, 1, 2, 3, 4, 5],
};

class Board {
    constructor() {
        this._allPositions = new Set();
        this._buildPositions();
    }

    _buildPositions() {
        const CENTER_HEX = [
            [0, 0],
            [1, 0], [1, -1], [0, -1], [-1, 0], [-1, 1], [0, 1],
            [2, 0], [2, -1], [2, -2], [1, -2], [0, -2], [-1, -1],
            [-2, 0], [-2, 1], [-2, 2], [-1, 2], [0, 2], [1, 1],
            [3, 0], [3, -1], [3, -2], [3, -3], [2, -3], [1, -3],
            [0, -3], [-1, -2], [-2, -1], [-3, 0], [-3, 1], [-3, 2],
            [-3, 3], [-2, 3], [-1, 3], [0, 3], [1, 2], [2, 1],
            [4, 0], [4, -1], [4, -2], [4, -3], [4, -4], [3, -4],
            [2, -4], [1, -4], [0, -4], [-1, -3], [-2, -2], [-3, -1],
            [-4, 0], [-4, 1], [-4, 2], [-4, 3], [-4, 4], [-3, 4],
            [-2, 4], [-1, 4], [0, 4], [1, 3], [2, 2], [3, 1],
        ];

        for (const pos of CENTER_HEX) {
            this._allPositions.add(Board.posKey(pos));
        }

        for (const triangle of CORNER_TRIANGLES) {
            for (const posStr of triangle) {
                this._allPositions.add(posStr);
            }
        }
    }

    static posKey(pos) {
        return `${pos[0]},${pos[1]}`;
    }

    static fromKey(key) {
        return key.split(",").map(Number);
    }

    get all_positions() {
        const result = [];
        for (const key of this._allPositions) {
            result.push(Board.fromKey(key));
        }
        return result;
    }

    get position_count() {
        return this._allPositions.size;
    }

    isValidPos(pos) {
        return this._allPositions.has(Board.posKey(pos));
    }

    getNeighbors(pos) {
        const q = pos[0], r = pos[1];
        const neighbors = [];
        for (const [dq, dr] of DIRECTIONS) {
            const neighbor = [q + dq, r + dr];
            if (this.isValidPos(neighbor)) {
                neighbors.push(neighbor);
            }
        }
        return neighbors;
    }

    getJumpDestinations(pos, occupied) {
        const q = pos[0], r = pos[1];
        const destinations = [];
        for (const [dq, dr] of DIRECTIONS) {
            const mid = [q + dq, r + dr];
            const dest = [q + 2 * dq, r + 2 * dr];
            if (occupied.has(Board.posKey(mid)) && this.isValidPos(dest) && !occupied.has(Board.posKey(dest))) {
                destinations.push(dest);
            }
        }
        return destinations;
    }

    static getStartPositions(playerCount, playerId) {
        const cornerIndex = LAYOUTS[playerCount][playerId];
        const triangle = CORNER_TRIANGLES[cornerIndex];
        const result = [];
        for (const posStr of triangle) {
            result.push(posStr.split(",").map(Number));
        }
        return result;
    }

    static getTargetPositions(playerCount, playerId) {
        const cornerIndex = LAYOUTS[playerCount][playerId];
        const targetCorner = (cornerIndex + 3) % 6;
        const triangle = CORNER_TRIANGLES[targetCorner];
        const result = [];
        for (const posStr of triangle) {
            result.push(posStr.split(",").map(Number));
        }
        return result;
    }
}

window.Board = Board;
