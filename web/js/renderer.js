/**
 * 六角跳棋 Canvas 渲染器 (JavaScript)
 */

const BG_COLOR = [10, 10, 26];
const GRID_COLOR_DIM = [0, 100, 100];
const HIGHLIGHT_COLOR = [255, 255, 255];
const VALID_MOVE_COLOR = [0, 255, 0];

// 平边朝上六边形的顶点角度（从正右方开始，每60度一个顶点）
const HEX_ANGLES = [0, 1, 2, 3, 4, 5].map(i => Math.PI / 3 * i + Math.PI / 6);

function rgbToCss(color) {
    return `rgb(${color[0]}, ${color[1]}, ${color[2]})`;
}

function rgbaToCss(color, alpha) {
    return `rgba(${color[0]}, ${color[1]}, ${color[2]}, ${alpha})`;
}

class CanvasRenderer {
    constructor(canvas, board, cellSize = 22) {
        this.canvas = canvas;
        this.ctx = canvas.getContext("2d");
        this.board = board;
        this.cellSize = this._calculateCellSize(canvas);
        this.hexRadius = this.cellSize * 0.9;
        this.pieceRadius = this.cellSize * 0.7;
        this.centerX = canvas.width / 2;
        this.centerY = canvas.height / 2 + 20;
        this.time = 0;
    }

    _calculateCellSize(canvas) {
        // 棋盘在轴向坐标中的范围
        // q: -8 到 8, r: -8 到 8
        // 像素宽度 = cellSize * (sqrt(3) * 8 + sqrt(3)/2 * 8) = cellSize * 12 * sqrt(3) ≈ cellSize * 20.78
        // 像素高度 = cellSize * (3/2 * 16) = cellSize * 24
        // 需要留边距，所以实际可用尺寸要减去边距
        const padding = 60;
        const availableWidth = canvas.width - padding * 2;
        const availableHeight = canvas.height - padding * 2 - 40; // 额外留出HUD空间

        // 根据宽度计算
        const sizeFromWidth = availableWidth / (12 * Math.sqrt(3));
        // 根据高度计算
        const sizeFromHeight = availableHeight / 24;

        // 取较小值确保棋盘完整显示
        const optimalSize = Math.min(sizeFromWidth, sizeFromHeight);
        // 限制最大和最小尺寸
        return Math.max(14, Math.min(28, optimalSize));
    }

    updateTime(dt) {
        this.time += dt;
    }

    axialToPixel(pos) {
        const q = pos[0];
        const r = pos[1];
        // 平边朝上六边形坐标转换
        const x = this.cellSize * (Math.sqrt(3) * q + Math.sqrt(3) / 2 * r);
        const y = this.cellSize * (3.0 / 2 * r);
        return [this.centerX + x, this.centerY + y];
    }

