x = 0
y = 0
score = 0
history = []
danger_squares = []

def get_map_size(score):
    expansions = score // 10
    rows = 5 + expansions
    cols = 6 + expansions
    return rows, cols

def Update(X, Y, danger, score):
    rows, cols = get_map_size(score)
    Level = [['⬛'] * cols for _ in range(rows)]
    for (dx, dy) in danger:
        if 0 <= dy < rows and 0 <= dx < cols:
            Level[dy][dx] = '🟥'
    Level[Y][X] = '🟦'
    for row in Level:
        print(''.join(row))
    print(f'Score: {score}')

def Input(x, y, score, history, danger_squares):
    command = input('/ ')
    command = command.title()

    history.append((x, y))

    if 'Down' in command:
        amount = int(command.replace('Down', '').replace('(', '').replace(')', ''))
        y = y + amount
    elif 'Up' in command:
        amount = int(command.replace('Up', '').replace('(', '').replace(')', ''))
        y = y - amount
    elif 'Right' in command:
        amount = int(command.replace('Right', '').replace('(', '').replace(')', ''))
        x = x + amount
    elif 'Left' in command:
        amount = int(command.replace('Left', '').replace('(', '').replace(')', ''))
        x = x - amount

    rows, cols = get_map_size(score)
    x = max(0, min(cols - 1, x))
    y = max(0, min(rows - 1, y))

    score += 1

    if len(history) >= 5:
        new_danger = history[-5]
        danger_squares.append(new_danger)
        if (x, y) == new_danger or (x, y) in danger_squares:
            Update(x, y, danger_squares, score)
            print('💀 You died! Game over!')
            print(f'Final score: {score}')
            return x, y, score, history, True

    Update(x, y, danger_squares, score)
    return x, y, score, history, False

Update(x, y, [], score)
while True:
    x, y, score, history, dead = Input(x, y, score, history, danger_squares)
    if dead:
        break