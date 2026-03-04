def read_log_file():
    with open("log.txt", "r") as file:
        lines = file.readlines()

    return lines

def analyze_logs(lines):
    error_count = 0
    warning_count = 0
    info_count = 0

    errors = {}

    for line in lines:

        if line.startswith("ERROR"):
            error_count += 1

            message = line.replace("ERROR ", "").strip()

            if message in errors:
                errors[message] += 1
            else:
                errors[message] = 1

        elif line.startswith("WARNING"):
            warning_count += 1

        elif line.startswith("INFO"):
            info_count += 1

    return error_count, warning_count, info_count, errors

def most_common_error(errors):
    if not errors:
        return None

    return max(errors, key=errors.get)