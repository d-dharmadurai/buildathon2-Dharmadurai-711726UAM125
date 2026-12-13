# 🎮 CYBER ARENA — 360° Top-Down Shooter

> **One sentence:** Pilot a cyber-ship in a neon arena, aim in 360 degrees to blast incoming waves of enemies, and collect power-ups to survive as long as possible.

**Tool:** Pygame · **Made by:** Dharmadurai (711726UAM125) · **Event:** Buildathon 2

## 🕹️ How to play

| Key / Control | Action |
|---|---|
| W A S D / ← → ↑ ↓ | Move ship in 8 directions |
| Mouse Cursor | Aim ship in 360 degrees |
| Left Mouse Button (Hold) / SPACE | Fire lasers (auto-fire) |
| SPACE | Start / Restart game |

## ✨ Features
- **360-Degree Mouse Aiming & Smooth Movement:** Full diagonal vector movement paired with real-time trigonometric ship rotation toward the cursor.
- **Three Distinct Enemy Types & Escalating Waves:** Face fast red *Chasers*, agile yellow *Dashers*, and multi-hit purple *Tanks* with health bars as waves intensify every 12 kills.
- **Dynamic Power-Ups & Visual Juice:** Collect dropped **+25 HP** repairs, **Triple-Shot** spread lasers, and **Energy Shields**, backed by particle explosions, screen shake, floating combat text, and high-score tracking.

## ▶️ How to run
```powershell
# Install the library this game needs
pip install -r requirements.txt

# Start the game (a window opens)
python game.py
```

## 📸 Screenshot
![screenshot](image.png)

## 🧠 What I learned
- Using trigonometry (`math.atan2`, `math.cos`, `math.sin`) to calculate aiming angles, bullet trajectories, and rotated polygon vertices in Pygame.
- Managing multiple entity lists (bullets, enemies, power-ups, particles, and floating text) alongside state transitions (`start`, `playing`, `game_over`) at 60 FPS.

## 🔮 What I'd add next
- Synthesized laser, explosion, and power-up sound effects using `pygame.mixer`.
- Boss encounters every 5 waves with unique attack patterns.
