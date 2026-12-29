def ski_jump(mountain):
    height = len(mountain)
    speed = height * 1.5
    jump = height * speed * 9 / 10
    if jump < 10:
        verdict = "He's crap!"
    elif jump < 25:
        verdict = "He's ok!"
    elif jump < 50:
        verdict = "He's flying!"
    else:
        verdict = "Gold!!"
    return f"{jump:.2f} metres: {verdict}"