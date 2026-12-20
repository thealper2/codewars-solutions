def can_still_win(table: dict[str, int], races_remaining: int) -> str:
    max_points_available = 25 * races_remaining
    best_current = max(table.values())
    
    contenders = []
    for name, points in table.items():
        if points + max_points_available >= best_current:
            contenders.append(name)
            
    contenders.sort()
    
    if len(contenders) == 1:
        return f"{contenders[0]} has already won the championship!"
    
    if len(contenders) == 2:
        return f"{contenders[0]} and {contenders[1]} can still win the championship."
    
    return f"{', '.join(contenders[:-1])} and {contenders[-1]} can still win the championship."