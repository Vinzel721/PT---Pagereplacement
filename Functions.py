#ito ay for the collection of data
Frame_num = 0
Ref_String = []

def reference():
    global Ref_String
    while True:
        try:
            String_input = input("Enter Reference String with spaces: ")
            if " " not in String_input and len(String_input) > 1:
                print("Error: Please Separate the reference string with space.")
                continue
            
            Ref = list(map(int, String_input.split()))

            if not Ref:
                print("Error: Please Enter atleast one number: ")
                continue
        
            Ref_String = Ref
            return Ref
        except ValueError:
            print("Error: Invalid input.")
def num_frames():
    global Frame_num
    while True:
        try:
            Frame_count = int(input("Enter the number of page frames: "))
            if 1 <= Frame_count <= 7:
                Frame_num = Frame_count
                return Frame_count
                break
            elif Frame_count > 7:
                print("Error: Exceed number of page frames.")
            else:
                print("Error: Cannot have negative number of page frames.")

        except ValueError:
            print("Enter numeric value.")

#pang print ng table at final results (para sa lahat na itech)
def _show(frames, ref, hit):
    cells = " | ".join(("-" if f is None else str(f)).center(3) for f in frames)
    print(f"{ref:<4}| {cells} | {'HIT' if hit else 'FAULT'}")

def _header():
    head = " | ".join(f"F{i + 1}".center(3) for i in range(Frame_num))
    print(f"{'Ref':<4}| {head} | Result")
    print("-" * (4 + 2 + 6 * Frame_num + 7))

def _summary(frames, hits, faults):
    total = hits + faults
    print("\nFinal frames  :", [f for f in frames if f is not None])
    print("Total hits    :", hits)
    print("Total faults  :", faults)
    print(f"Hit ratio     : {hits}/{total} = {hits / total * 100:.2f}%")
    print(f"Fault ratio   : {faults}/{total} = {faults / total * 100:.2f}%\n")

# Dito ang Least Recently Used
def lru(pages, frames):
    memory = []
    last_used = []
    page_faults = 0
    page_hits = 0
    counter = 0

    width = 7

    # Table Header
    header = f"{'Ref':^{width}}|"
    for i in range(frames):
        header += f"{('F' + str(i + 1)):^{width}}|"
    header += f"{'Result':^{width}}"

    print(header)
    print("-" * len(header))

    for page in pages:
        counter += 1

        if page in memory:
            page_hits += 1
            index = memory.index(page)
            last_used[index] = counter
            status = "HIT"

        else:
            page_faults += 1

            if len(memory) < frames:
                memory.append(page)
                last_used.append(counter)

            else:
                lru_index = last_used.index(min(last_used))
                memory[lru_index] = page
                last_used[lru_index] = counter

            status = "FAULT"

        display_memory = memory + ["-"] * (frames - len(memory))

        row = f"{str(page):^{width}}|"

        for frame in display_memory:
            row += f"{str(frame):^{width}}|"

        row += f"{status:^{width}}"

        print(row)

    _summary(memory, page_hits, page_faults)

#Dito ang Fisrt In First Out 
def fifo():
    frames = [None] * Frame_num
    hits = faults = 0
    pointer = 0
    _header()
    for page in Ref_String:
        if page in frames:
            hits += 1
            hit = True
        else:
            faults += 1
            hit = False
            frames[pointer] = page
            pointer = (pointer + 1) % Frame_num
        _show(frames, page, hit)
    _summary(frames, hits, faults)

#Dito ang Optimal Replacement
def Optimal():
    frames = [None] * Frame_num
    hits = faults = 0
    _header()
    for step, page in enumerate(Ref_String):
        if page in frames:
            hits += 1
            hit = True
        else:
            faults += 1
            hit = False
            if None in frames:
                frames[frames.index(None)] = page
            else:
                future = Ref_String[step + 1:]
                farthest_slot, farthest_dist = 0, -1
                for slot, p in enumerate(frames):
                    dist = future.index(p) if p in future else float("inf")
                    if dist > farthest_dist:                # farthest / never used again
                        farthest_dist, farthest_slot = dist, slot
                frames[farthest_slot] = page
        _show(frames, page, hit)
    _summary(frames, hits, faults)
