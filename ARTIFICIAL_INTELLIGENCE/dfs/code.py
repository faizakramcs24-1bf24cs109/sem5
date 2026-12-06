from typing import List, Optional, Tuple

State = Tuple[int, ...]
GOAL_STATE: State = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# (row_delta, col_delta, move_name)
MOVES = [
    (-1, 0, "Up"),
    (1, 0, "Down"),
    (0, -1, "Left"),
    (0, 1, "Right"),
]


def get_neighbors(state: State) -> List[Tuple[State, str]]:
    """Generate valid next states and move names by sliding the blank (0)."""
    blank_idx = state.index(0)
    row, col = divmod(blank_idx, 3)
    neighbors: List[Tuple[State, str]] = []

    for dr, dc, move in MOVES:
        new_r, new_c = row + dr, col + dc
        if 0 <= new_r < 3 and 0 <= new_c < 3:
            new_idx = new_r * 3 + new_c
            board_list = list(state)
            board_list[blank_idx], board_list[new_idx] = (
                board_list[new_idx],
                board_list[blank_idx],
            )
            neighbors.append((tuple(board_list), move))

    return neighbors


def solve_8_puzzle_dfs(
    start: State, goal: State = GOAL_STATE, max_depth: int = 30
) -> Optional[List[Tuple[str, State]]]:
    """
    Solve the 8-puzzle using iterative DFS with a depth cap.

    Returns a list of (move, resulting_state) steps from start to goal,
    or None if no solution is found within max_depth.
    """
    if start == goal:
        return []

    # Stack entries: (current_state, path_so_far, depth)
    stack: List[Tuple[State, List[Tuple[str, State]], int]] = [(start, [], 0)]
    visited = set()

    while stack:
        state, path, depth = stack.pop()

        if state == goal:
            return path

        if depth >= max_depth:
            continue

        # Track best depth seen for a state so deeper prunes don't block valid paths
        if state in visited and visited[state] <= depth:  # type: ignore[operator]
            continue
        visited[state] = depth  # type: ignore[index]

        # Push in reverse so the first move in MOVES is explored first
        for next_state, move in reversed(get_neighbors(state)):
            if next_state not in path_states(path, start):
                stack.append((next_state, path + [(move, next_state)], depth + 1))

    return None


def path_states(path: List[Tuple[str, State]], start: State) -> set:
    states = {start}
    for _, s in path:
        states.add(s)
    return states


def print_board(state: State) -> None:
    for i in range(0, 9, 3):
        row = state[i : i + 3]
        print(" ".join("_" if x == 0 else str(x) for x in row))
    print()


if __name__ == "__main__":
    start_board: State = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    solution = solve_8_puzzle_dfs(start_board, max_depth=15)

    if solution is not None:
        print(f"Solved in {len(solution)} moves:\n")
        print("Initial:")
        print_board(start_board)
        for step_num, (move, board) in enumerate(solution, start=1):
            print(f"Step {step_num} ({move}):")
            print_board(board)
    else:
        print("No solution found within the depth limit.")
