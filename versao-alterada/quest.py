import pgzrun
import random

GRID_WIDTH = 16
GRID_HEIGHT = 12
GRID_SIZE = 50
TOTAL_KEYS = 4
GUARD_MOVE_INTERVAL = 0.5
PLAYER_MOVE_INTERVAL = 0.25
BACKGROUND_SEED = 123456

STATE_WAITING = "waiting"
STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_FINISHED = "finished"

WIDTH = GRID_WIDTH * GRID_SIZE
HEIGHT = GRID_HEIGHT * GRID_SIZE
MAP = ["WWWWWWWWWWWWWWWW",
       "W   K     G    W",
       "W              W",
       "W  W  KG       W",
       "W  WWWWWWWWWW  W",
       "W      G       W",
       "W      P       W",
       "W  WWWWWWWWWW  W",
       "W      GK   W  W",
       "W   K      G   W",
       "W           G  D",
       "WWWWWWWWWWWWWWWW"]

game_state = STATE_WAITING


def screen_coords(x, y):
    return (x * GRID_SIZE, y * GRID_SIZE)

def grid_coords(actor):
    return (round(actor.x / GRID_SIZE), round(actor.y / GRID_SIZE))

def setup_game(next_state=STATE_PLAYING):
    global game_state, player_won, player, keys_to_collect, guards, lives, time_elapsed
    
    player_won = False
    # Limite de vidas
    lives = 3
    time_elapsed = 0
    game_state = next_state 

    player = Actor("player", anchor=("left", "top"))

    keys_to_collect = []
    guards = []

    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            square = MAP[y][x]
            if square == "P":
                player.pos = screen_coords(x, y)
            elif square == "K":
                key = Actor("key", anchor=("left", "top"), pos = screen_coords(x, y))
                keys_to_collect.append(key)
                    
            elif square == "G":
                guard = Actor("guard", anchor=("left", "top"), pos=screen_coords(x, y))
                guards.append(guard)

def draw_background():
    random.seed(BACKGROUND_SEED)
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            if x % 2 == y % 2:
                screen.blit("floor1", screen_coords(x, y))
            else:
                screen.blit("floor2", screen_coords(x, y))
            n = random.randint(0, 99)
            if n < 5:
                screen.blit("crack1", screen_coords(x, y))
            elif n < 10:
                screen.blit("crack2", screen_coords(x, y))

def draw_scenery():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            square = MAP[y][x]
            if square == "W":
                screen.blit("wall", screen_coords(x, y))
            elif square == "D" and len(keys_to_collect) > 0:
                screen.blit("door", screen_coords(x, y))

def draw_actors():
    player.draw()
    for key in keys_to_collect:
        key.draw()
    for guard in guards:
        guard.draw()

def draw_hud():
    screen.draw.text(f"Chaves: {TOTAL_KEYS - len(keys_to_collect)}/{TOTAL_KEYS}",(10, 10), fontsize=30, color="yellow")
    screen.draw.text(f"Vidas: {lives}", (10, 45), fontsize=30, color="cyan")
    screen.draw.text(f"Tempo: {int(time_elapsed)}s", (10, 80), fontsize=30, color="white")

def draw_waiting_screen():
    screen.draw.filled_rect(Rect((0, 0), (WIDTH, HEIGHT)), (0, 0, 0, 150))
    
    screen.draw.text("KNIGHT'S QUEST", center=(WIDTH / 2, HEIGHT / 2 - 45), fontsize=60, color="gold", owidth=2, ocolor="black",)

    screen.draw.text("Pressione qualquer tecla para começar", center=(WIDTH / 2, HEIGHT / 2 + 25),fontsize=34, color="white", owidth=1, ocolor="black",)

def draw_paused_screen():
    screen.draw.filled_rect(Rect((0, 0), (WIDTH, HEIGHT)), (0, 0, 0, 140))

    screen.draw.text("JOGO PAUSADO", center=(WIDTH / 2, HEIGHT / 2 - 20), fontsize=54, color="yellow", owidth=2, ocolor="black",)

    screen.draw.text("Pressione P para continuar", center=(WIDTH / 2, HEIGHT / 2 + 35), fontsize=32, color="white", owidth=1, ocolor="black",)

