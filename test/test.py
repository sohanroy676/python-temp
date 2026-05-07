with open("Link.txt", "r") as file:
    lines = [line.rstrip() for line in file.readlines()]
    with open("cn.txt", "w") as cn_file:
        cn_file.write('\n'.join(line for line in lines if line))