    drawHexagon(center, radius, color, width = 1) {
        const ctx = this.ctx;
        ctx.beginPath();
        for (let i = 0; i < 6; i++) {
            const angle = HEX_ANGLES[i];
            const px = center[0] + radius * Math.cos(angle);
            const py = center[1] + radius * Math.sin(angle);
            if (i === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.strokeStyle = rgbToCss(color);
        ctx.lineWidth = width;
        ctx.stroke();
    }

    drawGlowCircle(center, radius, color, glowRadius = 8) {
        const ctx = this.ctx;
        for (let i = 3; i > 0; i--) {
            const gr = radius + glowRadius * i;
            const gradient = ctx.createRadialGradient(
                center[0], center[1], radius,
                center[0], center[1], gr
            );
            const alpha = Math.max(0.04, 0.24 - i * 0.06);
            gradient.addColorStop(0, rgbaToCss(color, alpha));
            gradient.addColorStop(1, "rgba(0,0,0,0)");
            ctx.fillStyle = gradient;
            ctx.fillRect(center[0] - gr, center[1] - gr, gr * 2, gr * 2);
        }
        ctx.beginPath();
        ctx.arc(center[0], center[1], radius, 0, 2 * Math.PI);
        ctx.fillStyle = rgbToCss(color);
        ctx.fill();
        const highlight = [
            Math.min(255, color[0] + 80),
            Math.min(255, color[1] + 80),
            Math.min(255, color[2] + 80),
        ];
        ctx.beginPath();
        ctx.arc(
            center[0] - radius * 0.25,
            center[1] - radius * 0.25,
            radius * 0.35,
            0, 2 * Math.PI
        );
        ctx.fillStyle = rgbToCss(highlight);
        ctx.fill();
    }

    renderBoard(validMoves) {
        const validSet = validMoves || new Set();
        for (const pos of this.board.all_positions) {
            const pixel = this.axialToPixel(pos);
            const key = Board.posKey(pos);
            if (validSet.has(key)) {
                const pulse = Math.abs(Math.sin(this.time * 4));
                const color = [
                    Math.floor(VALID_MOVE_COLOR[0] * (0.3 + 0.7 * pulse)),
                    Math.floor(VALID_MOVE_COLOR[1] * (0.3 + 0.7 * pulse)),
                    Math.floor(VALID_MOVE_COLOR[2] * (0.3 + 0.7 * pulse)),
                ];
                this.drawHexagon(pixel, this.hexRadius, color, 2);
            } else {
                this.drawHexagon(pixel, this.hexRadius, GRID_COLOR_DIM, 1);
            }
        }
    }

    renderPieces(pieces, selectedPiece) {
        for (const piece of pieces) {
            const pixel = this.axialToPixel(piece.position);
            const color = PLAYER_COLORS_RGB[piece.playerId % PLAYER_COLORS_RGB.length];

            if (selectedPiece && piece === selectedPiece) {
                const pulse = 0.5 + 0.5 * Math.abs(Math.sin(this.time * 6));
                const glow = 12 * pulse;
                this.drawGlowCircle(pixel, this.pieceRadius, color, glow);
                const ctx = this.ctx;
                ctx.beginPath();
                ctx.arc(pixel[0], pixel[1], this.pieceRadius + 4, 0, 2 * Math.PI);
                ctx.strokeStyle = rgbToCss(HIGHLIGHT_COLOR);
                ctx.lineWidth = 2;
                ctx.stroke();
            } else {
                this.drawGlowCircle(pixel, this.pieceRadius, color);
            }
        }
    }

    renderHud(currentPlayer, gameOver, winners) {
        const ctx = this.ctx;
        ctx.font = '24px "Hiragino Sans GB", "PingFang SC", "Microsoft YaHei", sans-serif';
        let text, color;
        if (gameOver && winners && winners.length > 0) {
            text = `游戏结束! 获胜者: 玩家 ${winners[0] + 1}`;
            color = "#ffd700";
        } else {
            text = `当前回合: ${currentPlayer.name}`;
            const c = PLAYER_COLORS_RGB[currentPlayer.id];
            color = rgbToCss(c);
        }
        ctx.fillStyle = color;
        ctx.fillText(text, 20, 36);
    }

    render(gameState, selectedPiece, validMoves) {
        const ctx = this.ctx;
        ctx.fillStyle = rgbToCss(BG_COLOR);
        ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);

        const allPieces = [];
        for (const player of gameState.players) {
            allPieces.push(...player.pieces);
        }

        this.renderBoard(validMoves);
        this.renderPieces(allPieces, selectedPiece);
        this.renderHud(gameState.current_player, gameState.gameOver, gameState.winners);
    }

    getPositionAtPixel(pixel) {
        const x = pixel[0];
        const y = pixel[1];
        const dx = x - this.centerX;
        const dy = y - this.centerY;

        // 平边朝上六边形的逆转换
        const r = dy / (this.cellSize * 1.5);
        const q = (dx / (this.cellSize * Math.sqrt(3))) - r / 2;

        let x3 = q, z3 = r, y3 = -x3 - z3;
        let rx = Math.round(x3), ry = Math.round(y3), rz = Math.round(z3);

        const dxDiff = Math.abs(rx - x3);
        const dyDiff = Math.abs(ry - y3);
        const dzDiff = Math.abs(rz - z3);

        if (dxDiff > dyDiff && dxDiff > dzDiff) rx = -ry - rz;
        else if (dyDiff > dzDiff) ry = -rx - rz;
        else rz = -rx - ry;

        const pos = [rx, rz];
        if (this.board.isValidPos(pos)) {
            const px = this.axialToPixel(pos);
            const dist = Math.hypot(x - px[0], y - px[1]);
            if (dist <= this.hexRadius) return pos;
        }
        return null;
    }
}

window.CanvasRenderer = CanvasRenderer;
