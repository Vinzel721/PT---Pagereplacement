import Functions

#main menu po natin
while True:
    try:
        print("===== Page Replacement =====\n[1] First In First Out (FIFO)\n[2] Least Recently Used (LRU)\n[3] Optimal Replacement\n[4] Exit")
        Choice = int(input("Enter the process [1-4]: "))

        if 1 <= Choice <= 4:
            print("\n")
            pass
        else:
            print("Invalid Choice. Try Again\n")
            continue
            
    except ValueError:
        print("Enter a number. Try again\n")
        continue
    if Choice == 4:
        print("\n===== Thankyou! =====")
        break

    #datas
    Frame_num = Functions.num_frames()#Frame_num po gagamitin na variable for number of frames
    Ref_String = Functions.reference()#Ref_String po gagamitin na variable for reference string

    #pang display ng data
    print("\nNumber of page Frames: ", Frame_num)
    display_ref = " -> ".join(map(str, Ref_String))
    print("Reference String: ", display_ref)

    match Choice:
        case 1:
            print("\n===== First in First Out =====")
            Functions.fifo()
        case 2:
            print("\n===== Last recently used =====")
            Functions.lru(Ref_String, Frame_num)
        case 3:
            print("\n===== Optimal Replacement =====")
            Functions.Optimal()
