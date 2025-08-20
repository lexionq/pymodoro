import time

def countdown(t,timeName,setC):
    sec = t * 60
    while sec >= 0:
        mins = sec // 60
        secs = sec % 60
        timer = '{:02d}:{:02d}'.format(mins, secs)
        print("\033[2J\033[H", end="")
        print(timeName,"| Set ",setC+1," " *50 ,"Pymodoro, developed by \033[1;3mlexionq\033[0m")
        print()
        print(timer, end="\r")
        time.sleep(1)
        sec -= 1
    print("Time's up!")
  
workTime = input("Work Time (default 25, min 1): ")
workTime = int(workTime) if workTime.strip() else 25

breakTime = input("Break Time (default 5, min 1): ")
breakTime = int(breakTime) if breakTime.strip() else 5

setCount = input("Set Count (default 4, min 1): ")
setCount = int(setCount) if setCount.strip() else 4

wT,bT,sC = "Work Time","Break Time",0

for sC in range(setCount):
    countdown(workTime,wT,sC)
    sC += 1
    if sC == 3:
        break
    else:
        countdown(breakTime,bT,sC) 
