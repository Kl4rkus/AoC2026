from pathlib import Path


def part_1():
    #Reading data and formatting it into a list of integers
    input_path = Path(__file__).parent.parent/"Data" / "Day1.txt"
    data = input_path.read_text()
    l=data.split() 

    #Creating a dictionary to store the number of times each integer appears in the list
    d = {}
    for i in l:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    print(d)
    #Finding the three integers appearing the most often
    top_three = sorted(d.items(), key=lambda x: x[1], reverse=True)[:3]
    print(top_three)
    p=1
    for i in top_three:
        p*=int(i[0])
    print(p)

def part_2():
    #Reading data and formatting it into a list of integers
        input_path = Path(__file__).parent.parent/"Data" / "Day1_1.txt"
        data = input_path.read_text()
        l=data.split() 
    
        #Creating a dictionary to store the number of times each integer appears in the list
        d = {}
        for i in l:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        print(d)
        #Finding the three integers appearing the most often
        top_three = sorted(d.items(), key=lambda x: x[1], reverse=True)[-3:]
        print(top_three)
        p=1
        for i in top_three:
            p*=int(i[0])
        print(p)
if __name__ == "__main__":
    part_1()
    part_2()