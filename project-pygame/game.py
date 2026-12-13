import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ATARI BREAKOUT")

# Game clock
clock = pygame.time.Clock()

# Colors
BLACK = (15, 15, 30)
WHITE = (255, 255, 255)
RED = (255, 70, 70)
BLUE = (50, 150, 255)
GREEN = (50, 220, 100)
YELLOW = (255, 220, 50)
PURPLE = (180, 80, 255)
ORANGE = (255, 150, 50)

# Fonts
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 65)

# Paddle properties
paddle_width = 120
paddle_height = 15
paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 50
paddle_speed = 8

# Ball properties
ball_radius = 10
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 5
ball_speed_y = -5

# Game variables
score = 0
lives = 3
game_state = "START"

# Brick properties
brick_rows = 5
brick_columns = 10
brick_width = 70
brick_height = 25
brick_gap = 8

bricks = []

brick_colors = [
    RED, ORANGE, YELLOW, GREEN, BLUE
]


# Create bricks
def create_bricks():

    global bricks

    bricks = []

    for row in range(brick_rows):

        for column in range(brick_columns):

            x = 25 + column * (brick_width + brick_gap)
            y = 70 + row * (brick_height + brick_gap)

            brick = pygame.Rect(
                x, y, brick_width, brick_height
            )

            bricks.append((brick, brick_colors[row]))


# Reset ball and paddle
def reset_ball():

    global ball_x, ball_y
    global ball_speed_x, ball_speed_y
    global paddle_x

    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2

    ball_speed_x = random.choice([-5, 5])
    ball_speed_y = -5

    paddle_x = WIDTH // 2 - paddle_width // 2


# Start new game
def new_game():

    global score, lives, game_state

    score = 0
    lives = 3

    create_bricks()
    reset_ball()

    game_state = "PLAYING"


# Draw text
def draw_text(text, font, color, x, y):

    image = font.render(text, True, color)

    screen.blit(
        image,
        (x - image.get_width() // 2,
         y - image.get_height() // 2)
    )


# Main game loop
create_bricks()

running = True

while running:

    clock.tick(60)

    screen.fill(BLACK)

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if game_state == "START":

                if event.key == pygame.K_SPACE:
                    new_game()

            elif game_state in ["GAME_OVER", "WIN"]:

                if event.key == pygame.K_SPACE:
                    new_game()

    # Game starting screen
    if game_state == "START":

        draw_text(
            "ATARI BREAKOUT",
            big_font, YELLOW,
            WIDTH // 2, 200
        )

        draw_text(
            "Break all the bricks!",
            font, WHITE,
            WIDTH // 2, 280
        )

        draw_text(
            "Press SPACE to Start",
            font, GREEN,
            WIDTH // 2, 370
        )

    # Playing state
    elif game_state == "PLAYING":

        keys = pygame.key.get_pressed()

        # Paddle movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:

            paddle_x -= paddle_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:

            paddle_x += paddle_speed

        # Keep paddle inside screen
        paddle_x = max(
            0,
            min(WIDTH - paddle_width, paddle_x)
        )

        # Create paddle
        paddle = pygame.Rect(
            paddle_x,
            paddle_y,
            paddle_width,
            paddle_height
        )

        # Ball movement
        ball_x += ball_speed_x
        ball_y += ball_speed_y

        ball_rect = pygame.Rect(
            ball_x - ball_radius,
            ball_y - ball_radius,
            ball_radius * 2,
            ball_radius * 2
        )

        # Wall collision
        if ball_x - ball_radius <= 0:

            ball_speed_x = abs(ball_speed_x)

        if ball_x + ball_radius >= WIDTH:

            ball_speed_x = -abs(ball_speed_x)

        if ball_y - ball_radius <= 0:

            ball_speed_y = abs(ball_speed_y)

        # Paddle collision
        if ball_rect.colliderect(paddle) and ball_speed_y > 0:

            ball_speed_y = -abs(ball_speed_y)

            # Change direction based on paddle hit position
            hit_position = (
                ball_x - paddle.centerx
            ) / (paddle_width / 2)

            ball_speed_x = hit_position * 6

        # Brick collision
        for brick, color in bricks:

            if ball_rect.colliderect(brick):

                bricks.remove((brick, color))

                ball_speed_y *= -1

                score += 10

                break

        # Ball falls below screen
        if ball_y > HEIGHT:

            lives -= 1

            if lives <= 0:

                game_state = "GAME_OVER"

            else:

                reset_ball()

        # Check winning condition
        if len(bricks) == 0:

            game_state = "WIN"

        # Draw bricks
        for brick, color in bricks:

            pygame.draw.rect(
                screen,
                color,
                brick,
                border_radius=5
            )

        # Draw paddle
        pygame.draw.rect(
            screen,
            BLUE,
            paddle,
            border_radius=8
        )

        # Draw ball
        pygame.draw.circle(
            screen,
            WHITE,
            (int(ball_x), int(ball_y)),
            ball_radius
        )

        # Display score
        score_text = font.render(
            f"Score: {score}", True, WHITE
        )

        screen.blit(score_text, (20, 20))

        # Display lives
        lives_text = font.render(
            f"Lives: {lives}", True, WHITE
        )

        screen.blit(lives_text, (650, 20))

    # Game over screen
    elif game_state == "GAME_OVER":

        draw_text(
            "GAME OVER!",
            big_font, RED,
            WIDTH // 2, 220
        )

        draw_text(
            f"Final Score: {score}",
            font, WHITE,
            WIDTH // 2, 300
        )

        draw_text(
            "Press SPACE to Restart",
            font, GREEN,
            WIDTH // 2, 380
        )

    # Winning screen
    elif game_state == "WIN":

        draw_text(
            "YOU WIN!",
            big_font, GREEN,
            WIDTH // 2, 220
        )

        draw_text(
            f"Final Score: {score}",
            font, WHITE,
            WIDTH // 2, 300
        )

        draw_text(
            "Press SPACE to Play Again",
            font, YELLOW,
            WIDTH // 2, 380
        )

    # Update display
    pygame.display.update()


# Quit pygame
pygame.quit()
sys.exit()