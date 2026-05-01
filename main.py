import pygame
import sys
import os
import random

# Initialize Pygame and Mixer for audio
pygame.init()
pygame.mixer.init()

# Setup Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong")

# Colors
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
DARK_GRAY = (47, 47, 47)  # Background from document
LINE_GRAY = (100, 100, 100) # Center line

# Settings
FPS = 60
WINNING_SCORE = 10
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 100
BALL_SIZE = 15

# Load Sounds
sound_paddle = None
sound_wall = None
sound_score = None

try:
    sound_paddle = pygame.mixer.Sound('paddle_hit.wav')
    sound_wall = pygame.mixer.Sound('wall_hit.wav')
    sound_score = pygame.mixer.Sound('score.wav')
    pygame.mixer.music.load('menu_music.wav')
except Exception as e:
    pass

# Fonts
try:
    font = pygame.font.Font(None, 74)
    small_font = pygame.font.Font(None, 36)
except Exception:
    font = pygame.font.SysFont(None, 74)
    small_font = pygame.font.SysFont(None, 36)

class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.speed = 400

    def move(self, up, down, dt):
        if up and self.rect.top > 0:
            self.rect.y -= int(self.speed * dt)
        if down and self.rect.bottom < HEIGHT:
            self.rect.y += int(self.speed * dt)

    def draw(self):
        pygame.draw.rect(screen, WHITE, self.rect)

class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)
        self.speed_x = 350
        self.speed_y = 350
        self.reset()
        
    def reset(self, serve_direction_x=None):
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        
        if serve_direction_x is not None:
            self.speed_x = serve_direction_x
        else:
            self.speed_x *= -1
            
        self.speed_y = random.choice([250, 300, 350]) * random.choice([-1, 1])

    def move(self, dt):
        self.rect.x += int(self.speed_x * dt)
        self.rect.y += int(self.speed_y * dt)

        # Top and Bottom collision
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.speed_y *= -1
            if self.rect.top < 0: self.rect.top = 0
            if self.rect.bottom > HEIGHT: self.rect.bottom = HEIGHT
            if sound_wall:
                sound_wall.play()

    def draw(self):
        # The document shows a white circular ball
        pygame.draw.ellipse(screen, WHITE, self.rect)

def play_sound(sound):
    if sound:
        sound.play()

def draw_score(score_left, score_right):
    text_left = small_font.render(str(score_left), True, WHITE)
    text_right = small_font.render(str(score_right), True, WHITE)
    # Positions based on document, placed in the top corners
    screen.blit(text_left, (20, 20))
    screen.blit(text_right, (WIDTH - 20 - text_right.get_width(), 20))

def draw_center_line():
    # Solid gray line in the document
    pygame.draw.line(screen, LINE_GRAY, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)

