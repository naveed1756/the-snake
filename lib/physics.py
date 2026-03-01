# function that checks if a point is inside an element
def is_point_on_element(element, point):
    rect = element.get_rect()
    return rect.collidepoint(point[0], point[1])


def check_snake_self_collision(snake):
    head_square = snake.squares[0]
    for index in range(1, snake.size + 1):
        body_square = snake.squares[index]
        if head_square.colliderect(body_square):
            return True


def check_snake_touches_border(snake, border):
    left = border[0]
    top = border[1]
    width = border[2]
    height = border[3]
    head_square = snake.squares[0]
    if head_square.left <= left and snake.motion_direction == "L":
        snake.head_pos[0] = left
        return True
    elif head_square.right >= left + width and snake.motion_direction == "R":
        snake.head_pos[0] = left + width - snake.width
        return True
    elif head_square.top <= top and snake.motion_direction == "U":
        snake.head_pos[1] = top
        return True
    elif head_square.bottom >= top + height and snake.motion_direction == "D":
        snake.head_pos[1] = top + height - snake.width
        return True
