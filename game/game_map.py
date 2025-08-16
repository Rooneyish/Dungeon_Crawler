class GameMap:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.map_data = [[0 for _ in range(width)] for _ in range(height)]
        self.player_x = 0
        self.player_y = 0
        self.reveal_map_depth = 3
    
    def set_player_position(self, x, y):
        if 0 <= x < self.width and 0 <= x < self.height:
            for r in range(self.height):
                for c in range(self.width):
                    if self.map_data[r][c] == 2:
                        self.map_data[r][c] = 1
            self.player_x = x
            self.player_y = y
            self.map_data[y][x] = 2
            self.reveal_fog_of_war(x, y, self.reveal_map_depth)
            return True
        return False
    
    def reveal_fog_of_war(self, x, y, depth):
        directions = [
            (0, 1),   # right
            (0, -1),  # left
            (1, 0),   # down
            (-1, 0)   # up
            ]

        if depth < 0:
            return
        
        if not (0 <= x < self.width and 0 <= y < self.height):
            return

        if self.map_data[y][x] == 0:
            self.map_data[y][x] = 1

        for direction in directions:
            dx = direction[0]
            dy = direction[1]

            nx = x+dx
            ny = y+dy

            self.reveal_fog_of_war(nx, ny, depth-1)
    
    def move_player(self, direction):
        new_x = self.player_x
        new_y = self.player_y

        if direction == "up":
            new_y -= 1
        elif direction == "down":
            new_y += 1
        elif direction == "right":
            new_x += 1
        elif direction == "left":
            new_x -= 1
        else:
            print("Invalid Direction")
            return False
        
        return self.set_player_position(new_x, new_y)
    
    def display_map(self):
        print("-------MAP------")
        for r in range(self.height):
            row_str = ""
            for c in range(self.width):
                if self.map_data[r][c] == 0:
                    row_str += "?"
                elif self.map_data[r][c] == 1:
                    row_str += "."
                elif self.map_data[r][c] == 2:
                    row_str += "P"
            print(row_str)
        print("----------------")

if __name__ == "__main__":
    game_map = GameMap(20, 20)
    game_map.set_player_position(2, 2)
    game_map.display_map()

    game_map.move_player("north")
    game_map.display_map()

    game_map.move_player("east")
    game_map.display_map()