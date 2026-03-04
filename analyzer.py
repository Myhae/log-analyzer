def read_log_file():
    with open("log.txt", "r") as file:
        lines = file.readlines()

    return lines