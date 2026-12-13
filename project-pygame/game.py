"""
CYBER ARENA — 360° Top-Down Shooter (Buildathon 2 Custom Project)

Run (terminal inside the project-pygame folder):
    python game.py
"""
import math
import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CYBER ARENA — 360° Shooter")
clock = pygame.time.Clock()

font_sm = pygame.font.SysFont(None, 24)
font_md = pygame.font.SysFont(None, 36)
font_lg = pygame.font.SysFont(None, 76)

# Colours
BG = (12, 14, 24)
GRID_COLOR = (22, 26, 44)
WHITE = (245, 245, 255)
CYAN = (0, 230, 255)
GOLD = (255, 215, 0)
RED = (255, 75, 90)
PURPLE = (180, 90, 255)
GREEN = (60, 235, 130)

PLAYER_SPEED = 5.5
BULLET_SPEED = 13


def spawn_enemy(wave):
    side = random.choice(["top", "bottom", "left", "right"])
    if side == "top":
        x, y = random.randint(0, WIDTH), -30
    elif side == "bottom":
        x, y = random.randint(0, WIDTH), HEIGHT + 30
    elif side == "left":
        x, y = -30, random.randint(0, HEIGHT)
    else:
        x, y = WIDTH + 30, random.randint(0, HEIGHT)

    roll = random.random()
    if wave >= 3 and roll < 0.25:
        return {
            "type": "tank",
            "x": float(x),
            "y": float(y),
            "radius": 22,
            "speed": 1.6 + wave * 0.1,
            "hp": 3 + wave // 3,
            "max_hp": 3 + wave // 3,
            "color": PURPLE,
            "points": 30,
        }
    elif wave >= 2 and roll < 0.55:
        return {
            "type": "dasher",
            "x": float(x),
            "y": float(y),
            "radius": 14,
            "speed": 3.8 + wave * 0.15,
            "hp": 1,
            "max_hp": 1,
            "color": GOLD,
            "points": 20,
        }
    else:
        return {
            "type": "chaser",
            "x": float(x),
            "y": float(y),
            "radius": 16,
            "speed": 2.5 + wave * 0.12,
            "hp": 1,
            "max_hp": 1,
            "color": RED,
            "points": 10,
        }


def spawn_powerup(x, y):
    if random.random() < 0.22:
        kind = random.choice(["heal", "triple", "shield"])
        color = GREEN if kind == "heal" else (GOLD if kind == "triple" else CYAN)
        powerups.append({"x": x, "y": y, "kind": kind, "color": color, "timer": 480})


def add_particles(x, y, color, count=14):
    for _ in range(count):
        ang = random.uniform(0, math.tau)
        spd = random.uniform(1.5, 5.5)
        particles.append({
            "x": x,
            "y": y,
            "vx": math.cos(ang) * spd,
            "vy": math.sin(ang) * spd,
            "life": random.randint(15, 28),
            "color": color,
        })


def add_floating_text(x, y, msg, color):
    floating_texts.append({"x": x, "y": y, "msg": msg, "color": color, "life": 35})


def reset_game():
    global player_x, player_y, hp, max_hp, shield, triple_timer
    global score, wave, kills, shoot_cooldown, shake
    global bullets, enemies, particles, powerups, floating_texts

    player_x, player_y = WIDTH / 2, HEIGHT / 2
    max_hp = 100
    hp = max_hp
    shield = False
    triple_timer = 0
    score = 0
    wave = 1
    kills = 0
    shoot_cooldown = 0
    shake = 0

    bullets = []
    enemies = [spawn_enemy(1) for _ in range(5)]
    particles = []
    powerups = []
    floating_texts = []