def main():
    clock = pygame.time.Clock()
    
    player1 = Paddle(10, HEIGHT // 2 - PADDLE_HEIGHT // 2) # closer to edge
    player2 = Paddle(WIDTH - 10 - PADDLE_WIDTH, HEIGHT // 2 - PADDLE_HEIGHT // 2)
    ball = Ball()

    score1 = 0
    score2 = 0
    particles = []

    def spawn_particles(x, y, direction_x):
        for _ in range(20):
            vx = random.uniform(50, 250) * direction_x
            vy = random.uniform(-200, 200)
            size = random.uniform(3, 6)
            particles.append({"x": x, "y": y, "vx": vx, "vy": vy, "life": 1.0, "size": size})

    state = "MENU" # "MENU", "PLAYING", "GAMEOVER"
    winner_text = ""
    
    menu_options = ["Start Game", "Quit"]
    selected_option = 0

    try:
        pygame.mixer.music.play(-1)
    except Exception:
        pass

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if state == "MENU":
                    if event.key == pygame.K_UP:
                        selected_option = (selected_option - 1) % len(menu_options)
                    elif event.key == pygame.K_DOWN:
                        selected_option = (selected_option + 1) % len(menu_options)
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        if selected_option == 0:
                            state = "PLAYING"
                            try:
                                pygame.mixer.music.load('play_music.wav')
                                pygame.mixer.music.play(-1)
                            except Exception:
                                pass
                            score1 = 0
                            score2 = 0
                            ball.reset(random.choice([-350, 350]))
                        elif selected_option == 1:
                            running = False
                elif state == "GAMEOVER":
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        state = "MENU"
                        try:
                            pygame.mixer.music.load('menu_music.wav')
                            pygame.mixer.music.play(-1)
                        except Exception:
                            pass
                elif state == "PLAYING":
                    if event.key == pygame.K_ESCAPE:
                        state = "MENU"
                        try:
                            pygame.mixer.music.load('menu_music.wav')
                            pygame.mixer.music.play(-1)
                        except Exception:
                            pass

        keys = pygame.key.get_pressed()

        if state == "PLAYING":
            player1.move(keys[pygame.K_w], keys[pygame.K_s], dt)
            player2.move(keys[pygame.K_UP], keys[pygame.K_DOWN], dt)
            ball.move(dt)

            if ball.rect.colliderect(player1.rect) and ball.speed_x < 0:
                ball.speed_x *= -1
                ball.speed_x += 10
                play_sound(sound_paddle)
                spawn_particles(ball.rect.left, ball.rect.centery, 1) # Particles to the right
            
            if ball.rect.colliderect(player2.rect) and ball.speed_x > 0:
                ball.speed_x *= -1
                ball.speed_x -= 10
                play_sound(sound_paddle)
                spawn_particles(ball.rect.right, ball.rect.centery, -1) # Particles to the left

            for p in reversed(particles):
                p["x"] += p["vx"] * dt
                p["y"] += p["vy"] * dt
                p["life"] -= dt * 2.5 # Exhausts in 0.4 seconds
                if p["life"] <= 0:
                    particles.remove(p)

            if ball.rect.left <= 0:
                score2 += 1
                play_sound(sound_score)
                ball.reset(-350) # Shoot left (towards player 1 who lost)
                
            if ball.rect.right >= WIDTH:
                score1 += 1
                play_sound(sound_score)
                ball.reset(350)  # Shoot right (towards player 2 who lost)
                
            if score1 >= WINNING_SCORE:
                state = "GAMEOVER"
                winner_text = "Player 1 win" # Exact text from doc
            elif score2 >= WINNING_SCORE:
                state = "GAMEOVER"
                winner_text = "Player 2 win"

        # Render
        screen.fill(DARK_GRAY) # Matches document background
        
        if state == "MENU":
            # Draw menu representation
            # The document shows simple horizontal lines for menu items, we add text for clarity.
            for i, option in enumerate(menu_options):
                color = YELLOW if i == selected_option else WHITE
                text = font.render(option, True, color)
                rect = text.get_rect(center=(WIDTH//2, HEIGHT//2 - 50 + i * 100))
                
                # Draw the line below the text to closely match wireframe aesthetic
                pygame.draw.line(screen, color, (rect.left, rect.bottom + 5), (rect.right, rect.bottom + 5), 4)
                screen.blit(text, rect)
                
        elif state == "PLAYING":
            draw_center_line()
            player1.draw()
            player2.draw()
            ball.draw()
            
            # Draw particles
            for p in particles:
                c_size = int(p["size"] * p["life"])
                if c_size > 0:
                    pygame.draw.circle(screen, WHITE, (int(p["x"]), int(p["y"])), c_size)
            
            draw_score(score1, score2)
            
        elif state == "GAMEOVER":
            draw_center_line()
            player1.draw()
            player2.draw()
            draw_score(score1, score2)
            
            # Show "Player X win" in center in yellow
            w_text = font.render(winner_text, True, YELLOW)
            w_rect = w_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(w_text, w_rect)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
