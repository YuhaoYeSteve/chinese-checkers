/**
 * 六角跳棋 - 主入口
 */

const SCREEN_WIDTH = 900;
const SCREEN_HEIGHT = 700;

let gameState = null;
let renderer = null;
let selectedPiece = null;
let validMoves = null;
let animationId = null;
let lastTime = 0;

function showScene(sceneId) {
    ['main-menu', 'player-select', 'game-container'].forEach(sid => {
        const el = document.getElementById(sid);
        if (sid === sceneId) el.classList.add('active');
        else el.classList.remove('active');
    });
    const overlay = document.getElementById('game-over-overlay');
    if (overlay) overlay.classList.remove('active');
}

function gotoMenu() {
    stopGameLoop();
    gameState = null;
    renderer = null;
    selectedPiece = null;
    validMoves = null;
    showScene('main-menu');
}

function gotoPlayerSelect() {
    showScene('player-select');
}

function startGame(playerCount) {
    gameState = new GameState(playerCount);
    const canvas = document.getElementById('game-canvas');
    renderer = new CanvasRenderer(canvas, gameState.board);
    selectedPiece = null;
    validMoves = new Set();
    showScene('game-container');
    lastTime = performance.now();
    gameLoop(lastTime);
}

function stopGameLoop() {
    if (animationId !== null) {
        cancelAnimationFrame(animationId);
        animationId = null;
    }
}

function handleClick(event) {
    if (!gameState || gameState.gameOver) {
        gotoMenu();
        return;
    }

    const canvas = document.getElementById('game-canvas');
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    const clickedPos = renderer.getPositionAtPixel([x, y]);

    if (!clickedPos) {
        selectedPiece = null;
        validMoves = new Set();
        return;
    }

    // 检查是否点击了可移动位置
    if (selectedPiece && validMoves.has(Board.posKey(clickedPos))) {
        if (gameState.movePiece(selectedPiece, clickedPos)) {
            selectedPiece = null;
            validMoves = new Set();
            gameState.nextTurn();
        }
        return;
    }

    // 检查是否点击了当前玩家的棋子
    const piece = gameState.getPieceAt(clickedPos);
    if (piece && piece.playerId === gameState.currentPlayerId) {
        selectedPiece = piece;
        const moves = gameState.getValidMovesForPiece(piece);
        validMoves = new Set(moves.map(m => Board.posKey(m)));
    } else {
        selectedPiece = null;
        validMoves = new Set();
    }
}

function handleKey(event) {
    if (event.key === 'Escape') gotoMenu();
}

function gameLoop(timestamp) {
    const dt = (timestamp - lastTime) / 1000.0;
    lastTime = timestamp;

    if (renderer && gameState) {
        renderer.updateTime(dt);
        renderer.render(gameState, selectedPiece, validMoves);

        if (gameState.gameOver) {
            const overlay = document.getElementById('game-over-overlay');
            const winners = gameState.winners;
            const text = winners.length > 0
                ? `玩家 ${winners[0] + 1} 获胜!`
                : '游戏结束!';
            document.getElementById('game-over-text').textContent = text;
            overlay.classList.add('active');
        }
    }

    animationId = requestAnimationFrame(gameLoop);
}

// 初始化
document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('btn-start').addEventListener('click', gotoPlayerSelect);
    document.getElementById('btn-quit').addEventListener('click', () => window.close());

    [2, 3, 4, 6].forEach(count => {
        document.getElementById(`btn-players-${count}`).addEventListener('click', () => startGame(count));
    });

    document.getElementById('btn-back').addEventListener('click', gotoMenu);

    const canvas = document.getElementById('game-canvas');
    canvas.width = SCREEN_WIDTH;
    canvas.height = SCREEN_HEIGHT;
    canvas.addEventListener('click', handleClick);
    document.addEventListener('keydown', handleKey);
});
