import sys

def solve(lines):
    room_depth = len(lines) - 3
    room_positions = [2, 4, 6, 8]
    target_rooms = {'A': 0, 'B': 1, 'C': 2, 'D': 3}
    costs = {'A': 1, 'B': 10, 'C': 100, 'D': 1000}
    
    rooms = []
    for i in range(4):
        room = []
        for depth in range(room_depth):
            room.append(lines[2 + depth][3 + i * 2])
        rooms.append(tuple(room))
    
    hallway = tuple('.' for _ in range(11))
    
    state = (hallway, tuple(rooms))
    
    target_rooms_state = []
    for i in range(4):
        room_type = ['A','B','C','D'][i]
        target_rooms_state.append(tuple([room_type] * room_depth))
    target_rooms_state = tuple(target_rooms_state)
    
    target_state = (tuple('.' for _ in range(11)), target_rooms_state)
    
    cache = {}
    
    def is_room_ready(room, room_index):
        target_type = ['A','B','C','D'][room_index]
        for amphipod in room:
            if amphipod != '.' and amphipod != target_type:
                return False
        return True
    
    def get_room_move_cost(amphipod, hallway_pos, room_index, room_depth_pos):
        room_pos = room_positions[room_index]
        steps = abs(hallway_pos - room_pos)
        steps += (room_depth_pos + 1)
        return steps * costs[amphipod]
    
    def get_hallway_move_cost(amphipod, room_index, room_depth_pos, hallway_pos):
        room_pos = room_positions[room_index]
        steps = abs(hallway_pos - room_pos)
        steps += (room_depth_pos + 1)
        return steps * costs[amphipod]
    
    def can_move_to_room(hallway, hallway_pos, room_index):
        room_pos = room_positions[room_index]
        start, end = min(hallway_pos, room_pos), max(hallway_pos, room_pos)
        for pos in range(start, end + 1):
            if pos != hallway_pos and hallway[pos] != '.':
                return False
        return True
    
    def can_move_to_hallway(rooms, room_index, room_depth_pos, hallway_pos):
        room_pos = room_positions[room_index]
        start, end = min(hallway_pos, room_pos), max(hallway_pos, room_pos)
        for pos in range(start, end + 1):
            if pos in room_positions:
                continue
            if hallway[pos] != '.':
                return False
        return True
    
    def dfs(state):
        if state in cache:
            return cache[state]
        
        if state == target_state:
            return 0
        
        hallway, rooms = state
        min_cost = float('inf')
        
        for hallway_pos in range(11):
            if hallway[hallway_pos] != '.':
                amphipod = hallway[hallway_pos]
                target_room_index = target_rooms[amphipod]
                
                if not is_room_ready(rooms[target_room_index], target_room_index):
                    continue
                
                if not can_move_to_room(hallway, hallway_pos, target_room_index):
                    continue
                
                room = rooms[target_room_index]
                room_depth_pos = -1
                for depth in range(room_depth - 1, -1, -1):
                    if room[depth] == '.':
                        room_depth_pos = depth
                        break
                
                if room_depth_pos == -1:
                    continue
                
                cost = get_room_move_cost(amphipod, hallway_pos, target_room_index, room_depth_pos)
                
                new_hallway = list(hallway)
                new_hallway[hallway_pos] = '.'
                new_hallway = tuple(new_hallway)
                
                new_room = list(room)
                new_room[room_depth_pos] = amphipod
                new_rooms = list(rooms)
                new_rooms[target_room_index] = tuple(new_room)
                new_rooms = tuple(new_rooms)
                
                new_state = (new_hallway, new_rooms)
                remaining_cost = dfs(new_state)
                
                if remaining_cost != float('inf'):
                    total_cost = cost + remaining_cost
                    if total_cost < min_cost:
                        min_cost = total_cost
        
        for room_index in range(4):
            room = rooms[room_index]
            
            if is_room_ready(room, room_index):
                continue
            
            room_depth_pos = -1
            for depth in range(room_depth):
                if room[depth] != '.':
                    room_depth_pos = depth
                    break
            
            if room_depth_pos == -1:
                continue
            
            amphipod = room[room_depth_pos]
            
            for hallway_pos in range(11):
                if hallway_pos in room_positions:
                    continue
                
                if hallway[hallway_pos] != '.':
                    continue
                
                if not can_move_to_hallway(hallway, room_index, room_depth_pos, hallway_pos):
                    continue
                
                cost = get_hallway_move_cost(amphipod, room_index, room_depth_pos, hallway_pos)
                
                new_hallway = list(hallway)
                new_hallway[hallway_pos] = amphipod
                new_hallway = tuple(new_hallway)
                
                new_room = list(room)
                new_room[room_depth_pos] = '.'
                new_rooms = list(rooms)
                new_rooms[room_index] = tuple(new_room)
                new_rooms = tuple(new_rooms)
                
                new_state = (new_hallway, new_rooms)
                remaining_cost = dfs(new_state)
                
                if remaining_cost != float('inf'):
                    total_cost = cost + remaining_cost
                    if total_cost < min_cost:
                        min_cost = total_cost
        
        cache[state] = min_cost
        return min_cost
    
    return dfs(state)

def main():
    lines = []
    for line in sys.stdin:
        lines.append(line.rstrip('\n'))
    
    result = solve(lines)
    print(result)

if __name__ == "__main__":
    main()