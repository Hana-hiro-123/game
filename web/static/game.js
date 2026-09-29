const player = {
    x: 100,
    y: 60,

    width: 40,
    height: 40,

    velocityY: 0,

    speed: 6,
    jumpPower: 14,

    gravity: 0.7,

    onGround: true
};


const playerElement =
    document.getElementById("player");

const gameArea =
    document.getElementById("game");

const groundHeight = 60;


function updatePlayer() {

    // Apply gravity
    player.velocityY -= player.gravity;

    // Apply vertical movement
    player.y += player.velocityY;


    // Prevent player from going below the ground
    if (player.y <= groundHeight) {

        player.y = groundHeight;

        player.velocityY = 0;

        player.onGround = true;
    }


    // Update visual position
    playerElement.style.left =
        `${player.x}px`;

    playerElement.style.bottom =
        `${player.y}px`;
}


function moveLeft() {

    player.x -= player.speed;


    if (player.x < 0) {
        player.x = 0;
    }
}


function moveRight() {

    player.x += player.speed;


    const maxX =
        gameArea.clientWidth - player.width;


    if (player.x > maxX) {
        player.x = maxX;
    }
}


function jump() {

    if (!player.onGround) {
        return;
    }


    player.velocityY =
        player.jumpPower;


    player.onGround = false;
}


function moveDown() {

    player.y -= 10;


    if (player.y < groundHeight) {

        player.y =
            groundHeight;
    }
}


function gameLoop() {

    updatePlayer();

    requestAnimationFrame(gameLoop);
}


gameLoop();