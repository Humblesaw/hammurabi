from random import randint
from random import random

MAXYEAR = 11
MINPRICE = 17
MAXPRICE = 26
MINYIELD = 1
MAXYIELD = 5
PLAGUE_CHANCE = .15
STARVATION_LIMIT = .45

def main():
    # statistics
    survived = False
    deaths = 0
    death_percentage = 0

    # in-game variables
    population = 95
    stored = 2800
    harvested = 3000
    eaten = harvested - stored
    Yield = 3
    acres = harvested // Yield
    incoming = 5
    plague = False
    starved = 0

    # game loop
    for year in range(1, MAXYEAR+1):
        print()
        print()
        print("HAMURABI: I BEG TO REPORT TO YOU,")
        print(f"IN YEAR {year}, {starved} PEOPLE STARVED, {incoming} CAME TO THE CITY.")
        population += incoming # increase population
        # plague chance
        if plague:
            population = population // 2
            print("A HORRIBLE PLAGUE STRUCK! HALF THE PEOPLE DIED.")
        print()
        print(f"POPULATION IS NOW {population}")
        print(f"THE CITY NOW OWNS {acres} ACRES.")
        print(f"YOU HARVESTED {Yield} BUSHELS PER ACRE.")
        print(f"THE RATS ATE {eaten} BUSHELS.")
        print(f"YOU NOW HAVE {stored} BUSHELS IN STORE.")
        print()
        # rule time over
        if year == MAXYEAR:
            survived = True
            break
        # actions
        price = randint(MINPRICE, MAXPRICE)
        print(f"LAND IS TRADING AT {price} BUSHELS PER ACRE.")
        # buying time
        bought = 0
        while True:
            print("HOW MANY ACRES DO YOU WISH TO BUY?")
            try:
                bought = int(input())
                if bought < 0 or price * bought > stored:
                    print("HAMURABI: THINK AGAIN. NOW THEN,")
                    continue
            except ValueError:
                print("HAMURABI: I CANNOT DO WHAT YOU WISH.")
                continue
            break
        acres += bought
        stored -= price * bought
        # selling time
        sold = 0
        while True:
            print("HOW MANY ACRES DO YOU WISH TO SELL?")
            try:
                sold = int(input())
                if sold < 0 or sold > acres:
                    print("HAMURABI: THINK AGAIN. NOW THEN,")
                    continue
            except ValueError:
                print("HAMURABI: I CANNOT DO WHAT YOU WISH.")
                continue
            break
        acres -= sold
        stored += price * sold
        # feeding time
        food = 0
        while True:
            print("HOW MANY BUSHELS DO YOU WISH TO FEED YOUR PEOPLE?")
            try:
                food = int(input())
                if food < 0 or food > stored:
                    print("HAMURABI: THINK AGAIN. NOW THEN,")
                    continue
            except ValueError:
                print("HAMURABI: I CANNOT DO WHAT YOU WISH.")
                continue
            break
        stored -= food
        # seeding time
        planted = 0
        while True:
            print("HOW MANY ACRES DO YOU WISH TO PLANT WITH SEED?")
            try:
                planted = int(input())
                if ((planted < 0) or
                    (planted > acres) or
                    (planted // 2 > stored) or
                    (planted > 10 * population)):
                    print("HAMURABI: THINK AGAIN. NOW THEN,")
                    continue
            except ValueError:
                print("HAMURABI: I CANNOT DO WHAT YOU WISH.")
                continue
            break
        stored -= planted // 2
        # events
        # harvest
        Yield = randint(MINYIELD, MAXYIELD)
        harvested = planted * Yield
        # rats
        eaten = 0
        if Yield % 2 == 0:
            eaten = stored // Yield # todo 10-30%
        stored = stored - eaten + harvested
        # babies
        incoming = Yield * (20 * acres + stored) // population // 100 + 1
        # plague
        plague = random() < PLAGUE_CHANCE
        # starvation
        fed = food // 20
        starved = population - fed
        if starved > population * STARVATION_LIMIT:
            print(f"YOU STARVED {starved} PEOPLE IN ONE YEAR!!!")
            print("DUE TO THIS EXTREME MISMANAGEMENT YOU HAVE NOT ONLY")
            print("BEEN IMPEACHED AND THROWN OUT OF OFFICE BUT YOU HAVE")
            print("ALSO BEEN DECLARED A NATIONAL FINK!!!!")
            print()
            break
        # statistics + remaining pop
        death_percentage = ((year - 1) * death_percentage + starved * 100 / population) / year
        population = fed
        deaths = deaths + starved
    
    if survived:
        acreperperson = acres / population
        print(f"IN YOUR 10-YEAR TERM OF OFFICE, {death_percentage} PERCENT OF THE")
        print("POPULATION STARVED PER YEAR ON THE AVERAGE, I.E. A TOTAL OF")
        print(f"{deaths} PEOPLE DIED!!")
        print("YOU STARTED WITH 10 ACRES PER PERSON AND ENDED WITH")
        print(f"{acreperperson} ACRES PER PERSON.")
        print()
        if death_percentage > 33 or acreperperson < 7:
            print("YOU WILL HANG FOR THE SINS AGAINST YOUR PEOPLE.")
        elif death_percentage > 10 or acreperperson < 9:
            print("YOUR PERFORMANCE COULD HAVE BEEN SOMEWHAT BETTER, BUT")
            print(f"REALLY WASN'T TOO BAD AT ALL. {int(population * .8 * random())} PEOPLE")
            print("WOULD DEARLY LIKE TO SEE YOU ASSASSINATED BUT WE ALL HAVE OUR")
            print("TRIVIAL PROBLEMS.")
        elif death_percentage > 3 or acreperperson < 10:
            print("YOUR HEAVY-HANDED PERFORMANCE SMACKS OF NERO AND IVAN IV.")
            print("THE PEOPLE (REMAINING) FIND YOU AN UNPLEASANT RULER, AND,")
            print("FRANKLY, HATE YOUR GUTS!!")
        else:
            print("A FANTASTIC PERFORMANCE!!! CHARLEMAGNE, DISRAELI, AND")
            print("JEFFERSON COMBINED COULD NOT HAVE DONE BETTER!")
        print("SO LONG FOR NOW.")
        print()

if __name__ == "__main__":
    main()
