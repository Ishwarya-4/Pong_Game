# 🏓 Pong Game

A two-player recreation of the classic Pong arcade game built with Python's `turtle` module, using Object-Oriented Programming. Both players control paddles on opposite sides of the screen, and the ball speeds up with every successful hit — making each rally more intense than the last.

---

## 🎮 Gameplay

Two players share the same keyboard to compete head-to-head. The ball bounces off the top and bottom walls and off each paddle. If a player fails to return the ball, their opponent scores a point and the ball resets to centre. The game runs indefinitely — click the window to exit.

---

## 🗂️ Project Structure

```
Pong_Game/
├── main.py          # Game loop — screen setup, key bindings, collision detection, scoring
├── paddle.py        # Paddle class (movement with boundary clamping)
├── ball.py          # Ball class (movement, bouncing, speed escalation, reset)
└── scoreboard.py    # ScoreBoard class (live score display)
```

---

## 🕹️ Controls

| Player | Move Up | Move Down |
|---|---|---|
| **Right Player** | `↑` Up Arrow | `↓` Down Arrow |
| **Left Player** | `W` | `S` |

---

## 🧱 Classes Overview

### `Paddle` *(paddle.py)*
A tall white rectangle (`shapesize(stretch_wid=5, stretch_len=1)`) that moves vertically in 20px steps. Boundary guards prevent it from moving off-screen — it stops at `y = ±280`.

| Method | Description |
|---|---|
| `move_up()` | Moves the paddle up 20px if `ycor < 280` |
| `move_down()` | Moves the paddle down 20px if `ycor > -280` |

### `Ball` *(ball.py)*
A white circle that moves diagonally by adding `x_move` and `y_move` to its coordinates each frame. The key mechanic is **speed escalation** — every time the ball hits a paddle, `move_speed` is multiplied by `0.9`, making the delay between frames shorter and the ball visibly faster. On a miss, the ball resets to centre at the original speed.

| Method | Description |
|---|---|
| `move()` | Advances the ball by `(x_move, y_move)` each tick |
| `y_bounce()` | Reverses vertical direction on wall collision |
| `x_bounce()` | Reverses horizontal direction and increases speed by 10% |
| `reset_position()` | Returns ball to centre and resets speed to `0.1` |

**Speed escalation formula:**
```
move_speed = 0.1          # initial delay between frames (seconds)
move_speed *= 0.9         # applied on every paddle hit → ball gets faster
```

### `ScoreBoard` *(scoreboard.py)*
A `Turtle` positioned at the top centre of the screen. It tracks `l_score` and `r_score` as plain attributes, and redraws the score text on every game loop iteration by calling `clear()` then `write()`.

---

## ⚙️ Game Loop & Collision Logic

`main.py` runs a continuous `while` loop that handles all physics and detection:

```
Each frame:
  1. time.sleep(ball.move_speed)     → controls game speed
  2. score.display_score()           → refresh scoreboard
  3. screen.update()                 → render the frame
  4. ball.move()                     → advance ball position

Collision checks:
  • ycor > 280 or ycor < -280        → y_bounce() (wall)
  • xcor > 380                       → Left player scores, ball resets
  • xcor < -380                      → Right player scores, ball resets
  • distance(paddle) < 50
    AND ball near paddle x-boundary  → x_bounce() (paddle hit)
```

---

## 🚀 Getting Started

**Prerequisites:** Python 3.x (no third-party libraries required — uses only the built-in `turtle` and `time` modules)

```bash
git clone https://github.com/Ishwarya-4/Pong_Game.git
cd Pong_Game
python main.py
```

The game window opens immediately and is ready to play. Click the window to close it.

---

## ✨ Features

- **Two-player local multiplayer** — both players share one keyboard
- **Progressive difficulty** — ball accelerates by 10% on every successful paddle return
- **Live scoreboard** — updates in real time at the top of the screen
- **Boundary-clamped paddles** — paddles cannot move off-screen
- **Instant reset** — ball returns to centre and reverts to starting speed after each point

---

## 🧠 OOP Concepts Demonstrated

- **Inheritance** — `Paddle`, `Ball`, and `ScoreBoard` all extend `Turtle`, reusing its graphics and positioning methods
- **Encapsulation** — each game object owns its own state (`x_move`, `y_move`, `move_speed`, `l_score`, `r_score`) and exposes clean methods
- **Abstraction** — `main.py` coordinates everything at a high level without knowing the internal details of each class
- **`shapesize()`** — the `Paddle` uses turtle's built-in stretching to create a tall rectangular shape from a default square
