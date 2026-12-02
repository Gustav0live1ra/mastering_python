def format_duration(seconds):
    if seconds == 0:
        return "now"
    vars = []
    years = seconds // 31557600
    seconds = seconds % 31557600
    days = seconds // 86400
    seconds = seconds % 86400
    hours = seconds // 3600
    seconds = seconds % 3600
    minutes = seconds // 60
    seconds = seconds % 60
    
    y_str = "year" if years == 1 else "years"
    if years > 0:
        vars.append([years, y_str])
    d_str = "day" if days == 1 else "days"
    if days > 0:
        vars.append([days, d_str])
    h_str = "hour" if hours == 1 else "hours"
    if hours > 0:
        vars.append([hours,h_str])
    m_str = "minute" if minutes == 1 else "minutes"
    if minutes > 0:
        vars.append([minutes,m_str])
    s_str = "second" if seconds == 1 else "seconds"
    if seconds > 0:
        vars.append([seconds,s_str])

    result = ""
    tam = len(vars)
    for i in range(len(vars)):
        result += f"{vars[i][0]} {vars[i][1]}"
        tam -= 1
        if tam == 1:
            result += " and "
        elif tam > 1:
            result += ", "

    return result