def draw_finished_screen():
    screen_middle = (WIDTH / 2, HEIGHT / 2)
    screen.draw.text("GAME OVER", midbottom=screen_middle, fontsize=GRID_SIZE, color="cyan", owidth=1)
    if player_won:
        screen.draw.text("YOU WON!", midtop=screen_middle, fontsize=GRID_SIZE, color="green", owidth=1)
    else:
        screen.draw.text("YOU LOST!", midtop=screen_middle,fontsize=GRID_SIZE, color="red", owidth=1)
        
    # alteração sobre o reinicio do jogo
    screen.draw.text("Pressione R para reiniciar", center=(WIDTH/2, HEIGHT/2 + 90), fontsize=35, color="black")

def draw():
    draw_background()
    draw_scenery()
    draw_actors()
    draw_hud()

    if game_state == STATE_WAITING:
        draw_waiting_screen()
    elif game_state == STATE_PAUSED:
        draw_paused_screen()
    elif game_state == STATE_FINISHED:
        draw_finished_screen()

def on_key_down(key):
    global game_state

    if game_state == STATE_WAITING:
        game_state = STATE_PLAYING
        return
    
    # reiniciar o jogo com a tecla R
    if game_state == STATE_FINISHED:
        if key == keys.R:
            setup_game(next_state=STATE_PLAYING)
        return

    if key == keys.P:
        if game_state == STATE_PLAYING:
            game_state = STATE_PAUSED
        elif game_state == STATE_PAUSED:
            game_state = STATE_PLAYING
        return

    if game_state != STATE_PLAYING:
        return
    
    if key == keys.LEFT:
        move_player(-1, 0)
    elif key == keys.UP:
        move_player(0, -1)
    elif key == keys.RIGHT:
        move_player(1, 0)
    elif key == keys.DOWN:
        move_player(0, 1)

def move_player(dx, dy):
    global game_state, player_won
    if game_state != STATE_PLAYING:
        return
    
    (x, y) = grid_coords(player)
    x += dx
    y += dy
    square = MAP[y][x]
    if square == "W":
        return
    elif square == "D":
        if len(keys_to_collect) > 0:
             return 
        
        game_state = STATE_FINISHED 
        player_won = True 

    for key in keys_to_collect:
        (key_x, key_y) = grid_coords(key)
        if x == key_x and y == key_y:
            keys_to_collect.remove(key)
            break

    animate(player, pos=screen_coords(x, y), duration=PLAYER_MOVE_INTERVAL, on_finished=repeat_player_move)

def repeat_player_move():
    if game_state != STATE_PLAYING:
        return
    
    if keyboard.left:
        move_player(-1, 0)
    elif keyboard.up:
        move_player(0, -1)
    elif keyboard.right:
        move_player(1, 0)
    elif keyboard.down:
        move_player(0, 1)

#contador de vidas
def lose_life():
    global lives, game_state, player_won
    lives -= 1

    if lives <= 0:
        game_state = STATE_FINISHED
        player_won = False
        return
    
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):

            if MAP[y][x] == "P":
                player.pos = screen_coords(x, y)
                return

def move_guard(guard):           
    if game_state != STATE_PLAYING:
        return
    
    (player_x, player_y) = grid_coords(player)
    (guard_x, guard_y) = grid_coords(guard)
    possible_moves = []

    if player_x > guard_x:
        possible_moves.append((1, 0))

    if player_x < guard_x:
        possible_moves.append((-1, 0))

    if player_y > guard_y:
        possible_moves.append((0, 1))

    if player_y < guard_y:
        possible_moves.append((0, -1))

    random.shuffle(possible_moves)
    moved = False

    for dx, dy in possible_moves:
        nx = guard_x + dx
        ny = guard_y + dy

        if MAP[ny][nx] != "W":
            guard_x = nx
            guard_y = ny
            moved = True
            break

    if not moved:
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        random.shuffle(directions)
        for dx, dy in directions:
            nx = guard_x + dx
            ny = guard_y + dy

            if MAP[ny][nx] != "W":
                guard_x = nx
                guard_y = ny
                break

    animate(guard, pos=screen_coords(guard_x, guard_y), duration=GUARD_MOVE_INTERVAL)

    if guard_x == player_x and guard_y == player_y:
        lose_life()

def move_guards():
    if game_state != STATE_PLAYING:
        return
    for guard in guards:
        move_guard(guard)

def update(dt):
    global time_elapsed
    if game_state == STATE_PLAYING:
        time_elapsed += dt 
     
setup_game(next_state=STATE_WAITING)
clock.schedule_interval(move_guards, GUARD_MOVE_INTERVAL)

pgzrun.go()