def names(ahmed, hassan, abdelrahman):
    if ahmed > hassan and ahmed > abdelrahman:
        return ahmed
    elif hassan > ahmed and hassan > abdelrahman:
        return hassan
    else:
        return abdelrahman
print(names(80,90,92))