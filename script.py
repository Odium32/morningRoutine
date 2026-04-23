defaultTasks = {
    "Hydrate with 16-20 oz of water": 1,
    "Natural light exposure": 5,
    "Make the bed": 2,
    "Shower": 7,
    "Put on Sunscreen": 4,
    "Yoga": 20,
    "20 minute walk": 20,
    "30 minute workout": 30,
    "Deep breathing": 5,
    "Meditation": 10,
    "Journaling or gratitude list": 15,
    "Reading 10 pages of a book": 10,
    "Daily planning and task prioritization": 15,
    "High-protein breakfast preparation": 15,
    "Coffee or tea ritual": 10,
    "Quick kitchen/living space tidy": 5,
    "Phone-free time": 10,
    "Cold shower or cold exposure": 5,
    "Educational podcast or audiobook": 60,
    "Creative passion project work": 30,
}

grammTaskList = {
    "Read Bible": 5,
    "Read check-ins": 5,
    "Clean teeth": 5,
    "Get dressed": 5,
    "Breakfast": 10,
    "100 pages of East of Eden": 180,
    "Lunch": 30,
    "Work on Daily Routine Project": 120,
    "Nap": 90,
    "Skate": 60,
}

userTaskList = {}
running = True
task = 0
taskNumber = 1

while running:
    if userTaskList == {}:
        opening = input('To see a default task list press "1" ')
        while opening == '1':
            for task in defaultTasks:
                print(f'{taskNumber}. {task}')
                taskNumber = taskNumber + 1
            opening = input('To continue press "2" ')
        task = input('What is your first morning routine item? ')
        time = int(input('How many minutes does it take? '))
        userTaskList[task] = time
    else:
        task = input('What is your next morning routine item? ')
        time = int(input('How many minutes does it take? '))
        userTaskList[task] = time
    end = input('If there are no more items on your list press "q" to finish. ')
    if end == 'q':
        running = False
taskTimeSum = sum(userTaskList.values())
# wakeUpTime = input('What time do you want to start your morning routine?')
howMuchTime = int(input('How much time do you want to complete your morning routine in?'))
if howMuchTime < taskTimeSum:
    shrinkOrExpand = input("The sum of your morning routine list is greater than how much you have to complete your morning routine."
          " So you don't have enough time to complete it."
          "\nTo add more time press '1'."
          "\nTo shorten the time for any or multiple of your tasks press '2'. ")
    if shrinkOrExpand == '1':
        while howMuchTime < howMuchTime:
            timeToAdd = int(input('How much time would you like to add to your morning routine?'))
            print('You will be prompted again until you have enough time')
            howMuchTime = timeToAdd + howMuchTime
        print('You now have enough time!')
    elif shrinkOrExpand == '2':
        while howMuchTime < taskTimeSum:
            taskToChange = input('What task would you like to change?')
            shrinkToWhat = int(input('How much time would like to change the task to?'))
            print('You will be prompted again until you have enough time')
            print(userTaskList[taskToChange])
            userTaskList.update({taskToChange: shrinkToWhat})
            print(userTaskList[taskToChange])
            taskTimeSum = sum(userTaskList.values())
        print('You now have enough time!')