def draw_centered(text, font, color, y, offset_x=0, offset_y=0):
    surf = font.render(text, True, color)
    screen.blit(surf, surf.get_rect(center=(WIDTH // 2 + offset_x, y + offset_y)))


high_score = 0
reset_game()
state = "start"
running = True
# ---------- Main Loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    # ===== 2. UPDATE =====
    if state == "playing":
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
        dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])

        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        player_x = max(20, min(WIDTH - 20, player_x + dx * PLAYER_SPEED))
        player_y = max(20, min(HEIGHT - 20, player_y + dy * PLAYER_SPEED))

        mx, my = pygame.mouse.get_pos()
        aim_angle = math.atan2(my - player_y, mx - player_x)

        if shoot_cooldown > 0:
            shoot_cooldown -= 1
        if triple_timer > 0:
            triple_timer -= 1

        mouse_pressed = pygame.mouse.get_pressed()[0]
        if (mouse_pressed or keys[pygame.K_SPACE]) and shoot_cooldown == 0:
            shoot_cooldown = 9
            angles = [aim_angle]
            if triple_timer > 0:
                angles = [aim_angle - 0.18, aim_angle, aim_angle + 0.18]
            for a in angles:
                bullets.append({
                    "x": player_x + math.cos(a) * 22,
                    "y": player_y + math.sin(a) * 22,
                    "vx": math.cos(a) * BULLET_SPEED,
                    "vy": math.sin(a) * BULLET_SPEED,
                })

        for b in bullets[:]:
            b["x"] += b["vx"]
            b["y"] += b["vy"]
            if not (0 <= b["x"] <= WIDTH and 0 <= b["y"] <= HEIGHT):
                bullets.remove(b)

        target_enemies = 4 + wave * 2
        while len(enemies) < target_enemies:
            enemies.append(spawn_enemy(wave))

        for e in enemies[:]:
            ang = math.atan2(player_y - e["y"], player_x - e["x"])
            e["x"] += math.cos(ang) * e["speed"]
            e["y"] += math.sin(ang) * e["speed"]

            hit = False
            for b in bullets[:]:
                if math.hypot(b["x"] - e["x"], b["y"] - e["y"]) < e["radius"] + 5:
                    bullets.remove(b)
                    e["hp"] -= 1
                    add_particles(b["x"], b["y"], WHITE, count=5)
                    if e["hp"] <= 0:
                        add_particles(e["x"], e["y"], e["color"], count=18)
                        spawn_powerup(e["x"], e["y"])
                        pts = e["points"]
                        score += pts
                        kills += 1
                        if score > high_score:
                            high_score = score
                        add_floating_text(e["x"], e["y"], f"+{pts}", GOLD)
                        enemies.remove(e)
                        shake = 6
                        if kills % 12 == 0:
                            wave += 1
                            add_floating_text(WIDTH // 2, HEIGHT // 2 - 50, f"WAVE {wave}!", CYAN)
                    hit = True
                    break
            if hit:
                continue

            if math.hypot(player_x - e["x"], player_y - e["y"]) < e["radius"] + 16:
                add_particles(e["x"], e["y"], e["color"], count=16)
                enemies.remove(e)
                shake = 12
                if shield:
                    shield = False
                    add_floating_text(player_x, player_y - 25, "SHIELD BLOCKED!", CYAN)
                else:
                    hp -= 20
                    add_floating_text(player_x, player_y - 25, "-20 HP", RED)
                    if hp <= 0:
                        hp = 0
                        state = "game_over"

        for p in powerups[:]:
            p["timer"] -= 1
            if p["timer"] <= 0:
                powerups.remove(p)
                continue
            if math.hypot(player_x - p["x"], player_y - p["y"]) < 30:
                if p["kind"] == "heal":
                    hp = min(max_hp, hp + 25)
                    add_floating_text(p["x"], p["y"], "+25 HP", GREEN)
                elif p["kind"] == "triple":
                    triple_timer = 420
                    add_floating_text(p["x"], p["y"], "TRIPLE SHOT!", GOLD)
                elif p["kind"] == "shield":
                    shield = True
                    add_floating_text(p["x"], p["y"], "SHIELD ON!", CYAN)
                powerups.remove(p)

        for pt in particles[:]:
            pt["x"] += pt["vx"]
            pt["y"] += pt["vy"]
            pt["life"] -= 1
            if pt["life"] <= 0:
                particles.remove(pt)

        for ft in floating_texts[:]:
            ft["y"] -= 1
            ft["life"] -= 1
            if ft["life"] <= 0:
                floating_texts.remove(ft)

        if shake > 0:
            shake -= 1

    # ===== 3. DRAW =====
    ox = random.randint(-shake, shake) if shake > 0 else 0
    oy = random.randint(-shake, shake) if shake > 0 else 0

    screen.fill(BG)

    for gx in range(0, WIDTH, 50):
        pygame.draw.line(screen, GRID_COLOR, (gx + ox, 0), (gx + ox, HEIGHT))
    for gy in range(0, HEIGHT, 50):
        pygame.draw.line(screen, GRID_COLOR, (0, gy + oy), (WIDTH, gy + oy))

    if state == "start":
        draw_centered("CYBER ARENA", font_lg, CYAN, 190)
        draw_centered("WASD / Arrow Keys to Move   |   Mouse to Aim & Shoot", font_md, WHITE, 285)
        draw_centered("Collect Power-ups:  [+HP]   [Triple Shot]   [Shield]", font_sm, GOLD, 335)
        draw_centered("Press SPACE to Enter Arena", font_md, GREEN, 420)

    elif state == "playing":
        for p in powerups:
            px, py = int(p["x"] + ox), int(p["y"] + oy)
            pygame.draw.circle(screen, p["color"], (px, py), 12)
            pygame.draw.circle(screen, WHITE, (px, py), 12, 2)

        for b in bullets:
            bx, by = int(b["x"] + ox), int(b["y"] + oy)
            pygame.draw.circle(screen, GOLD, (bx, by), 5)

        for e in enemies:
            ex, ey = int(e["x"] + ox), int(e["y"] + oy)
            pygame.draw.circle(screen, e["color"], (ex, ey), e["radius"])
            pygame.draw.circle(screen, WHITE, (ex, ey), e["radius"], 2)
            if e["max_hp"] > 1:
                bar_w = 34
                fill_w = int(bar_w * (e["hp"] / e["max_hp"]))
                pygame.draw.rect(screen, (60, 20, 30), (ex - bar_w // 2, ey - e["radius"] - 10, bar_w, 5))
                pygame.draw.rect(screen, GREEN, (ex - bar_w // 2, ey - e["radius"] - 10, fill_w, 5))

        mx, my = pygame.mouse.get_pos()
        ang = math.atan2(my - player_y, mx - player_x)
        px, py = player_x + ox, player_y + oy

        nose = (px + math.cos(ang) * 22, py + math.sin(ang) * 22)
        left_wing = (px + math.cos(ang + 2.4) * 18, py + math.sin(ang + 2.4) * 18)
        right_wing = (px + math.cos(ang - 2.4) * 18, py + math.sin(ang - 2.4) * 18)
        pygame.draw.polygon(screen, CYAN, [nose, left_wing, right_wing])

        if shield:
            pygame.draw.circle(screen, CYAN, (int(px), int(py)), 28, 2)

        for pt in particles:
            pygame.draw.circle(screen, pt["color"], (int(pt["x"] + ox), int(pt["y"] + oy)), 3)

        for ft in floating_texts:
            surf = font_sm.render(ft["msg"], True, ft["color"])
            screen.blit(surf, (int(ft["x"] + ox - surf.get_width() // 2), int(ft["y"] + oy)))

        pygame.draw.rect(screen, (50, 20, 30), (20, 18, 200, 20), border_radius=4)
        pygame.draw.rect(screen, GREEN if hp > 35 else RED, (20, 18, int(200 * (hp / max_hp)), 20), border_radius=4)
        screen.blit(font_sm.render(f"HP: {hp}/{max_hp}", True, WHITE), (28, 20))

        screen.blit(font_md.render(f"Score: {score}", True, WHITE), (WIDTH // 2 - 60, 15))
        screen.blit(font_md.render(f"Wave {wave}", True, GOLD), (WIDTH - 120, 15))

        if triple_timer > 0:
            screen.blit(font_sm.render("TRIPLE SHOT ACTIVE", True, GOLD), (20, 46))

    else:
        draw_centered("ARENA OVERRUN", font_lg, RED, 190)
        draw_centered(f"Final Score: {score}   |   High Score: {high_score}", font_md, WHITE, 285)
        draw_centered(f"Reached Wave {wave}  ({kills} Enemies Destroyed)", font_sm, GOLD, 335)
        draw_centered("Press SPACE to Play Again", font_md, CYAN, 420)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()


