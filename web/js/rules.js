/**
 * 六角跳棋规则引擎
 */

class Rules {
    constructor(board) {
        this.board = board;
    }

    getSingleStepMoves(pos, occupied) {
        const neighbors = this.board.getNeighbors(pos);
        return neighbors.filter(n => !occupied.has(Board.posKey(n)));
    }

    getJumpMoves(pos, occupied) {
        return this.board.getJumpDestinations(pos, occupied);
    }

    getAllReachable(pos, occupied) {
        const reachable = new Set();
        const queue = [pos];
        const visited = new Set([Board.posKey(pos)]);

        while (queue.length > 0) {
            const current = queue.shift();
            const jumps = this.board.getJumpDestinations(current, occupied);
            for (const dest of jumps) {
                const key = Board.posKey(dest);
                if (!visited.has(key)) {
                    visited.add(key);
                    reachable.add(key);
                    queue.push(dest);
                }
            }
        }

        const result = [];
        for (const key of reachable) {
            result.push(Board.fromKey(key));
        }
        return result;
    }

    getAllValidMoves(pos, occupied) {
        const jumpReachable = this.getAllReachable(pos, occupied);
        if (jumpReachable.length > 0) {
            return jumpReachable;
        }
        return this.getSingleStepMoves(pos, occupied);
    }

    isValidMove(fromPos, toPos, occupied) {
        if (occupied.has(Board.posKey(toPos))) return false;
        if (!this.board.isValidPos(toPos)) return false;
        const validMoves = this.getAllValidMoves(fromPos, occupied);
        return validMoves.some(m => m[0] === toPos[0] && m[1] === toPos[1]);
    }
}

window.Rules = Rules;
