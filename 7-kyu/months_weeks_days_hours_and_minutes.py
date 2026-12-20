def minutes_to_text(minutes: int) -> str:
    if minutes == 0:
        return "0 minutes"
    
    units = [
        ("month", 28 * 24 * 60),
        ("week", 7 * 24 * 60),
        ("day", 24 * 60),
        ("hour", 60),
        ("minute", 1),
    ]
    
    parts = []
    remaining = minutes
    
    for name, size in units:
        count, remaining = divmod(remaining, size)
        if count > 0:
            parts.append(f"{count} {name}{'s' if count != 1 else ''}")
            
    return " ".join(parts)